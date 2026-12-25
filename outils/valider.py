"""Valide un pack de données et génère data/donnees.js (chargeable en file://).

Usage :
    python outils/valider.py [chemin_du_pack.json]     # contrôle seul
    python outils/valider.py --publier                  # contrôle + génère donnees.js
Code de sortie 0 si aucune erreur.
"""
import hashlib
import json
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
VALEURS = {-1, 0, 0.5, 1}
TYPES_SOURCE = {"site_officiel", "programme_pdf", "reseau_social", "presse", "interview", "vote"}
# Paires où un candidat a la même valeur, examinées et conservées (docs/regles_saisie_positions.md, R4)
PAIRES_EXAMINEES = {("zemmour", "eco1"), ("tondelier", "eco3"), ("philippot", "jus6"),
                    # Actualisation du 15/11/2026, examinées le 26/11/2026, validées par l'éditeur le 27/11/2026
                    ("lisnard", "eco7"), ("philippe", "jus6"), ("melenchon", "eu1"),
                    # Troisième option (R4), validée par l'éditeur le 27/11/2026
                    ("lepen", "eco11"),
                    # Position intermédiaire explicite (octroi de mer conservé ou remplacé selon la production
                    # locale), examinée le 28/11/2026, à valider par l'éditeur (note n°11)
                    ("dupont_aignan", "om4"),
                    # Positions intermédiaires explicites (relevés du 28/11 de Retailleau et Lisnard),
                    # examinées le 28/11/2026, à valider par l'éditeur (note n°14)
                    ("retailleau", "soli4"), ("retailleau", "ecl5"), ("retailleau", "num4"),
                    ("lisnard", "agri4"),
                    # Troisième option (aucun âge légal de départ), premier relevé de Villepin,
                    # examinée le 29/11/2026, à valider par l'éditeur (note n°15)
                    ("villepin", "retr1"),
                    # Positions intermédiaires explicites (complément du 12/12 de Le Pen : prix de l'électricité
                    # fixé en France mais renégocié avec les partenaires ; octroi de mer recentré), examinées le
                    # 15/12/2026, à valider par l'éditeur (note n°16)
                    ("lepen", "ecl5"), ("lepen", "om4"),
                    # Troisième option (aucun âge légal, durée de cotisation seule), complément du 12/12 d'Attal ;
                    # position intermédiaire (soutien à l'Ukraine hors missiles longue portée, priorité à la
                    # diplomatie), complément du 05/12 de Mélenchon ; examinées le 15/12/2026 (note n°16)
                    ("attal", "retr1"), ("melenchon", "eu8"),
                    # Troisième option (ISF rétabli, sans taxe Zucman), relevé du 19/12 de Villepin,
                    # examinée le 25/12/2026, à valider par l'éditeur (note n°18)
                    ("villepin", "eco11"),
                    # san10/san11, examinées le 25/12/2026, à valider par l'éditeur : partage réduit aux soins
                    # optionnels (position intermédiaire) ; guichet unique public ou privé (troisième option)
                    ("tondelier", "san10"), ("lisnard", "san10")}


