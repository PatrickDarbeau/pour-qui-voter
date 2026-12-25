# Notice du développeur — suivi du projet et mise à jour des données

Ce document de travail sert au mainteneur. Mettez-le à jour à chaque lot terminé et à chaque pack publié.
Les règles du projet se trouvent dans le [cahier des charges](../CAHIER_DES_CHARGES.md) : §9 bis pour la procédure, §9 ter pour la gouvernance des données, §10 pour le planning.

\---

## 1\. Suivi des lots de développement

État : ✅ terminé · 🔄 en cours · ⏳ à faire

|Lot|Contenu|Échéance visée|État|Commit / remarque|
|-|-|-|-|-|
|L1|Format `donnees.json`, validateur, jeu de démonstration|12/11/2026|✅|`913fc2f`|
|L2|Parcours électeur, calcul du score, interface « bulletin de vote »|12/11/2026|✅|`913fc2f` — reste à vérifier l'ouverture par double-clic|
|L3|Mode Édition : CRUD, matrice mesures × candidats, import/export|27/11/2026|✅|voir journal (12/11/2026)|
|L4|Résultats détaillés (graphique par thème), export PDF, lien de partage|04/12/2026|✅|radar + carte de chaleur, impression, partage|
|L5|`outils/maj.py`, import/export de packs (F29 à F40)|18/12/2026|✅|`maj.py` candidats/collecter/diff/publier ; import avec aperçu, empreinte, fusion|
|L6|Accessibilité, tests, paquet ZIP, démo en ligne, mode second tour|08/01/2027|✅|`paquet.py`, tests hors ligne et Python, mode démo, second tour, workflow Pages manuel|
|L7|Recherche et saisie des données réelles, puis packs réguliers|dès le 11/01/2027|⏳|avec Hermès pour la recherche|
|—|**Jalon : version complète publiée**|**15/03/2027**|⏳|impératif|

> À chaque lot terminé : cocher la ligne, noter le commit et ajouter une entrée au §5 (journal).

\---

## 2\. Échéancier des packs de données

Règle (CDC §9 ter) : un pack par mois jusqu'à fin janvier 2027, puis un par semaine jusqu'au premier tour.
Les packs hebdomadaires sont publiés le **vendredi**.

|N°|Date|Type|Contenu attendu|État|
|-|-|-|-|-|
|P0|12/11/2026|démo|Candidats fictifs (actuel)|✅|
|P1|15/01/2027|mensuel|Premier pack réel : candidats déclarés ou pressentis, 15 thèmes, 120 mesures minimum|⏳|
|P2|29/01/2027|mensuel|Compléments, corrections|⏳|
|P3|05/02/2027|hebdo||⏳|
|P4|12/02/2027|hebdo||⏳|
|P5|19/02/2027|hebdo||⏳|
|P6|26/02/2027|hebdo||⏳|
|P7|05/03/2027|hebdo||⏳|
|P8|12/03/2027|hebdo|Pack livré avec la version complète (jalon du 15/03)|⏳|
|PX|publication de la liste officielle (date à confirmer, vers mi-mars)|exceptionnel|Retrait des non-qualifiés, statut « officiellement qualifié »|⏳|
|P9|19/03/2027|hebdo||⏳|
|P10|26/03/2027|hebdo||⏳|
|P11|02/04/2027|hebdo||⏳|
|P12|09/04/2027|hebdo|**Dernier pack avant le premier tour (11/04)**|⏳|
|P13|—|—|Supprimé : élection avancée d'une semaine (annonce du 23/12/2026)|—|
|P14|12/04/2027|second tour|Deux candidats qualifiés, mode second tour activé|⏳|
|P15|19/04/2027|hebdo|Ajustements avant le second tour (25/04)|⏳|
|PF|26/04/2027|final|Pack archivé, fin de la maintenance|⏳|

Le **jeudi précédent**, le développeur lance la collecte (étapes 1 à 3). Le **vendredi**, il fait la relecture et la publication (étapes 4 à 6).

\---

## 3\. Réaliser un pack : pas à pas

> Les commandes `maj.py` sont disponibles. L'étape 3 (extraction) reste manuelle, dans le mode Édition de l'application ; exportez ensuite le pack (JSON) et copiez-le dans `data/donnees.json` avant l'étape 5.

### Pack de démonstration (candidats fictifs)
- Il est conservé à part : `data/demo/donnees-demo.json`. Les données réelles, dans `data/donnees.json`, peuvent évoluer sans le toucher.
- Pour le régénérer : `python outils/demo.py`. L'option `--installer` le copie aussi dans `data/donnees.json`, pour des tests seulement.
- Il est fourni dans l'archive ZIP (`exemples/donnees-demo.json`) et s'importe dans l'application.
- Pour la démo en ligne : workflow « Démo en ligne », choix `demo` (candidats fictifs) ou `reelles`.

### Après le premier tour — activer le mode second tour

* \[ ] Dans Édition › Candidats, section « Mode second tour » : choisir les deux qualifiés, cocher « Activer ».
* \[ ] Exporter le pack, le copier dans `data/donnees.json`, puis publier (pack P14 du 12/04/2027).

### Étape 1 — Veille des candidats (30 min)

* \[ ] Consulter les annonces de candidature, de retrait et de ralliement de la semaine.
* \[ ] À partir de mars : consulter les publications du Conseil constitutionnel (parrainages, puis liste officielle).
* \[ ] Mettre à jour la liste : ajouter ou retirer des candidats, changer le `statut`, renseigner `site\_officiel` et `pages\_programme`.
* Commande : `python outils/maj.py candidats`

### Étape 2 — Collecte des sources (1 à 2 h)

* \[ ] Pour chaque candidat, ouvrir son **site officiel** et repérer les pages programme, les pages thématiques et les PDF.
* \[ ] Archiver chaque page et chaque PDF dans `data/sources/AAAA-MM-JJ/<candidat>/`, en notant l'URL et la date de consultation.
* \[ ] Compléter avec la presse ou les interviews si le site officiel est muet sur une mesure.
* Commande : `python outils/maj.py collecter` (elle archive les pages et signale celles qui ont changé depuis la collecte précédente)
* Hermès peut être sollicité pour cette recherche. Ses résultats sont toujours à vérifier.

### Étape 3 — Extraction (2 à 4 h)

* \[ ] Commencer par les pages signalées comme modifiées.
* \[ ] Pour chaque proposition repérée, la rattacher à une mesure existante, ou créer une nouvelle mesure formulée de façon **neutre**, sans nom de candidat.
* \[ ] Noter la position (+1, +0,5, 0 ou −1), la source (`source\_url`, `source\_type`, `source\_date`) et une citation courte.
* \[ ] Une source qui n'est ni le site officiel ni le programme doit être marquée `a\_confirmer: true`.
* Résultat : `brouillon.json`

### Étape 4 — Relecture humaine (obligatoire)

* \[ ] Relire **chaque** position modifiée ou ajoutée, en ouvrant la source.
* \[ ] Vérifier la neutralité des intitulés de mesures.
* \[ ] Vérifier l'équilibre : même effort de recherche pour chaque candidat.

### Étape 5 — Contrôle

```bash
python outils/valider.py
```

* \[ ] Aucune ERREUR.
* \[ ] Les alertes (couverture faible, thème trop pauvre) sont expliquées ou corrigées.
* \[ ] `node tests/score.test.js` passe.

### Étape 6 — Publication

```bash
python outils/maj.py publier --version AAAA.MM.JJ
```

