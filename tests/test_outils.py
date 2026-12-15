"""Tests des outils Python (validateur et comparaison de packs).
Lancer : python -m unittest tests/test_outils.py
"""
import copy
import json
import sys
import unittest
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "outils"))
import maj  # noqa: E402
import valider  # noqa: E402

PACK = json.loads((RACINE / "data" / "donnees.json").read_text(encoding="utf-8"))


class TestValider(unittest.TestCase):
    def test_pack_de_demo_valide(self):
        erreurs, _ = valider.valider(copy.deepcopy(PACK))
        self.assertEqual(erreurs, [])

    def test_theme_inconnu(self):
        p = copy.deepcopy(PACK)
        p["mesures"][0]["theme"] = "inexistant"
        erreurs, _ = valider.valider(p)
        self.assertTrue(any("thème inconnu" in e for e in erreurs))

    def test_valeur_invalide(self):
        p = copy.deepcopy(PACK)
        p["positions"][0]["valeur"] = 2
        erreurs, _ = valider.valider(p)
        self.assertTrue(any("valeur invalide" in e for e in erreurs))

    def test_source_obligatoire(self):
        p = copy.deepcopy(PACK)
        p["positions"][0]["valeur"] = 1
        p["positions"][0]["source_url"] = None
        erreurs, _ = valider.valider(p)
        self.assertTrue(any("source obligatoire" in e for e in erreurs))

    def test_doublon(self):
        p = copy.deepcopy(PACK)
        p["candidats"].append(copy.deepcopy(p["candidats"][0]))
        erreurs, _ = valider.valider(p)
        self.assertTrue(any("en double" in e for e in erreurs))

    def test_regles_de_saisie(self):
        """R4 : même valeur sur une paire opposée signalée ; R5 : presse non « à confirmer » signalée."""
        p = copy.deepcopy(PACK)
        m = next(x for x in p["mesures"] if x.get("opposee_a"))
        c = "candidat_test"
        p["candidats"].append({"id": c, "nom": "Test", "prenom": "Candidat"})
        for mid in (m["id"], m["opposee_a"]):
            p["positions"].append({"candidat": c, "mesure": mid, "valeur": -1, "source_url": "https://exemple.fr",
                                   "source_type": "presse", "a_confirmer": False})
        _, alertes = valider.valider(p)
        self.assertTrue(any("même valeur -1 sur la paire" in a and c in a for a in alertes))
        self.assertTrue(any("(R5)" in a and c in a for a in alertes))
        _, alertes = valider.valider(copy.deepcopy(PACK))
        self.assertFalse(any("sur la paire" in a or "(R5)" in a for a in alertes))

    def test_second_tour(self):
        p = copy.deepcopy(PACK)
        p["second_tour"] = {"actif": True, "qualifies": [p["candidats"][0]["id"]]}
        erreurs, _ = valider.valider(p)
        self.assertTrue(any("Second tour" in e for e in erreurs))
        p["second_tour"]["qualifies"].append(p["candidats"][1]["id"])
        erreurs, _ = valider.valider(p)
        self.assertEqual(erreurs, [])


class TestPackDemo(unittest.TestCase):
    def test_pack_demo_conserve_et_valide(self):
        demo = json.loads((RACINE / "data" / "demo" / "donnees-demo.json").read_text(encoding="utf-8"))
        self.assertTrue(demo.get("demo"))
        self.assertTrue(all(c.get("statut") == "fictif" for c in demo["candidats"]))
        erreurs, _ = valider.valider(demo)
        self.assertEqual(erreurs, [])


class TestCatalogue(unittest.TestCase):
    def test_catalogue_coherent(self):
        import catalogue
        ids = {m[0] for m in catalogue.M}
        self.assertEqual(len(ids), len(catalogue.M))
        for m in catalogue.M:
            self.assertTrue(m[4] is None or m[4] in ids, m[0])
        from collections import Counter
        nb = Counter(m[1] for m in catalogue.M)
        self.assertEqual(set(nb), {t[0] for t in catalogue.THEMES})
        # Brouillon : jusqu'à 16 mesures par thème après l'ajout des paires A1 (14/11/2026) ;
        # le plafond de 10 (12 pour Institutions) s'appliquera au pack réel (bloc A4).
        self.assertTrue(all(8 <= v <= 16 for v in nb.values()), nb)