def valider(pack):
    erreurs, alertes = [], []
    for cle in ("format", "version", "date", "origine", "themes", "mesures", "candidats", "positions"):
        if cle not in pack:
            erreurs.append(f"Champ obligatoire manquant : {cle}")
    if erreurs:
        return erreurs, alertes

    def uniques(liste, nom):
        ids = [x.get("id") for x in liste]
        doublons = {i for i in ids if ids.count(i) > 1}
        if doublons:
            erreurs.append(f"{nom} : identifiants en double {sorted(doublons)}")
        return set(ids)

    themes = uniques(pack["themes"], "Thèmes")
    mesures = uniques(pack["mesures"], "Mesures")
    candidats = uniques(pack["candidats"], "Candidats")

    for m in pack["mesures"]:
        if m.get("theme") not in themes:
            erreurs.append(f"Mesure {m['id']} : thème inconnu {m.get('theme')}")
        if not m.get("intitule"):
            erreurs.append(f"Mesure {m['id']} : intitulé vide")
        o = m.get("opposee_a")
        if o and o not in mesures:
            erreurs.append(f"Mesure {m['id']} : mesure opposée inconnue {o}")
    retires = set()
    for c in pack["candidats"]:
        if not c.get("nom"):
            erreurs.append(f"Candidat {c['id']} : nom vide")
        if c.get("statut") == "retire":
            retires.add(c["id"])
            if not (c.get("retrait") or {}).get("date"):
                alertes.append(f"Candidat {c['id']} : candidature retirée sans date de retrait")

    vues = set()
    for p in pack["positions"]:
        cle = (p.get("candidat"), p.get("mesure"))
        if cle in vues:
            erreurs.append(f"Position en double : {cle}")
        vues.add(cle)
        if p.get("candidat") not in candidats:
            erreurs.append(f"Position {cle} : candidat inconnu")
        if p.get("mesure") not in mesures:
            erreurs.append(f"Position {cle} : mesure inconnue")
        if p.get("valeur") not in VALEURS:
            erreurs.append(f"Position {cle} : valeur invalide {p.get('valeur')}")
        if p.get("valeur") != 0 and not p.get("source_url"):
            erreurs.append(f"Position {cle} : source obligatoire")
        if p.get("source_type") and p["source_type"] not in TYPES_SOURCE:
            alertes.append(f"Position {cle} : type de source inconnu {p['source_type']}")

    # Règles de saisie R4/R5 (docs/regles_saisie_positions.md)
    val = {(p.get("candidat"), p.get("mesure")): p for p in pack["positions"] if p.get("valeur")}
    for m in pack["mesures"]:
        o = m.get("opposee_a")
        if not o or m["id"] > o:   # chaque paire une seule fois
            continue
        for c in candidats:
            a, b = val.get((c, m["id"])), val.get((c, o))
            if a and b and a["valeur"] == b["valeur"] and (c, m["id"]) not in PAIRES_EXAMINEES:
                motif = "jamais « soutient » sur les deux" if a["valeur"] == 1 else "troisième option ou position intermédiaire ? sinon renvoi dos à dos (R3)"
                alertes.append(f"Candidat {c} : même valeur {a['valeur']} sur la paire {m['id']} ↔ {o} ({motif})")
    for cle, p in val.items():
        if p.get("source_type") == "presse" and not p.get("a_confirmer"):
            alertes.append(f"Position {cle} : source de presse non marquée « à confirmer » (R5)")

    # Couverture : chaque candidat devrait se prononcer sur chaque mesure active
    actives = {m["id"] for m in pack["mesures"] if m.get("actif", True)}
    for c in candidats - retires:   # une candidature retirée n'est plus complétée
        exprimees = {p["mesure"] for p in pack["positions"] if p["candidat"] == c and p["valeur"] != 0}
        taux = len(exprimees & actives) / len(actives) if actives else 0
        if taux < 0.5:
            alertes.append(f"Candidat {c} : couverture faible ({taux:.0%})")
    if not pack.get("licence"):
        alertes.append("Licence des données non indiquée (champ « licence », ex. CC BY-SA 4.0)")
    st = pack.get("second_tour")
    if st and st.get("actif"):
        q = st.get("qualifies") or []
        if len(q) != 2 or len(set(q)) != 2 or not set(q) <= candidats:
            erreurs.append("Second tour actif : il faut exactement deux candidats qualifiés, différents et existants")
        elif set(q) & retires:
            erreurs.append("Second tour actif : un candidat qualifié a le statut « retire »")
    for t in themes:
        n = sum(1 for m in pack["mesures"] if m["theme"] == t)
        if n < 2:
            alertes.append(f"Thème {t} : moins de 2 mesures")
    return erreurs, alertes


sys.stdout.reconfigure(encoding="utf-8") if hasattr(sys.stdout, "reconfigure") else None


def main(argv):
    publier = "--publier" in argv
    args = [a for a in argv if not a.startswith("--")]
    chemin = Path(args[0]) if args else RACINE / "data" / "donnees.json"
    brut = chemin.read_bytes()
    try:
        pack = json.loads(brut.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as e:
        print(f"ERREUR : JSON illisible ({e})")
        return 1
    erreurs, alertes = valider(pack)
    for a in alertes:
        print(f"Alerte : {a}")
    for e in erreurs:
        print(f"ERREUR : {e}")
    print(f"{len(pack.get('candidats', []))} candidats, {len(pack.get('mesures', []))} mesures, "
          f"{len(pack.get('positions', []))} positions — SHA-256 {hashlib.sha256(brut).hexdigest()}")
    if erreurs:
        return 1
    if publier:
        js = RACINE / "data" / "donnees.js"
        js.write_text("// Fichier généré par outils/valider.py --publier : ne pas modifier.\n"
                      "window.DONNEES = " + json.dumps(pack, ensure_ascii=False) + ";\n",
                      encoding="utf-8")
        print(f"Généré : {js}")
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
