# Note d'enseignements n°8 — actualisation du 15/11 vérifiée et saisie

**Date** : 26/11/2026 · **Lot** : 7 (étape 5, suite) · **Périmètre** : les neuf livrables de l'actualisation d'Hermès du 15/11/2026 (Attal, Glucksmann, Le Pen, Lisnard, Mélenchon, Philippe, Retailleau, Roussel, Zemmour), en mode « complément » : 14 nouvelles mesures du catalogue, autres mesures non couvertes, contrôle des positions existantes au regard des règles R1 à R6. Total : **909 positions** (+134), pack `2026.11.26-test` installé (non publié).
**Analyse chiffrée** : [2026-11-26_analyse_comparative_8.md](2026-11-26_analyse_comparative_8.md) (`python outils/comparer.py 8`). Note précédente : [n°7](2026-11-14_recensement_7.md).

---

## 1. Méthode de vérification

- **Extraction** : les tableaux des neuf livrables ont été lus par un script (172 positions proposées, plus 212 lignes de contrôle des positions existantes). Les abréviations de sources (« PLAN », « MOB », « FIG »…) ont été rapportées à leur adresse.
- **Vérification mot pour mot** : chaque source a été téléchargée (pages et PDF), chaque citation cherchée après normalisation (casse, apostrophes, espaces, césures de PDF). **145 citations sur 172 retrouvées d'emblée**, les 27 autres examinées une à une.
- **Décision** : une position n'est saisie que si sa citation est retrouvée dans la source (R6). « À confirmer » n'est levé que si une **citation nouvelle**, tirée d'une source officielle, est retrouvée, et que la position n'est ni déduite ni le miroir d'une mesure voisine (R5).
- **Date par position** : `outils/positions.py` accepte désormais une date de source propre à chaque position (sixième élément du tuple). Les ajouts portent la date du 15/11/2026, les citations reprises sur le site refondu d'Édouard Philippe celle du 26/11/2026.

## 2. Bilan

| Candidat | Ajouts | Corrections de valeur | « À confirmer » levés | Écartées |
|---|---:|---:|---:|---:|
| Gabriel Attal | 23 | 1 | 3 | 2 |
| Raphaël Glucksmann | 11 | 1 retrait | 11 | 3 |
| Marine Le Pen | 21 | — | 4 | 2 |
| David Lisnard | 10 | — | 9 | — |
| Jean-Luc Mélenchon | 24 | 2 | — | 1 |
| Édouard Philippe | 7 | 3 | 7 | 4 |
| Bruno Retailleau | 12 | — | 9 | 1 |
| Fabien Roussel | 23 | 2 | 9 | 1 |
| Éric Zemmour | 4 | — | — | 2 |
| **Total** | **135** | **8 + 1 retrait** | **52** | **16** |

« À confirmer » : 211 → 232 positions. La hausse vient des ajouts, nombreux à être tirés de la presse ou déduits (R5). En proportion, la part baisse : 27 % → 26 %.

### Corrections de valeur

| Candidat | Mesure | Avant → après | Motif |
|---|---|---|---|
| Attal | agri3 prix planchers | 1 → 0,5 | limités au lait, à la viande et aux céréales (R1) |
| Glucksmann | sec8 légalisation du cannabis | 0,5 → *retirée* | une convention citoyenne est un processus, pas une position (R1) |
| Mélenchon | san2 réguler l'installation des médecins | 0,5 → 1 | la mesure figure mot pour mot dans le programme |
| Mélenchon | edu6 SNU obligatoire | −1 → 0,5 | le SNU est rejeté, mais remplacé par un « service citoyen obligatoire » |
| Philippe | jus7 justice des mineurs | −1 → 0,5 | excuse de minorité levée pour le seul narcotrafic : position intermédiaire (R4) |
| Philippe | eu7 service militaire obligatoire | −1 → 0,5 | site refondu : « service national obligatoire et universel », civil ou militaire |
| Philippe | jus5 20 000 places de prison | 0,5 → 1 | site refondu : « 30 000 places de prison » (R2) |
| Roussel | eu4 commandement intégré de l'OTAN | 0,5 → 1 | « la sortie du commandement intégré de l'OTAN » |
| Roussel | san4 dentaire et optique | 0,5 → 1 | « prise en charge à 100 % des dépenses de santé » (R2) |