class TestPositions(unittest.TestCase):
    def _source_ok(self, mid, src, reste, domaine):
        """Entrée d'origine (4 éléments) : source sur le site du candidat. Entrée typée (actualisation) :
        type de source connu, date AAAA-MM-JJ, URL en https."""
        if not reste:
            self.assertTrue(src.startswith(domaine), mid)
            return
        import valider
        self.assertTrue(src.startswith("https://"), mid)
        self.assertIn(reste[0], valider.TYPES_SOURCE, mid)
        self.assertLessEqual(len(reste), 2, mid)
        if len(reste) == 2:
            self.assertRegex(reste[1], r"^\d{4}-\d{2}-\d{2}$", mid)

    def test_positions_melenchon_valides(self):
        import catalogue, positions_melenchon
        ids = {m[0] for m in catalogue.M}
        for mid, (v, src, cit, conf, *reste) in positions_melenchon.P.items():
            self.assertIn(mid, ids)
            self.assertIn(v, (-1, 0, 0.5, 1))
            self._source_ok(mid, src, reste, "https://melenchon2027.fr/")
            self.assertTrue(cit, mid)

    def test_positions_lisnard_valides(self):
        import catalogue, positions_lisnard
        ids = {m[0] for m in catalogue.M}
        for mid, (v, src, cit, conf, *reste) in positions_lisnard.P.items():
            self.assertIn(mid, ids)
            self.assertIn(v, (-1, 0, 0.5, 1))
            self._source_ok(mid, src, reste, "https://www.unenouvelleenergie.fr/")
            self.assertTrue(cit, mid)

    def test_positions_retailleau_valides(self):
        import catalogue, positions_retailleau
        ids = {m[0] for m in catalogue.M}
        for mid, (v, src, cit, conf, *reste) in positions_retailleau.P.items():
            self.assertIn(mid, ids)
            self.assertIn(v, (-1, 0, 0.5, 1))
            self._source_ok(mid, src, reste, "https://republicains.fr/")
            self.assertTrue(cit, mid)

    def test_positions_glucksmann_valides(self):
        import catalogue, positions_glucksmann
        ids = {m[0] for m in catalogue.M}
        for mid, (v, src, cit, conf, *reste) in positions_glucksmann.P.items():
            self.assertIn(mid, ids)
            self.assertIn(v, (-1, 0, 0.5, 1))
            officielle = src.startswith(("https://glucks2027.fr/", "https://place-publique.eu/"))
            # R6 : une source de presse est admise, à condition d'être « à confirmer » (R5)
            presse = reste and reste[0] in ("presse", "interview") and conf
            self.assertTrue(officielle or presse, mid)
            self.assertTrue(cit, mid)

    def test_positions_philippe_valides(self):
        import catalogue, positions_philippe
        ids = {m[0] for m in catalogue.M}
        for mid, (v, src, cit, conf, *reste) in positions_philippe.P.items():
            self.assertIn(mid, ids)
            self.assertIn(v, (-1, 0, 0.5, 1))
            self._source_ok(mid, src, reste, "https://www.edouardphilippe.fr/programme/")
            self.assertTrue(cit, mid)

    def test_positions_roussel_valides(self):
        import catalogue, positions_roussel
        ids = {m[0] for m in catalogue.M}
        for mid, (v, src, cit, conf, *reste) in positions_roussel.P.items():
            self.assertIn(mid, ids)
            self.assertIn(v, (-1, 0, 0.5, 1))
            self._source_ok(mid, src, reste, ("https://www.fabienroussel2027.fr", "https://assets.nationbuilder.com/pcf/"))
            self.assertTrue(cit, mid)

    def test_positions_attal_valides(self):
        import catalogue, positions_attal
        ids = {m[0] for m in catalogue.M}
        for mid, (v, src, cit, conf, *reste) in positions_attal.P.items():
            self.assertIn(mid, ids)
            self.assertIn(v, (-1, 0, 0.5, 1))
            self._source_ok(mid, src, reste, "https://attalpresident.fr/programme")
            self.assertTrue(cit, mid)

    def test_positions_lepen_valides(self):
        import catalogue, positions_lepen
        ids = {m[0] for m in catalogue.M}
        for mid, (v, src, cit, conf, *reste) in positions_lepen.P.items():
            self.assertIn(mid, ids)
            self.assertIn(v, (-1, 0, 0.5, 1))
            self._source_ok(mid, src, reste, ("https://rassemblementnational.fr/", "https://www.franceinfo.fr/", "https://www.lemonde.fr/"))
            self.assertTrue(cit, mid)
            if not reste and not src.startswith("https://rassemblementnational.fr/"):
                self.assertTrue(conf, f"{mid} : source de presse → « à confirmer »")

    def test_positions_zemmour_valides(self):
        import catalogue, positions_zemmour
        ids = {m[0] for m in catalogue.M}
        for mid, (v, src, cit, conf, *reste) in positions_zemmour.P.items():
            self.assertIn(mid, ids)
            self.assertIn(v, (-1, 0, 0.5, 1))
            self._source_ok(mid, src, reste, "https://www.ericzemmour.fr/")
            self.assertTrue(cit, mid)


