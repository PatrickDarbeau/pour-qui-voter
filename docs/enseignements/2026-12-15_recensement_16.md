# Note d'enseignements n°16 — veilles des 05/12 et 12/12 vérifiées et saisies

**Date** : 15/12/2026 · **Lot** : 7 (étape 5, suite) · **Périmètre** : 18 rapports d'Hermès, dont 9 livrés en reprise les 14 et 15/12, après la correction de la file GLM.
- **05/12** : relevés d'Arthaud, Asselineau, Dupont-Aignan, Philippot et Riner ; compléments de Philippe, Glucksmann et Mélenchon.
- **12/12** : relevés d'Arthaud, Asselineau, Dupont-Aignan, Philippot, Riner et Villepin ; compléments de Le Pen, Zemmour et Attal.

Le relevé de Tondelier du 05/12 n'est pas saisi : sa candidature est retirée depuis le 13/12. Total : **1 197 positions** (+92), pack de test installé (non publié).
**Analyse chiffrée** : [2026-12-15_analyse_comparative_16.md](2026-12-15_analyse_comparative_16.md) (`python outils/comparer.py 16`). Note précédente : [n°15](2026-11-29_recensement_15.md).

---

## 1. Ce qui a changé dans le fonctionnement

- **Onze tâches perdues, puis reprises.** Les 05/12 et 12/12, z.ai a refusé 11 tâches sur 20 (erreur 429, tranche de 5 h épuisée). Il y avait deux défauts dans les scripts de la VM :
  - la limite hebdomadaire, apparue en décembre, était lue à la place de celle de 5 h ;
  - la reprise créée après un refus était aussitôt retirée de la file.

  Les deux défauts sont corrigés le 14/12 (NOTICE §5). Le plafond de lancement est abaissé à 85 % le 15/12. Les reprises se sont déroulées comme prévu : la seule tâche refusée, Philippe, a attendu la remise à zéro de la tranche puis a abouti.
- **Les dates des relevés en retard.** Hermès a gardé la date du relevé (05/12) mais consulté les sources le 14 ou le 15/12. Il a donc rapporté des sources postérieures, en particulier l'entretien d'Édouard Philippe au *Grand Continent* du 11/12. Ces sources sont retenues : une position est ce que dit le candidat au moment de la saisie. Elles sont de type `interview` et donc « à confirmer » (R5).
- **Vérification outillée.** Un script compare chaque rapport aux positions saisies, isole ce qui est nouveau, puis cherche chaque citation mot pour mot dans la page ou le PDF source :
  - au premier passage : 107 fragments sur 110 retrouvés ;
  - les 3 autres ne diffèrent que d'une espace avant une virgule dans le code HTML ; ils ont été lus dans leur contexte.

  France 24 et Ouest-France refusent le téléchargement. Les positions concernées sont soit déjà saisies (Riner eu8/eu9), soit sourcées ailleurs (Zemmour cult2/cult3, par 20 Minutes).

## 2. Bilan

| Candidat | Rapport | Ajoutées | Dont « à confirmer » | Autres changements |
|---|---|---:|---:|---|
| Riner | relevés 05/12 et 12/12 | 5 | 5 | eco5 écartée |
| Asselineau | relevés 05/12 et 12/12 | 4 | 4 | citation d'eu11 corrigée (« UE » au lieu de « EU ») |
| Dupont-Aignan | relevés 05/12 et 12/12 | 2 | 0 | om2 0,5 → −1 ; cult9, log3 écartées |
| Villepin | relevé 12/12 | 5 | 2 | ecl11, ecl12 écartées ; décisions de la note n°15 maintenues |
| Le Pen | complément 12/12 | 19 | 12 | om4 1 → 0,5, om5 −1 → 0,5, om6 0,5 → 1 ; eu9 écartée |
| Zemmour | complément 12/12 | 12 | 12 | san1 de nouveau écartée |
| Attal | complément 12/12 | 12 | 4 | — |
| Glucksmann | complément 05/12 | 4 | 4 | eco13 : « à confirmer » levé |
| Philippe | complément 05/12 | 18 | 7 | jus7 : « à confirmer » levé ; 6 propositions écartées ; retrait d'imm7 refusé |
| Mélenchon | complément 05/12 | 11 | 3 | 7 « à confirmer » levés, citation d'eu7 remplacée ; imm9 écartée |
| Arthaud, Philippot | relevés 05/12 et 12/12 | 0 | — | Arthaud eco11 écartée ; Philippot : rien de nouveau |
| **Total** | | **92** | **53** | 4 valeurs corrigées, 9 « à confirmer » levés |