* \[ ] La commande valide le pack, fixe la version et la date, retire les marques « modifié localement », rédige le `journal` à partir des différences avec le pack précédent (ou utilisez `--journal "texte"`), puis génère `data/donnees.js`.
* \[ ] Elle écrit `dist/donnees-AAAA-MM-JJ.json` et son fichier `.sha256`, et affiche la **ligne à copier dans le registre** (§4).
* \[ ] Pour comparer deux packs à tout moment : `python outils/maj.py diff ancien.json nouveau.json`.
* \[ ] Construire le ZIP de l'application : `python outils/paquet.py` (écrit `dist/pour-qui-voter-<version>.zip` et son `.sha256`).
* \[ ] Vérifier l'archive : `node tests/hors\_ligne.mjs` (ouverture par double-clic, aucune requête réseau).
* \[ ] Publier le pack, son empreinte et le ZIP sur la page de démonstration et sur le dépôt.
* \[ ] Commit : `git commit -m "Pack PN du JJ/MM/AAAA"` puis `git tag pack-AAAA-MM-JJ`.
* \[ ] Mettre à jour le §2 (état ✅) et le §4 (registre).

\---

## 4\. Registre des packs publiés

|N°|Version|Date|Candidats|Mesures|Positions|SHA-256 (16 premiers caractères)|Principales modifications|
|-|-|-|-|-|-|-|-|
|P0|2026.11.12-demo|12/11/2026|4 (fictifs)|20|80|`8a0762515f617e00`|Jeu de démonstration (republié avec `maj.py publier`)|

\---

## 5\. Journal du projet