### Corrections proposées par Hermès et non retenues

- **Roussel edu1** (1 → 0,5) : la citation déjà saisie chiffre l'objectif (« 18 à 19 élèves au primaire »), sous le seuil de 24 : 1 maintenu.
- **Mélenchon eco3** (1 → 0,5) : l'« impôt universel » du programme est précisément l'imposition liée à la nationalité : 1 maintenu.
- **Glucksmann eco7** (retrait) : la citation saisie (« l'absence de conditionnement des aides publiques aux entreprises », présentée comme une cause de la désindustrialisation) est bien dans le texte : 1 maintenu, « à confirmer ».
- **Glucksmann edu4 et trav1** (0,5 → 1) : ces corrections reposent sur un tract qui n'est pas publié en ligne et que seule la presse cite. Elles contredisent le projet « Acte I ». Valeurs inchangées jusqu'à la parution du tract.
- **Attal trav1** (−1 → 0,5) : citation introuvable sur la page indiquée : inchangé.
- **Retailleau agri8/agri9, Glucksmann ecl1** (changement de source) : les citations saisies sont bien dans la source d'origine : inchangé.

### Positions écartées (16)

- **Citation invérifiable** (R6) : vidéos YouTube (Philippe edu5, ecl11, ecl12 ; Zemmour san1), articles payants ou inaccessibles (Le Monde : Le Pen eco9, Philippe edu4 ; Les Échos : Retailleau eco12 ; TV5Monde : Zemmour imm1).
- **Citation introuvable** dans la source indiquée : Attal ecl11 (article sur les législatives 2024), Roussel eu10.
- **Déduction non fondée** (R1, « ne jamais deviner ») : Attal ecl12 (part des énergies fossiles, sans rapport avec la vente des voitures thermiques), Glucksmann eco14 (la citation va dans le sens inverse), Glucksmann ins14 (la procédure de révision n'est pas une position sur le Sénat), Mélenchon eu8 (les « guerres illégales » ne visent pas l'aide à l'Ukraine), Glucksmann eu9 (miroir d'une citation sans rapport direct).
- **Règle R4 à arbitrer** : Le Pen eco12 (voir § 4).

### Citations rectifiées

Hermès avait légèrement modifié certaines citations (« quasi-totalité » pour « quasi-intégralité » chez Mélenchon, orthographe de « centimillionaires », guillemets internes). Elles ont été rétablies **telles qu'elles figurent dans la source**.

## 3. Ce que montre cette actualisation

- **Les sources bougent** : le site d'Édouard Philippe a été refondu le 18/11, trois jours après le relevé d'Hermès. 8 des 46 citations déjà saisies n'y figuraient plus sous la même forme : 6 ont été reprises à valeur égale, 2 ont changé de valeur (eu7, jus5). Une citation vérifiée un jour peut disparaître la semaine suivante : il faut revérifier les sources au moment de publier un pack, pas seulement au moment de saisir.
- **Le relevé d'Hermès est utile mais demande un contrôle serré** : 84 % des citations sont retrouvées d'emblée. Les erreurs restantes ne sont pas des inventions pures. Ce sont des sources payantes ou vidéo, des citations retouchées et surtout des **déductions trop larges**, présentées comme « non déduites ».
- **Les 14 nouvelles mesures départagent** : la taxe Zucman (eco11), l'euro (eu10/eu11), la VIe République (ins15/ins16) et les voitures thermiques (ecl11/ecl12) sont désormais couvertes pour la plupart des neuf candidats. Restent peu couvertes : le Sénat (ins13/ins14) et la dépénalisation des drogues (sec10/sec11).
- **Équité de traitement** : les mêmes règles ont conduit à des décisions symétriques. Lisnard ins1 a été ramenée à 0,5 comme Retailleau ins1 (référendum d'initiative populaire allégé, pas un RIC). Mélenchon edu6 et Philippe eu7 sont passées à 0,5 pour la même raison (service obligatoire de forme différente).
- **Couverture** : Mélenchon (78 %) et Tondelier (76 %) restent loin devant ; Zemmour (11 %), Asselineau (13 %) et Arthaud (17 %) restent faibles faute de programme publié. Trois mesures orphelines seulement (numérique : vérification d'identité et anonymat en ligne ; rémunérations des hauts fonctionnaires).

## 4. Points à arbitrer par l'éditeur

1. **Le Pen eco11/eco12** : son « impôt sur la fortune financière » remplaçant l'IFI justifie-t-il −1 sur les deux mesures (R4, troisième option) ? Seule eco11 (−1, taxe Zucman) est saisie. **Arbitré le 27/11/2026 : −1 sur les deux.** eco12 saisie à −1 sur le plan de redressement publié sur marinelepen.com (« remplacement de l'impôt sur la fortune immobilière par un impôt sur la fortune financière », citation déjà vérifiée pour eco1/eco2), paire déclarée dans `PAIRES_EXAMINEES` : 910 positions.
2. **Glucksmann, tract « dix propositions »** : faut-il retenir la presse (SMIC à 1 700 € net, abrogation de Parcoursup) contre le projet officiel « Acte I » ? En attendant, les valeurs de l'Acte I sont conservées. **Arbitré le 27/11/2026 : l'Acte I est conservé** (edu4, trav1 inchangées). Le tract ne sera reconsidéré que s'il est publié par le candidat ou son mouvement.
3. **Zemmour, compte X officiel** (ecl11/ecl12) : saisi comme source officielle (`site_officiel`) ; faut-il un type de source à part pour les réseaux sociaux du candidat ? **Arbitré le 27/11/2026 : oui**, type `reseau_social` créé (R6) ; les deux positions sont reclassées.
4. **Catalogue, ecl11/ecl12** : la Commission européenne a assoupli l'échéance de 2035 le 16/12/2025 (part limitée de voitures thermiques maintenue). L'intitulé des deux mesures reste-t-il juste ? **Arbitré le 27/11/2026 : reformulées** — ecl11 « Autoriser la vente de voitures thermiques neuves après 2035 », ecl12 « Maintenir l'objectif de voitures neuves à zéro émission en 2035 », descriptions mentionnant la proposition d'assouplissement de décembre 2025. Les 7 positions saisies (Le Pen, Mélenchon, Roussel, Zemmour) restent cohérentes avec les nouveaux intitulés : valeurs inchangées.
5. **Paires conservées** (déclarées dans `PAIRES_EXAMINEES`) : Lisnard eco7/eco8 (−1/−1, cesser de subventionner les entreprises), Philippe jus6/jus7 et Mélenchon eu1/eu2 (0,5/0,5, positions intermédiaires explicites). **Validées par l'éditeur le 27/11/2026.**

## 5. Pistes

1. **Verser le contrôle mot pour mot dans les outils du dépôt** (déjà demandé par la note n°7) : le script utilisé ici (extraction des livrables, téléchargement, recherche normalisée) a fait ses preuves et pourrait devenir `outils/verifier_citations.py`.
2. **Revérifier toutes les citations avant chaque pack publié**, pour détecter les sites modifiés comme celui de Philippe.
3. **Demander à Hermès de distinguer plus nettement les positions déduites** : une position tirée d'un principe général doit porter « déduite : oui ».
4. **Sources vidéo** : relever l'horodatage et la transcription officielle quand elle existe ; sinon, ne pas proposer la position.