class TestDiff(unittest.TestCase):
    def test_aucune_difference(self):
        self.assertEqual(maj.diff_packs(PACK, copy.deepcopy(PACK)), [])

    def test_changements_detectes(self):
        n = copy.deepcopy(PACK)
        n["positions"][0]["valeur"] = -n["positions"][0]["valeur"] or 1
        n["mesures"].append({"id": "nouvelle", "theme": n["themes"][0]["id"], "intitule": "Nouvelle mesure"})
        retire = n["candidats"].pop()
        types = [t for t, _ in maj.diff_packs(PACK, n)]
        self.assertIn("position", types)
        self.assertIn("ajout", types)
        self.assertIn("retrait", types)
        self.assertTrue(any(retire["nom"] in txt for _, txt in maj.diff_packs(PACK, n)))

    def test_modif_local_ignore(self):
        n = copy.deepcopy(PACK)
        n["mesures"][0]["modif_local"] = True
        self.assertEqual(maj.diff_packs(PACK, n), [])


class TestCollecte(unittest.TestCase):
    def test_urls_sans_doublon(self):
        c = {"site_officiel": "https://a.fr", "pages_programme": ["https://a.fr", "https://a.fr/prog"], "programme_url": None}
        self.assertEqual(maj.urls_candidat(c), ["https://a.fr", "https://a.fr/prog"])

    def test_nom_fichier(self):
        self.assertTrue(maj.nom_fichier("https://a.fr/programme.pdf", "application/pdf").endswith(".pdf"))
        self.assertTrue(maj.nom_fichier("https://a.fr/sante/", "text/html").endswith(".html"))


class TestFichesCandidats(unittest.TestCase):
    """Fiches uniformes : couleur, naissance, formation, profession, portrait libre et sources."""

    def test_champs_uniformes(self):
        import candidats
        import portraits
        racine = Path(__file__).resolve().parent.parent
        ids = {c["id"] for c in candidats.CANDIDATS}
        self.assertEqual(set(candidats.COULEURS), ids)
        self.assertEqual(set(candidats.PROFILS), ids)
        self.assertEqual(set(portraits.PORTRAITS), ids)
        for cid in ids:
            self.assertRegex(candidats.COULEURS[cid], r"^#[0-9a-f]{6}$")
            pr = candidats.PROFILS[cid]
            self.assertRegex(pr["naissance"][0], r"^\d{4}-\d{2}-\d{2}$")
            self.assertRegex(pr["naissance"][1], r"^[^()]+ \([^()]+\)$", "lieu : « Ville (département ou pays) »")
            self.assertTrue(pr["formation"] and pr["profession"])
            self.assertTrue(pr["wikipedia"].startswith("https://fr.wikipedia.org/wiki/"))
            ph = portraits.PORTRAITS[cid]
            self.assertTrue(ph["page"].startswith("https://commons.wikimedia.org/wiki/File:"))
            self.assertTrue(ph["auteur"] and ph["licence"] and ph["licence_url"].startswith("https://"))
            img = racine / "assets" / "img" / "candidats" / f"{cid}.jpg"
            self.assertTrue(img.exists(), f"portrait manquant : {img}")
            self.assertEqual(img.read_bytes()[:2], bytes([0xFF, 0xD8]), "JPEG attendu")

    def test_recadrage_3_4(self):
        from PIL import Image
        import portraits
        for taille in ((960, 1440), (1200, 800), (300, 400)):
            self.assertEqual(portraits.recadrer(Image.new("RGB", taille)).size, portraits.TAILLE)


if __name__ == "__main__":
    unittest.main()