Le nombre de positions « à confirmer » passe de 323 à 365, soit 30 % du total. Zemmour et Riner restent presque entièrement sourcés par la presse.

### Écartées (déduction trop lointaine ou objet différent)

- **Riner eco5** : la citation porte sur les normes et les « difficultés administratives », pas sur les impôts de production.
- **Arthaud eco11** : « faire appel aux pyromanes pour éteindre l'incendie » rejette l'appel à l'État en général. Ce n'est pas une position sur la taxe Zucman, même logique que R3.
- **Dupont-Aignan** :
  - **cult9** : le régime des intermittents n'est pas celui des artistes-auteurs ;
  - **log3** : 400 000 logements par an, sans part de logements sociaux.
- **Villepin ecl11/ecl12** : les « objectifs pour 2035 » du manifeste de mars 2026 ne visent pas nommément les voitures neuves. Hermès en doutait lui-même.
- **Le Pen eu9** : elle cesserait l'aide financière mais continuerait d'« apporter du matériel ». Ce n'est pas un arrêt des livraisons.
- **Zemmour san1** : des postes de soignants « sanctuarisés » ne s'opposent pas à un recrutement. C'est la même décision qu'à la note n°10.
- **Philippe** :
  - **san1** : les recrutements portent sur des assistants médicaux et des infirmiers en pratique avancée, pas sur les soignants hospitaliers ;
  - **edu4** : la sélection par chaque université ne dit rien de Parcoursup ;
  - **ecl11/ecl12** : la source est une vidéo sans texte publié ;
  - **eu1/eu2** : « soit on se rétracte, soit on va plus loin » pose une alternative sans trancher.
- **Mélenchon imm9** : la citation porte sur les personnes renvoyées par le Royaume-Uni, pas sur les OQTF.

### Propositions d'Hermès corrigées

- **Philippe imm7** : Hermès proposait le retrait, au motif que la citation avait disparu. Elle figure toujours sur la page Immigration (vérifié le 15/12), donc la position est conservée. Une recherche de citation peut échouer à cause du rendu de la page : un retrait se vérifie comme un ajout.
- **Villepin ecl10** : la citation d'Hermès fusionnait le titre de la proposition 16 et son texte. C'est le texte exact qui est saisi.
- **Le Pen eco9** : « équilibre primaire » puis « excédent primaire » ne disent pas « déficit sous 3 % ». Hermès proposait 1 ; la valeur est ramenée à 0,5 et « à confirmer » (R2, conversion sans source).
- **Glucksmann trav1** : Hermès proposait 1, la valeur reste à 0,5. Le simulateur de campagne atteint +10 % net en ajoutant une baisse de CSG ; la hausse du SMIC n'est que de +4,6 % brut. C'est la même lecture que pour Villepin (note n°15).

### Positions et décisions déjà prises reproposées par Hermès

Pour Villepin, Hermès repropose trav1, retr7 et soli6, ainsi que les anciennes valeurs d'eco14 et d'ins4. Il ne lit que `positions_actuelles.md` : il ignore les motifs des décisions. **Piste** : joindre à `positions_actuelles.md` la liste des positions écartées, avec leur motif, pour éviter ces reprises.

## 3. Arbitrages demandés à l'éditeur