|Date|Événement|Commit|
|-|-|-|
|12/11/2026|Cahier des charges rédigé et validé : installation locale, données issues des sites officiels, démo en ligne secondaire, gouvernance des packs, dates des deux tours.|—|
|12/11/2026|**Lots 1 et 2** : format des données, validateur, jeu de démonstration (candidats fictifs), parcours électeur, calcul du score testé, interface « bulletin de vote ».|`913fc2f`|
|12/11/2026|Notice du développeur créée (suivi des lots, échéancier des packs, procédure).|`86d2bbc`|
|12/11/2026|Dépôt GitHub privé créé (PatrickDarbeau/pour-qui-voter) ; adresse e-mail des commits remplacée par l'adresse anonyme GitHub (historique réécrit).|`752caa2`|
|12/11/2026|Résultats groupés par thème ; en-tête civique avec messages contre l'abstention.|`51e6f9d`|
|12/11/2026|Couleur propre à chaque thème ; correction de la politique de sécurité qui bloquait les barres de score.|`c033da7`|
|12/11/2026|**Lot 3** : mode Édition (thèmes, mesures, candidats, matrice des positions sourcées, import/export JSON et CSV, sauvegarde et restauration).|`609cd5b`|
|12/11/2026|Kit de campagne de promotion (YouTube, LinkedIn, X, Substack, autres canaux).|`29b4cdb`|
|12/11/2026|Édition › Mesures : sections dépliables par thème, filtre, ajout direct dans un thème.|`ee3b7c6`|
|12/11/2026|Thèmes prioritaires : pastille « ✓ Prioritaire » à la place de la croix.|`624df42`|
|12/11/2026|Page Méthode réécrite en langage simple, avec exemple chiffré.|`145d27c`|
|12/11/2026|Accueil : boutons Poursuivre, Voir mes résultats, Recommencer à zéro.|`81854de`|
|12/11/2026|Page Aide (questions fréquentes) et bulles d'aide au survol.|`c9959af`|
|12/11/2026|Fenêtre d'avertissement au démarrage (outil non officiel, aide à la décision).|`1d4e926`|
|12/11/2026|**Lot 4** : radar et tableau coloré par thème, mise en page PDF, lien de partage avec avertissement.|`068f716`|
|12/11/2026|PDF testé avec un vrai rendu Chrome et corrigé (4 pages) ; script `tests/pdf.mjs` et exemple.|`c16d4fe`|
|12/11/2026|Usage pédagogique et adaptation à d'autres élections (avertissement et Aide).|`d431e53`|
|12/11/2026|Page Aide : boutons Retour et Continuer le questionnaire.|`dabf007`|
|12/11/2026|Note sur les dons rédigée ; **mise en place reportée** (voir §7).|`c722160`|
|12/11/2026|Notice : décisions reportées et points à vérifier (§7).|`0377175`|
|12/11/2026|**Lot 5** : `outils/maj.py` (candidats, collecter, diff, publier) ; import de pack avec aperçu des changements, empreinte SHA-256, contrôle de version et choix pour les modifications locales. Pack de démo republié.|`9d51ff6`|
|12/11/2026|**Lot 6** : mode second tour (réglage dans Édition › Candidats), mode démo en ligne (bandeau, édition désactivée), accessibilité (lien d'évitement, titres de page, barres de progression), archive ZIP avec lanceurs, test hors ligne (13 contrôles) et tests Python (11), workflow GitHub Pages manuel.|`0566b4f`|
|12/11/2026|Règle adoptée : le journal est mis à jour après chaque lot ou mise à jour, dans le même commit.|—|
|12/11/2026|Page Méthode, §2 : rappel que thèmes prioritaires et mesures essentielles sont facultatifs.|`a90bb84`|
|12/11/2026|Page Méthode : boutons en bas de page (Retour, Voir mes résultats, Continuer le questionnaire), communs avec l'Aide.|`6c7b3ae`|
|12/11/2026|Accueil : « ? » rouge sur le bulletin animé qui tombe dans l'urne.|`5e9f0e3`|
|12/11/2026|Accueil, étape 3 : « détail des accords et désaccords avec les candidats ».|`4266ce4`|
|12/11/2026|Aide : nouvelle question « Et pour le second tour ? » (pack du 19/04, réponses conservées, activation manuelle).|`1e4ff84`|
|12/11/2026|Fiche candidat : boutons « ← Tous les candidats » et « Voir mes résultats » en bas de page.|`e1e89c8`|
|12/11/2026|Note sur les licences et la responsabilité ([LICENCES.md](LICENCES.md)) ; décision en attente (§7).|`9411627`|
|12/11/2026|Licences adoptées : **EUPL 1.2** (code) et **CC BY-SA 4.0** (données). Fichiers LICENCE, LICENCE-DONNEES, MENTIONS-LEGALES.md ; page « Mentions légales » et lien en pied de page ; champ `licence` dans les packs ; licences incluses dans l'archive ZIP ; test hors ligne étendu (15 contrôles).|`23bd0d1`|
|12/11/2026|Pack de démonstration (candidats fictifs) conservé à part dans `data/demo/donnees-demo.json` ; fourni dans l'archive (`exemples/`) ; choix « demo » ou « réelles » pour la démo en ligne ; question dans l'Aide ; test dédié.|`5211fcb`|
|12/11/2026|Démo en ligne : mode Édition en **essai** (thèmes, mesures, positions modifiables dans le navigateur du visiteur), **candidats verrouillés** (liste, fiches, second tour), import de packs désactivé ; CDC §6 bis, LISEZMOI et Aide mis à jour ; test hors ligne étendu (20 contrôles).|`2f836b2`|
|12/11/2026|**Lot 7 démarré** : note [lot_7_pas_a_pas.md](lot_7_pas_a_pas.md) (8 étapes) ; étape 1 validée — 17 thèmes (culture et outre-mer ajoutés).|`494b4a5`|
|12/11/2026|Lot 7, étape 2 : premières mesures rédigées à partir de propositions publiques, reformulées de façon neutre avec leurs contrepoints.|`d1072e7`|
|12/11/2026|Lot 7, étape 2 : **brouillon du catalogue** — 158 mesures sur 17 thèmes (20 issues de la démo, 17 contrepoints, 121 nouvelles), 8 à 12 par thème, mesures opposées reliées ; généré par `outils/catalogue.py` → `data/brouillon/catalogue.json` et [catalogue_mesures.md](catalogue_mesures.md).|`762fb75`|
|12/11/2026|Catalogue : plus aucune référence à une source d'inspiration externe ; les mesures sont reformulées et neutres (origine « nouveau »).|`a480918`|
|12/11/2026|Notice §7 : ajout du nettoyage de l'historique Git et du choix du nom affiché, à faire avant le passage en public.|`11896d3`|
|12/11/2026|Note [methode_choix_mesures.md](methode_choix_mesures.md) : méthode de choix des mesures, limites, améliorations possibles (A1–A6 avant le 15/01, B1–B3 pendant la campagne, C1–C4 outils).|`c216461`|
|12/11/2026|Bilan du catalogue [bilan_catalogue.md](bilan_catalogue.md), régénéré automatiquement par `python outils/catalogue.py` : 158 mesures, 49 paires opposées, 59 mesures sans contrepoint.|`36f2c1f`|
|12/11/2026|Reporté : ajout de contrepoints aux thèmes déséquilibrés (notice §7).|`db02c26`|
|12/11/2026|Lot 7, étape 3 : **recensement des candidats** ([recensement_candidats.md](recensement_candidats.md)) — 3 sources croisées (franceinfo, Candidator, République 2027) : 36 déclarés confirmés par au moins 2 sources, 13 à une seule source, 3 contradictoires, 9 pressentis. Soumis à validation avant les fiches de profil.|`cb63ce1`|
|12/11/2026|Lot 7, étape 3 : 10 candidats retenus (`candidatures_probables.txt`) ; **fiches de profil** en brouillon ([fiches_candidats.md](fiches_candidats.md)) générées par `outils/candidats.py` : biographies sourcées, sites vérifiés (1 site de campagne, 8 sites de parti ou mouvement, 1 sans site), couleurs neutres, points à vérifier listés.|`aac0103`|
|12/11/2026|Lot 7, étape 4 : **première collecte** ([collecte_2026-11-12.md](collecte_2026-11-12.md)) — 24 pages archivées ; pages programme trouvées pour 5 candidats (Glucksmann, Lisnard, Mélenchon, Philippe, Retailleau) ; à compléter pour Attal, Le Pen (site protégé), Riner, Roussel, Zemmour. `maj.py collecter` : options `--pack` et `--decouvrir`, respect de robots.txt, pause d'une seconde.|`a4ae818`|
|12/11/2026|Lot 7, étape 4 : recherche complémentaire — sites de campagne trouvés pour **Roussel** (fabienroussel2027.fr) et **Zemmour** (ericzemmour.fr), collectés ; 7 candidats sur 10 avec pages programme. Restent Attal, Le Pen et Riner. Sites écartés après vérification : ancien site des législatives 2024 d'Attal, domaines parqués au nom de Marine Le Pen.|`8594029`|
|12/11/2026|Lot 7, étape 5 : **positions de Jean-Luc Mélenchon** en brouillon ([positions_melenchon.md](positions_melenchon.md)) — 111 mesures sur 158 (61 soutient, 10 en partie, 40 s'oppose ; 10 à confirmer), chacune avec extrait et lien vers le chapitre de « L'Avenir en commun » (6e éd.). Le PDF du site (contrat NFP 2024) a été écarté. Outil `outils/positions.py`.|`6b90f3b`|
|12/11/2026|Lot 7, étape 5 : **positions de David Lisnard** en brouillon ([positions_lisnard.md](positions_lisnard.md)) — 45 mesures sur 158, chacune avec extrait et lien vers la page du programme de Nouvelle Énergie (3 axes + 5 pages thématiques, ajoutées à la collecte).|`84e0e83`|
|12/11/2026|Lot 7, étape 5 : **positions de Bruno Retailleau** en brouillon ([positions_retailleau.md](positions_retailleau.md)) — 28 mesures sur 158, sourcées dans les propositions des Républicains (page + 8 PDF ajoutés à la collecte). Thèmes non couverts par ces documents : immigration, sécurité, justice, santé, institutions, Europe. Bibliothèque `pypdf` installée pour lire les PDF.|`d790a0d`|
|12/11/2026|Lot 7, étape 5 : positions de **Bruno Retailleau** complétées par 18 tribunes et entretiens du candidat publiés sur le site de LR (35 h, retraites, référendum et Constitution, Europe, immigration, justice des mineurs, fin de vie, politique familiale) : 44 mesures sur 158 (contre 28).|`d3d2d35`|
|12/11/2026|Lot 7, étape 5 : **positions de Raphaël Glucksmann** en brouillon ([positions_glucksmann.md](positions_glucksmann.md)) — 50 mesures sur 158, sourcées dans le livret de campagne « Révolution écologique » (glucks2027.fr) et le projet « Acte I » de Place publique. Fiche mise à jour : primaire gagnée le 11/10/2026 (66,17 %), site de campagne glucks2027.fr.|`c6aa556`|
|12/11/2026|Lot 7, étape 5 : **positions d'Édouard Philippe** en brouillon ([positions_philippe.md](positions_philippe.md)) — 46 mesures sur 158, sourcées dans le programme de son site de campagne edouardphilippe.fr (15 thèmes, mis à jour le 12/11/2026). Fiche : site de campagne au lieu du site d'Horizons.|`db2a762`|
|12/11/2026|**Pack de test** installé dans l'application (`outils/assembler.py --installer`) : 158 mesures, 5 candidats (Glucksmann, Lisnard, Mélenchon, Philippe, Retailleau), 296 positions ; version `2026.11.12-test`, marqué « brouillon » (bandeau « données provisoires »). Alerte ajoutée si les réponses enregistrées ou des données locales ne correspondent plus au pack. Tous les tests passent. Saisie des 5 autres candidats en pause.|`a1ab527`|
|13/11/2026|Lot 7 : outil `comparer.py` (analyse comparative) + **note d'enseignements n°1** (`docs/enseignements/`) ; pack de test à **10 candidats** — les 5 sans positions (Attal, Le Pen, Riner, Roussel, Zemmour) sont hors classement et signalés « positions non encore saisies »|7198626|
|13/11/2026|Interface : consignes numérotées en tête du parcours — 1 thèmes prioritaires (facultatif), 2 avis et ★ essentielles, 3 classement et détail sourcé|76b9445|
|13/11/2026|Édition › Positions : ascenseur horizontal en haut du tableau, synchronisé avec celui du bas (masqué si le tableau tient en largeur)|00e5ee4|
|13/11/2026|Lot 7 : positions d'**Attal** (27, site attalpresident.fr trouvé), **Roussel** (27, plan Jeunesse + cahiers PCF), **Zemmour** (15, priorités) — 8 candidats, 365 positions ; Le Pen et Riner toujours sans source ; **note d'enseignements n°2**|46dd648|
|13/11/2026|Lot 7 : recherche **Le Pen / Riner confiée à Hermès** (rapport archivé, citations vérifiées) — site marinelepen.com trouvé, **Le Pen 15 positions** ; Riner sans position (3 pistes de presse seulement) ; 9 candidats, 380 positions ; **note d'enseignements n°3**|766a42d|
|13/11/2026|Lot 7 : **veille programmée chez Hermès par SSH** (file GLM) — consignes dans `docs/hermes/` : 18/11 (réforme des retraites de Le Pen, site de Riner), 23/11 (meeting de Zemmour à Toulon, site de Riner) ; ajout automatique à la file à 9 h ces jours-là ; tâche créée seule par Hermès depuis l'interface web supprimée|b2f267d|
|13/11/2026|Lot 7 : **couleurs des candidats** relevées dans le mode Édition et mises par défaut (choix de l'éditeur : tendance politique, remplace la palette neutre) ; **fiches complétées depuis Wikipédia** (date et lieu de naissance, âge calculé, formation, profession, lien vers l'article) ; **portraits libres** de Wikimedia Commons recadrés en 3:4 (`outils/portraits.py`, crédits sous chaque photo et dans les mentions légales) ; fiche au format uniforme (photo, identité, parcours, positions) et vignettes dans la liste|5d49d88|
|13/11/2026|**README.md en anglais** pour GitHub (présentation, principes, état, commandes, licences) ; lien croisé avec LISEZMOI.md|7b7f6ef|
|13/11/2026|**Captures d'écran dans le README** (accueil, questionnaire, candidats), dans docs/captures/|15dc162|
|13/11/2026|**LISEZMOI.md aligné sur README.md** : version française complète (captures, principes, état, organisation, commandes, contribution, licences)|fcf9681|
|13/11/2026|**Chapitre « Résultats - Méthode »** dans README.md et LISEZMOI.md : contenu de la page de résultats, calcul du score, exemple chiffré, origine des positions ; capture des résultats prise avec le pack de démonstration (candidats fictifs)|f0d33a9|
|13/11/2026|**Dépôt GitHub rendu public** à la demande de l'auteur (historique vérifié : adresses noreply seulement, aucun secret) ; README et LISEZMOI ne conditionnent plus la démo en ligne à la publication du dépôt|651d9c4|
|13/11/2026|**Première version publiée** (préversion v2026.11.13-test) : workflow « Version » (.github/workflows/release.yml) qui, à l'envoi d'une étiquette v<version du pack>, contrôle les données, construit l'archive ZIP et publie la release (préversion si « -test » ou « -demo ») avec le texte de docs/versions/<étiquette>.md ; liens de téléchargement vers /releases (la page /releases/latest ignore les préversions)|e6d4961|
|13/11/2026|**Démo en ligne publiée** sur GitHub Pages (source « GitHub Actions » activée ; workflow « Démo en ligne » lancé avec le pack de démonstration, candidats fictifs) : https://patrickdarbeau.github.io/pour-qui-voter/ ; adresse ajoutée au README et au LISEZMOI|fdcaba2|
|13/11/2026|**Lien vers le recensement des candidats** (docs/recensement_candidats.md) dans la section Documentation du README et du LISEZMOI|314121d|
|13/11/2026|**Recensement** : Christine Lagarde ajoutée aux pressentis (§D), absente de R27 et de Candidator, sources de presse Le Monde (06/11) et franceinfo (08/11)|a977071|
|13/11/2026|**README et LISEZMOI** : captures du radar (trois candidats les plus proches) et de la carte de chaleur (tous les candidats, thème par thème), rendu impression/PDF, pack de démonstration|bce3cff|
|13/11/2026|**README et LISEZMOI** : principe « Modifiable et personnalisable » (mode Édition : ajout, modification, suppression, export/import avec aperçu et sauvegarde) ; « Réutilisable » recentré sur les autres élections|f6a404b|
|13/11/2026|**Favicon** : urne stylisée reprenant le logo (fond bleu, bulletin rouge) en SVG, PNG 32 px et icône 180 px pour l'écran d'accueil des téléphones (assets/img/favicon*) ; déclaré dans index.html, compatible avec la CSP (img-src 'self') ; test hors ligne : 59 chargements locaux, aucune requête réseau|8fc2e6f|
|13/11/2026|**Démo en ligne redéployée** avec le favicon. Incident : l'exécution n° 2, lancée avec la valeur par défaut « reelles », a publié quelques minutes le pack de test (candidats réels, positions en brouillon) ; corrigé par l'exécution n° 3 avec le pack de démonstration (vérifié : 4 candidats fictifs, bandeaux de démo, favicon, console sans erreur)|b0bd994|
|13/11/2026|**Workflow « Démo en ligne »** : valeur par défaut passée à « demo » (candidats fictifs) pour éviter de publier par mégarde les données réelles non validées ; « reelles » doit être choisi explicitement|b71fd6f|
|13/11/2026|**Préversion v2026.11.13-test.2** (favicon ; données inchangées) ; option --version de outils/assembler.py pour publier plusieurs préversions le même jour|0b6eda0|
|13/11/2026|**Six candidats ajoutés** (Arthaud, Asselineau, Dupont-Aignan, Philippot, Ruffin, Tondelier) : fiches au format uniforme (Wikipédia, franceinfo), portraits libres (Commons), couleurs proposées à valider, sans positions (listés, non classés) ; pack 2026.11.13-test.3 (16 candidats) ; note d'enseignements n°4 et analyse comparative n°4 ; notes de la préversion test.3 prêtes|579d74f|
|14/11/2026|**Note aux candidats** (docs/candidats/note_aux_candidats.md) : invitation à transmettre le programme et à répondre aux 158 mesures, règles de prise en compte identiques pour tous ; questionnaire de réponse généré par outils/questionnaire.py (CSV + liste par thème) ; champs à compléter avant envoi : contact, date limite, signature|fe4587a|
|14/11/2026|**Note aux candidats** : date limite d'envoi fixée au 5 janvier 2027 (pour figurer dans le pack du 15 janvier)|453f6ce|
|14/11/2026|**Recherche des positions confiée à Hermès** pour les six candidats ajoutés (consigne docs/hermes/consigne_positions_2026-11-14.md, une tâche par candidat, file GLM, flux pqv) ; publication de la préversion test.3 suspendue jusqu'à la saisie des positions|4a29cbf|
|14/11/2026|**Veille hebdomadaire d'Hermès** : crontab de la VM (samedi 07:00, première exécution le 21/11/2026) lançant docs/hermes/pqv_hebdo.sh, qui crée une tâche en pause par candidat de candidats_hebdo.txt et l'ajoute à la file GLM ; consigne docs/hermes/consigne_positions_hebdo.md (livrable daté, comparaison avec le relevé précédent) ; à modifier uniquement à la demande de l'éditeur|692c677|
|14/11/2026|**Veille Hermès robuste aux déconnexions** : rattrapage sur la VM (crontab toutes les 30 min et au démarrage, état par semaine dans ~/.hermes/state/) pour la veille hebdomadaire et les échéances ponctuelles (pqv_echeances.sh, veilles du 18/11 et du 23/11) ; livrables conservés sur la VM et rapatriés par outils/hermes_rapports.py ; outils/hermes_envoi.py génère positions_actuelles.md et synchronise la VM. Teddy Riner ajouté à la liste hebdomadaire ; les 9 candidats déjà saisis repris par groupes de 3 (mode « complément », un groupe par semaine à partir du 21/11/2026)|bb2fad6|
|14/11/2026|**Journal de suivi de la veille** (docs/hermes/journal_suivi.md), régénéré par outils/hermes_rapports.py : par tâche, semaine, candidat, mode, statut chez Hermès (livré, en cours, en file, terminé sans livrable), rapatriement et suite donnée (tenue dans docs/hermes/rapports_traites.txt)|d0fbf14|
|14/11/2026|**Premiers relevés d'Hermès rapatriés** (docs/hermes/rapports/) : Arthaud 33 positions, Asselineau 23, Dupont-Aignan 89, Philippot 67, Ruffin 57 — non encore vérifiés ni saisis. Tondelier en échec côté agent (03:10) : relancée (tâche feede97b8b6d), flux pqv repris (l'échec l'avait arrêté, ce qui aurait bloqué Riner)|30fb608|
|14/11/2026|**Relevé Tondelier rapatrié** après relance : 131 positions sur 158 (programme « Pour une prospérité écologique » et livrets de campagne), non encore vérifiées ni saisies. Riner mis en file à 07:00 par la veille hebdomadaire|58fb3aa|
|14/11/2026|**Positions des six candidats ajoutés** : relevés d'Hermès vérifiés citation par citation (script de téléchargement des sources et recherche mot pour mot) ; 393 positions saisies (Arthaud 31, Asselineau 23, Dupont-Aignan 85, Philippot 67, Ruffin 56, Tondelier 131), 19 écartées ; outils/positions.py accepte une date et un type de source par candidat ; pack 2026.11.13-test.3 réinstallé (15 candidats classés, 773 positions) ; note d'enseignements n°5 et analyse comparative 5 ; positions_actuelles envoyées à Hermès|3c83ecc|
|14/11/2026|**Teddy Riner** : premier relevé hebdomadaire d'Hermès (07:00 → 07:20) ; 4 positions vérifiées (BFMTV, reprise de l'entretien au Parisien), toutes à confirmer ; 16 candidats classés, 777 positions ; pack 2026.11.13-test.3 réinstallé ; note d'enseignements n°6 et analyse comparative 6|3967571|
|14/11/2026|**Préversion v2026.11.13-test.3 publiée** (workflow Version) : 16 candidats tous classés, 777 positions en brouillon ; archive téléchargée et contrôlée (empreinte SHA-256 conforme, pack 2026.11.13-test.3 dans l'archive)|a0a4886|
|14/11/2026|**Note de réflexion sur le catalogue des mesures** ([reflexion_catalogue_2026-11-14.md](reflexion_catalogue_2026-11-14.md)) : méthode de choix, part de subjectivité, limites visibles dans les données (orphelines, unanimités, débats absents, paires piégées), propositions A/B/C en attente de décision de l'éditeur|bec50fc|
|14/11/2026|**Choix des mesures expliqué** (bloc C de la note de réflexion) : section « Le choix des mesures » dans le README et le LISEZMOI (méthode, part de subjectivité, limites, évolution du catalogue, liens) ; trois questions ajoutées à la FAQ de l'application (choix des mesures, propositions absentes, « soutient en partie » / « à confirmer » / « ne se prononce pas ») ; « à confirmer » couvre aussi les positions déduites|3bdcec9|
|14/11/2026|**Règles de saisie des positions** (bloc B2) : [regles_saisie_positions.md](regles_saisie_positions.md) (R1 valeurs, R2 mesures chiffrées, R3 renvoi dos à dos, R4 paires opposées, R5 « à confirmer », R6 citation) ; reprises dans la consigne d'Hermès (envoyée) ; valider.py signale paires de même valeur et presse non « à confirmer » (+ test) ; positions.py marque d'office la presse « à confirmer » ; 7 positions corrigées, 2 retirées (Arthaud eu1/eu2) ; pack installé renuméroté 2026.11.14-test (775 positions, non publié) ; note d'enseignements n°7|e4bb143|
|14/11/2026|**Catalogue : 7 paires ajoutées** (bloc A1, validé par l'éditeur, [propositions_A1_paires.md](propositions_A1_paires.md)) : zone euro (eu10/eu11), impôt minimal sur les très hauts patrimoines (eco11/eco12), commande publique « Buy French Act » (eco13/eco14), Sénat (ins13/ins14), VIe République (ins15/ins16), voitures thermiques 2035 (ecl11/ecl12), dépénalisation des drogues (sec10/sec11) ; peine de mort écartée par l'éditeur ; 172 mesures ; test du catalogue élargi à 16 mesures par thème pendant le brouillon (plafond A4 au pack réel) ; pack 2026.11.14-test réinstallé, questionnaire et liste des mesures régénérés ; consigne d'Hermès mise à jour et envoyée (nouvelles mesures en priorité)|340d22b|
|14/11/2026|Piste A6 notée dans la note de réflexion sur le catalogue : dédoubler les thèmes les plus chargés (Économie, Institutions, Europe) plutôt que plafonner — à étudier plus tard|3ad8e57|
|14/11/2026|**Note de transparence sur la méthode de développement** ([methode_developpement.md](methode_developpement.md)) : rôle de Claude (Opus 5.5), d'Hermès (GLM 5.3) et du développeur, mis en parallèle (apport de l'IA, imagination et arbitrage humains), circulation du travail, garde-fous et limites ; liée depuis le README et le LISEZMOI|3de3be2|
|14/11/2026|Note de transparence revue à la demande du développeur : limites du contrôle humain (moyens en temps et en effectifs) et confiance assumée, encadrée et révocable envers l'IA ; exemples d'arbitrages retirés|cda3898|
|14/11/2026|Note de transparence : « rien de ce qu'Hermès produit n'est saisi sans un minimum de vérification » (formulation de l'éditeur)|8e14649|
|14/11/2026|Note de transparence : partie 6 « Position de l'éditeur sur les questions éthiques » (jugement personnel, comparaison avec les médias d'opinion, liberté d'opinion et d'expression, DDHC art. 10 et 11, absence de ligne défendue)|ca12c83|
|14/11/2026|FAQ : question « Comment cet outil est-il fabriqué ? Quelle place pour l'intelligence artificielle ? », avec un lien vers la note de transparence (methode_developpement.md)|0a57c6d|
|14/11/2026|**Kit de campagne mis à jour** (docs/promotion/CAMPAGNE.md) : liens réels (démo, téléchargement, dépôt, note de transparence, note aux candidats), règles « transparence sur l'IA » et « préversions », arguments « modifiable » et « choix assumés », calendrier complété (fondations faites, envoi de la note aux candidats avant le 5/01/2027, appel aux relecteurs), mention de l'IA dans la vidéo, LinkedIn, X, Substack et le courriel aux enseignants, captures disponibles|aab1eb8|
|14/11/2026|**Actualisation du 15/11/2026 programmée** (demande de l'éditeur) : 9 tâches Hermès en pause, une par candidat saisi les 12-13/11 (mode « complément » : 14 nouvelles mesures, règles R1-R6, nouveautés), puis un rapport de synthèse `2026-11-15_veille-actualisation.md` ; mises en file le 15/11 à 07:00 par pqv_echeances.sh (rattrapage si la VM est éteinte) ; consigne docs/hermes/consigne_actualisation_2026-11-15.md, script docs/hermes/pqv_actualisation_2026-11-15.sh|a703294|
|14/11/2026|**Audit de sécurité des accès externes** (dépôt, GitHub, VM d'Hermès), en lecture seule ; rapport détaillé **privé**, hors dépôt (dossier `prive/`, ajouté au .gitignore) ; corrections à appliquer par le développeur|a703294|
|14/11/2026|**Politique de sécurité** (SECURITY.md) : signalement privé des failles par GitHub, intégrité des données traitée comme un enjeu de sécurité, désaccords sur les positions renvoyés aux tickets publics, délais, versions suivies, vérification SHA-256 des archives|778a4a2|
|15/11/2026|**Actualisation du 15/11 terminée chez Hermès** (9 candidats + synthèse, sans échec, 07:05 → 11:10) ; 10 livrables rapatriés dans docs/hermes/rapports/, non encore vérifiés ni saisis ; outils/hermes_rapports.py passe par le client OpenSSH de Windows (clé SSH désormais protégée par une phrase de passe, chargée dans ssh-agent)|10127bd|
|26/11/2026|**Livrables d'Hermès rapatriés** : veille du 18/11 (réforme des retraites de Le Pen présentée le 17/11, sources de presse ; site de Riner toujours inaccessible) et relevés hebdomadaires du 21/11 (Arthaud, Asselineau, Dupont-Aignan, Philippot, Riner), non encore vérifiés ni saisis. Ruffin en échec côté agent le 21/11 09:45 (« database is locked »), sans livrable ; flux pqv arrêté et file GLM en pause : Tondelier, Le Pen, Zemmour, Attal (21/11) et la veille du 23/11 restent en attente|—|
|26/11/2026|**Ruffin relancé** (tâche 289cadc28738, en tête de file, livrable 2026-11-21_positions-ruffin.md) et **flux pqv repris** ; la file GLM reste en pause générale (autres flux arrêtés : biographies, romans)|—|
|26/11/2026|**File GLM remise en marche** à la demande de l'éditeur (seul le flux pqv est actif) : Ruffin lancé à 19:02, puis Tondelier, Le Pen, Zemmour, Attal et la veille du 23/11|—|
|26/11/2026|**Actualisation du 15/11 vérifiée et saisie** : 172 positions proposées par Hermès, citations cherchées mot pour mot dans les sources téléchargées (145 retrouvées d'emblée, 27 examinées une à une) ; 135 positions ajoutées, 8 valeurs corrigées et 1 retrait (Glucksmann sec8), 52 « à confirmer » levés, 16 positions écartées (vidéos, articles payants, citations introuvables, déductions non fondées) ; site d'Édouard Philippe refondu le 18/11 : eu7 et jus5 corrigées, 6 citations reprises ; positions.py accepte une date de source par position ; paires Lisnard eco7/eco8, Philippe jus6/jus7, Mélenchon eu1/eu2 examinées ; pack 2026.11.26-test installé (909 positions, non publié) ; note d'enseignements n°8 et analyse comparative 8 ; 4 points à arbitrer par l'éditeur (note n°8, §4)|—|
|26/11/2026|`outils/hermes_envoi.py` passe lui aussi par le client OpenSSH de Windows (l'envoi échouait depuis l'ajout de la phrase de passe) ; positions à jour (909) envoyées à Hermès|—|
|27/11/2026|Arbitrage n°3 de la note n°8 : nouveau type de source `reseau_social` (compte officiel du candidat), ajouté au validateur, à l'éditeur, au cahier des charges et à la règle R6 ; Zemmour ecl11/ecl12 reclassées.|`outils/valider.py`, `assets/js/edition.js`, `docs/regles_saisie_positions.md`|
|27/11/2026|Arbitrage n°4 de la note n°8 : mesures ecl11/ecl12 (voitures thermiques) reformulées pour tenir compte de la proposition d'assouplissement européen de décembre 2025 ; 7 positions relues, valeurs inchangées ; catalogue, questionnaire et pack régénérés, envoyés à Hermès|`outils/catalogue.py`|
|27/11/2026|Arbitrage n°5 de la note n°8 : les trois paires conservées (Lisnard eco7/eco8, Philippe jus6/jus7, Mélenchon eu1/eu2) sont validées par l'éditeur|`docs/enseignements/2026-11-26_recensement_8.md`|
|27/11/2026|Arbitrage n°2 de la note n°8 : Glucksmann, le projet officiel « Acte I » prime sur le tract « dix propositions » connu par la seule presse (edu4, trav1 inchangées)|`docs/enseignements/2026-11-26_recensement_8.md`|
|27/11/2026|Arbitrage n°1 de la note n°8 : Le Pen −1 sur eco11 et eco12 (troisième option R4, « impôt sur la fortune financière ») ; eco12 saisie sur source officielle, paire déclarée au validateur ; 910 positions. Tous les arbitrages de la note n°8 sont rendus|`outils/positions_lepen.py`, `outils/valider.py`|
|27/11/2026|**Veille du 18/11 et relevés du 21/11 vérifiés et saisis** : 254 positions proposées, citations cherchées mot pour mot (232 sur 248 retrouvées d'emblée, vidéos écartées), 208 positions existantes revérifiées (toutes en ligne) ; 34 positions ajoutées (Arthaud 3, Asselineau 8, Dupont-Aignan 15, Philippot 7, Le Pen 1), 17 écartées, 4 retraits d'Asselineau non retenus ; 944 positions ; note n°9 et analyse comparative n°9|`outils/positions_*.py`, `docs/enseignements/2026-11-27_recensement_9.md`|
|27/11/2026|Arbitrage n°1 de la note n°9 : Arthaud, R3 confirmée — le double rejet (libre-échange/protectionnisme, intégration européenne/retour aux nations) ne donne aucune position (eco14, agri4, agri5, eu1, eu2)|`docs/enseignements/2026-11-27_recensement_9.md`, `docs/regles_saisie_positions.md`|
|27/11/2026|Arbitrage n°2 de la note n°9 : Asselineau, les résumés d'entretiens publiés sur upr.fr restent de type `interview`, « à confirmer » (R5 précisée)|`docs/enseignements/2026-11-27_recensement_9.md`, `docs/regles_saisie_positions.md`|
|27/11/2026|Arbitrage n°3 de la note n°9 : Dupont-Aignan ins15 (−1) et ins16 (1) validées, « à confirmer » (déduites). Tous les arbitrages de la note n°9 sont rendus|`docs/enseignements/2026-11-27_recensement_9.md`|
|27/11/2026|Consigne hebdomadaire d'Hermès mise à jour (notes n°8 et n°9) : R3 par défaut pour tout double rejet, R4 « troisième option » limitée au même objet (exemples Le Pen / Arthaud), 0,5/0,5 seulement pour un intermédiaire affirmé, retraits vérifiés comme des ajouts, vidéos retenues seulement avec un texte publié, articles réservés aux abonnés exclus, citations non retouchées, natures de source `réseau social` et `entretien` ; envoyée sur la VM|`docs/hermes/consigne_positions_hebdo.md`|
|28/11/2026|VM d'Hermès à court de mémoire (tâches Ruffin et Tondelier interrompues) : Firefox fermé, flux pqv repris ; relances du 21/11 de Ruffin et Tondelier retirées, remplacées par la veille du 28/11|—|
|28/11/2026|**Compléments du 21/11 (Le Pen, Zemmour) vérifiés et saisis** : toutes les citations retenues retrouvées mot pour mot ; 19 positions ajoutées (Le Pen 6, Zemmour 13), 4 « à confirmer » levés (page officielle des retraites du RN), san1 écartée ; 963 positions ; note n°10 et analyse comparative n°10|`outils/positions_lepen.py`, `outils/positions_zemmour.py`, `docs/enseignements/2026-11-28_recensement_10.md`|
|28/11/2026|**Complément d'Attal (21/11), veille du 23/11 et relevés du 28/11 d'Arthaud, Asselineau, Dupont-Aignan et Philippot vérifiés et saisis** : 32 citations nouvelles sur 34 retrouvées mot pour mot (2 du Monde, réservé aux abonnés) ; 25 positions ajoutées, 3 valeurs corrigées (Dupont-Aignan eco9, ecl9, edu4), 2 « à confirmer » levés (Attal), 5 écartées ; paire Dupont-Aignan om4/om5 déclarée au validateur (à valider) ; 988 positions ; note n°11 et analyse comparative n°11|`outils/positions_*.py`, `outils/valider.py`, `docs/enseignements/2026-11-28_recensement_11.md`|
|28/11/2026|**Relevés du 28/11 de Riner et de Ruffin vérifiés et saisis** : 7 positions ajoutées (Riner 2, Ruffin 5), 3 écartées ; articles de France 24 vérifiés par lecteur web (téléchargement refusé), Libération inaccessible ; 995 positions ; note n°12 et analyse comparative n°12|`outils/positions_riner.py`, `outils/positions_ruffin.py`, `docs/enseignements/2026-11-28_recensement_12.md`|
|28/11/2026|**Relevés du 28/11 de Tondelier et de Roussel vérifiés et saisis** : 23 positions ajoutées (Tondelier 16, Roussel 7), Tondelier om6 corrigée, ins15/ins16 écartées ; 1 018 positions ; note n°13 et analyse comparative n°13|`outils/positions_tondelier.py`, `outils/positions_roussel.py`, `docs/enseignements/2026-11-28_recensement_13.md`|
|28/11/2026|**Relevés du 28/11 de Retailleau et de Lisnard vérifiés et saisis** : 30 positions ajoutées (Retailleau 18, Lisnard 12), 4 valeurs corrigées, 7 écartées ; 4 paires intermédiaires déclarées dans `PAIRES_EXAMINEES` ; 1 048 positions ; note n°14 et analyse comparative n°14|`outils/positions_retailleau.py`, `outils/positions_lisnard.py`, `outils/valider.py`, `docs/enseignements/2026-11-28_recensement_14.md`|
|28/11/2026|**Candidatures : Ruffin retiré, Villepin ajouté** (demande de l'éditeur). Nouveau statut « retire » (champ `retrait` : date, motif, sources) : la fiche et les 61 positions de Ruffin restent consultables sous « Candidatures retirées » (liste des candidats), avec un bandeau sur sa fiche ; elles sont exclues du classement (`score.js`), du décompte d'accueil, du contrôle de couverture (`valider.py`) et des positions envoyées à Hermès. Dominique de Villepin (La France humaniste, candidature du 20/11/2026) : fiche, portrait Commons (CC BY-SA 3.0), couleur proposée à valider ; positions à relever. Listes d'Hermès : ruffin remplacé par villepin dans `candidats_hebdo.txt`|`outils/candidats.py`, `outils/portraits.py`, `assets/js/app.js`, `assets/js/score.js`, `outils/valider.py`, `outils/hermes_envoi.py`, `docs/hermes/candidats_hebdo.txt`, `docs/hermes/consigne_positions_hebdo.md`|
|29/11/2026|**Premier relevé de Villepin vérifié et saisi** (programme « Réussir à nouveau », 258 propositions, 20/11/2026) : 60 citations retrouvées mot pour mot ; 57 positions saisies (13 « à confirmer »), eco14 et ins4 corrigées, trav1, retr7 et soli6 écartées ; paire retr1/retr2 (troisième option : aucun âge légal) déclarée dans `PAIRES_EXAMINEES` ; couleur #3f6e9e validée par l'éditeur ; consigne d'Hermès mise à jour ; 1 105 positions ; note n°15 et analyse comparative n°15|`outils/positions_villepin.py`, `outils/valider.py`, `outils/candidats.py`, `docs/hermes/consigne_positions_hebdo.md`, `docs/enseignements/2026-11-29_recensement_15.md`|
|29/11/2026|Analyse comparative du 13/11 renommée `2026-11-13_analyse_comparative_1.md` (numérotée comme la note n°1, à la demande de l'éditeur) ; liens mis à jour|`docs/enseignements/README.md`, `docs/enseignements/2026-11-13_recensement_1.md`|
|14/12/2026|**Veilles des 05/12 et 12/12 en partie perdues : cause trouvée et corrigée.** 11 tâches sur 20 refusées par z.ai (HTTP 429, tranche de 5 h épuisée). Deux défauts dans les scripts de la VM : `glm_quota.py` confondait la tranche de 5 h avec la nouvelle limite **hebdomadaire** (deux `TOKENS_LIMIT`, unit 3 et unit 6) et la file lançait donc les tâches à l'aveugle ; `glm_file.py` retirait aussitôt la reprise créée après un 429 (liste des tâches lue avant la recréation). Corrigé : limites distinguées (`tokens_5h`, `tokens_semaine`), attente jusqu'à la remise à zéro après un 429, plafond hebdomadaire de 95 %, coûts mesurés en unités hebdomadaires écartés, liste relue après une reprise ; sauvegardes `*.bak-20261214`. 9 rapports rapatriés (05/12 : 6, 12/12 : 3), à vérifier ; 12 reprises orphelines en pause dans Hermès|`~/.hermes/scripts/glm_quota.py`, `~/.hermes/scripts/glm_file.py` (VM)|
|14/12/2026|**Candidatures : Marine Tondelier retirée** (demande de l'éditeur). Accord de coalition des Écologistes avec La France insoumise (annoncé le 30/11/2026, approuvé le 13/12/2026 par 67 % des adhérents) : retrait au profit de Jean-Luc Mélenchon. Statut « retire », date du 13/12/2026, sources LCP et franceinfo ; fiche et positions consultables sous « Candidatures retirées », hors classement. Retirée de la veille d'Hermès (`candidats_hebdo.txt`, consigne) ; son rapport du 05/12 ne sera pas saisi ; 16 candidats en lice, 17 fiches|`outils/candidats.py`, `docs/hermes/candidats_hebdo.txt`, `docs/hermes/consigne_positions_hebdo.md`, `data/donnees.json`|
|15/12/2026|**Veilles des 05/12 et 12/12 vérifiées et saisies** (18 rapports, dont 9 reprises après correction de la file GLM) : 110 citations vérifiées mot pour mot par script (pages et PDF) ; 92 positions ajoutées (53 « à confirmer »), 4 valeurs corrigées (Dupont-Aignan om2, Le Pen om4/om5/om6), 9 « à confirmer » levés ; retrait d'imm7 (Philippe) refusé, citation toujours en ligne ; 4 paires déclarées dans `PAIRES_EXAMINEES` ; test Glucksmann adapté à R6 (presse admise si « à confirmer ») ; plafond de lancement de la file GLM abaissé à 85 % ; 1 197 positions ; note n°16 et analyse comparative n°16|`outils/positions_*.py`, `outils/valider.py`, `tests/test_outils.py`, `docs/enseignements/2026-12-15_recensement_16.md`|
|15/12/2026|Arbitrages de la note n°16 rendus : Dupont-Aignan eco1 maintenue à −1 « à confirmer » et om2 −1 validée ; les 4 paires déclarées (Le Pen ecl5/ecl6 et om4/om5, Attal retr1/retr2, Mélenchon eu8/eu9) validées ; position datée de sa source (règle ajoutée à R6) ; Mélenchon cult1 = 1 et Riner eco9 = 0,5 validées. Tous les arbitrages de la note n°16 sont rendus|`docs/enseignements/2026-12-15_recensement_16.md`, `docs/regles_saisie_positions.md`|
|24/12/2026|**Élection avancée d'une semaine : premier tour le 11/04/2027, second tour le 25/04/2027** (annonce de l'Élysée du 23/12/2026, [LCP](https://lcp.fr/actualites/presidentielle-2027-les-dates-de-l-election-avancees-aux-11-et-25-avril-annonce-l-elysee), [Service-Public](https://www.service-public.gouv.fr/particuliers/actualites/A15577) ; décret de convocation à paraître avant le 31/01/2027). Dates corrigées dans l'application, les packs (test et démo), les outils et les documents ; échéancier : dernier pack avant le premier tour le 09/04 (P13 supprimé), second tour le 12/04, pack final le 26/04 ; jalon du 15/03 maintenu ; campagne de promotion avancée d'autant|`index.html`, `assets/js/`, `data/`, `outils/assembler.py`, `outils/demo.py`, `outils/paquet.py`, `docs/`|
|24/12/2026|Test hors ligne corrigé : il ignorait le statut « retire » (2 contrôles en échec depuis le retrait de Ruffin, alors que l'application était juste) ; 2 contrôles ajoutés sur les candidatures retirées|`tests/hors_ligne.mjs`|
|24/12/2026|**Relevés du 19/12 d'Arthaud, d'Asselineau et de Dupont-Aignan vérifiés et saisis** : aucune position ajoutée ; Dupont-Aignan soli4 retirée (page Santé réécrite le 18/12), san1/san3 actualisées, san2 écartée (à arbitrer) ; citation d'Arthaud log3 corrigée ; 1 196 positions ; note n°17 et analyse comparative n°17|`outils/positions_dupont_aignan.py`, `outils/positions_arthaud.py`, `docs/enseignements/2026-12-24_recensement_17.md`|
|24/12/2026|**File GLM débloquée** : tâche Philippot tuée par manque de mémoire à 15 h 38, restée « en cours » pour la file (état « unknown » d'Hermès). `glm_file.py` traite désormais cet état comme terminé quand il a une date de fin ; sauvegarde `glm_file.py.bak-20261224` ; tâche recréée et relancée|`~/.hermes/scripts/glm_file.py` (VM)|
|25/12/2026|Arbitrage de la note n°17 rendu : Dupont-Aignan san2 reste vide (la source ne vise ni les zones bien dotées ni une contrainte) ; aucune position modifiée|`docs/enseignements/2026-12-24_recensement_17.md`, `outils/positions_dupont_aignan.py`|
|25/12/2026|**Six derniers relevés du 19/12 vérifiés et saisis** (Philippot, Riner, Villepin, Roussel, Retailleau, Lisnard) : 29 positions ajoutées, 3 valeurs corrigées (Lisnard eu6, Roussel eco13, Villepin eco11), 3 adresses de Roussel remplacées ; 1 225 positions ; note n°18 et analyse comparative n°18 ; mesures sec4/sec5 et san7/san8 signalées comme dépassées par l'actualité|`outils/positions_*.py`, `outils/valider.py`, `docs/enseignements/2026-12-25_recensement_18.md`|
|25/12/2026|**Mesure san10 ajoutée au catalogue** à la demande de l'éditeur (« 100 % Sécu », mutuelles intégrées dans la Sécurité sociale) : absente jusque-là, les plus proches étant san4 et san9 ; 173 mesures. Cinq positions saisies d'après les sources déjà connues : Mélenchon 1, Roussel et Tondelier 0,5, Villepin et Lisnard −1 (« à confirmer ») ; 1 230 positions. À relire : l'intitulé est très proche de celui du programme de Mélenchon ; pas de contrepoint|`outils/catalogue.py`, `outils/positions_*.py`|
|25/12/2026|**san10 reformulée de façon neutre et contrepoint san11 ajouté** (« Conserver le partage des remboursements entre la Sécurité sociale et les complémentaires santé »), validés par l'éditeur ; 174 mesures. san11 : Mélenchon, Roussel et Lisnard −1, Tondelier et Villepin 0,5 ; 1 235 positions. Paires à valider : Tondelier 0,5/0,5, Lisnard −1/−1. Nombre de mesures mis à jour dans la consigne d'Hermès|`outils/catalogue.py`, `outils/valider.py`, `docs/hermes/consigne_positions_hebdo.md`|
|25/12/2026|**Mesures san7/san8 et sec4/sec5 reformulées**, les deux lois étant promulguées : loi n° 2026-794 du 18 août 2026 (aide à mourir, JO du 19/08) et loi n° 2026-1237 du 23 décembre 2026 (présomption d'usage légal des armes, JO du 24/12). Les paires opposent désormais « maintenir » et « abroger ». Références lues dans des sources juridiques et de presse, Légifrance refusant nos téléchargements (403). Positions relues : Zemmour san7/san8 et Retailleau san8 ajoutées ; Le Pen san7, Philippot san8, Villepin san8 et Roussel sec5 retirées (rien de concluant sur l'abrogation) ; citation de Dupont-Aignan remplacée ; 6 positions passées « à confirmer ». 174 mesures, 1 234 positions|`outils/catalogue.py`, `outils/positions_*.py`|
|—|**Prochaine étape : lot 7** — arbitrages des notes n°10, n°11, n°14, n°15 (§4) et n°18 (§3) ; veille du 26/12 ; tests utilisateur du pack de test. Premier pack réel le 15/01/2027.||

\---

## 6\. Points de vigilance

* **Neutralité** : aucune mesure ne doit être formulée à l'avantage d'un candidat. En cas de doute, faire relire par une seconde personne.
* **Signalements d'erreur** (F40) : les traiter avant le pack suivant et les noter dans le journal.
* **Dates clés** : liste officielle des candidats (mars), premier tour le 11/04/2027, second tour le 25/04/2027.
* **Ne jamais** intégrer de réponses d'utilisateurs aux packs ou aux sources.

\---

## 7\. Décisions reportées et points à vérifier

|Sujet|État|À faire avant de lancer|Référence|
|-|-|-|-|
|**Dons**|Reporté (décision du 12/11/2026)|☐ Vérifier les frais réels de chaque plateforme retenue<br>☐ Vérifier le régime fiscal des dons reçus par un particulier (impots.gouv.fr)<br>☐ Vérifier l'absence de risque au regard du droit électoral ; en cas de doute, demander un avis à la CNCCFP<br>☐ Choisir les plateformes, créer les comptes, transmettre les liens|[DONS.md](DONS.md)|
|**Dépôt public, licence et responsabilité**|Licences choisies le 12/11/2026 ; passage en public vers le 08/01/2027|☑ Licences : EUPL 1.2 (code), CC BY-SA 4.0 (données)<br>☑ Mentions légales, limitation de responsabilité, politique de confidentialité<br>☐ Mentions légales : compléter l'éditeur (nom ou anonymat déclaré à l'hébergeur) et vérifier l'adresse de l'hébergeur<br>☐ Vérifier qu'aucun fichier personnel n'est présent<br>☐ **Nettoyer l'historique Git avant le passage en public** (tout l'historique devient visible) : retirer la note de travail supprimée sur la source d'inspiration et neutraliser les messages de commit qui la citent (réécriture + envoi forcé) — option recommandée parmi : ne rien changer / nettoyer / repartir d'un historique neuf<br>☐ Décider du nom affiché : « Patrick Darbeau » ou pseudonyme GitHub, dans les commits, les licences et les mentions légales|[LICENCES.md](LICENCES.md), [MENTIONS-LEGALES.md](../MENTIONS-LEGALES.md)|
|**Catalogue : équilibre des thèmes**|Reporté (décision du 12/11/2026)|☐ Ajouter des contrepoints aux thèmes déséquilibrés : Travail et emploi, Solidarités et pouvoir d'achat, Éducation et jeunesse, Numérique et libertés (5 mesures sans contrepoint chacun), puis Retraites et Institutions (4)<br>☐ Relancer `python outils/catalogue.py` et vérifier le bilan|[bilan_catalogue.md](bilan_catalogue.md), [methode_choix_mesures.md](methode_choix_mesures.md) (A5)|
|**Dates légales de la campagne**|À vérifier|☐ Date limite d'inscription sur les listes électorales 2027<br>☐ Début exact de la réserve électorale|[CAMPAGNE.md](promotion/CAMPAGNE.md)|