1. **Dupont-Aignan eco1** (saisie : −1, déduite de l'exclusion de la résidence principale de l'IFI) : la page « Sciences, souveraineté industrielle » permet de « déduire 100 % de l'impôt sur les très grandes fortunes pour des investissements dans des PME innovantes ».
   - C'est la structure même de la mesure eco1.
   - Mais la page n'a pas été modifiée depuis 2024 (R6).
   - Faut-il passer eco1 à 0,5 ou à 1, ou la laisser vide ?
   - **Arbitré le 15/12/2026 : eco1 maintenue à −1 « à confirmer »**. Le document officiel le plus récent (brochure Logement de septembre 2026) parle de l'IFI, qu'il réforme sans rétablir d'impôt sur la fortune ; la page de 2024 est antérieure à la campagne (R6). Une source de campagne explicite (2027) pourra trancher plus tard.
2. **Dupont-Aignan om2 0,5 → −1** (appliqué) : « les statuts d'autonomie à la noix […] ça doit cesser ». L'ancienne valeur reposait sur l'ouverture à un référendum d'indépendance, qui est un autre objet. **Arbitré le 15/12/2026 : −1 validé.**
3. **Paires déclarées dans `PAIRES_EXAMINEES`** :
   - Le Pen ecl5/ecl6 (0,5/0,5 : prix de l'électricité fixé en France mais renégocié avec les partenaires) ;
   - Le Pen om4/om5 (0,5/0,5 : octroi de mer recentré, ni supprimé ni maintenu) ;
   - Attal retr1/retr2 (−1/−1 : troisième option, durée de cotisation seule) ;
   - Mélenchon eu8/eu9 (0,5/0,5 : soutien hors missiles longue portée, priorité à la diplomatie).
   - **Arbitré le 15/12/2026 : les quatre paires sont validées.**
4. **Sources postérieures à la date du relevé** (Philippe, *Grand Continent* du 11/12 : 9 positions « à confirmer ») : la règle retenue ici est de dater la position de sa source, pas du relevé. Est-ce validé ? **Arbitré le 15/12/2026 : validé** ; la règle est ajoutée à R6.
5. **Mélenchon cult1 = 1** : 1 % du PIB de dépense publique culturelle est plus ambitieux que 1 % du budget de l'État (R2). **Arbitré le 15/12/2026 : 1 validé.**
6. **Riner eco9 = 0,5** (déduite) : la citation porte sur la dette, pas sur le déficit. C'est la même lecture que pour Lisnard (« réduction des déficits », sans chiffre). **Arbitré le 15/12/2026 : 0,5 validé.**

Tous les arbitrages de la note n°16 sont rendus.

Les arbitrages des notes n°10, n°11, n°14 et n°15 restent ouverts.

## 4. Lecture comparative (neutre)

La couverture moyenne progresse, et surtout chez les candidats qui ont publié un programme écrit cet automne :
- Le Pen : 26 % → 37 % (programme Outre-mer, plan budgétaire) ;
- Philippe : 31 % → 41 % (pages réécrites le 18/11) ;
- Attal : 34 % → 41 % (programme PDF du 02/12).

Mélenchon atteint 85 % des mesures, comme Tondelier avant son retrait.

À l'inverse, Riner (6 %) et Zemmour (26 %) n'ont toujours pas de programme complet : Riner annonce le sien pour fin janvier, et Zemmour renvoie à `/priorites`. Leurs positions reposent sur la presse, presque toutes « à confirmer ». Leur écart avec les autres candidats tient à cette absence, pas à la collecte. À présenter comme tel dans l'application.

Les mesures d'outre-mer et d'institutions, peu couvertes jusqu'ici, gagnent des positions (Le Pen, Mélenchon, Philippe). Le catalogue reste déséquilibré sur la culture et les solidarités (voir NOTICE §7).

## 5. Pistes

- Joindre les positions écartées et leurs motifs à la consigne d'Hermès (§2).
- Demander à Hermès de recopier les citations depuis le texte de la page, sans les reformuler à partir du titre (cas Villepin ecl10).
- Conserver l'outil de vérification des citations dans `outils/` : il a vérifié 110 citations en quelques minutes, PDF compris.
