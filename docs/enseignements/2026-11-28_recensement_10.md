# Note d'enseignements n°10 — compléments du 21/11 (Le Pen, Zemmour) vérifiés et saisis

**Date** : 28/11/2026 · **Lot** : 7 (étape 5, suite) · **Périmètre** : les relevés « complément » d'Hermès datés du 21/11/2026 pour Marine Le Pen et Éric Zemmour, exécutés le 28/11 après la reprise du flux pqv (la VM, à court de mémoire, avait interrompu les tâches les 26 et 27/11). Ce sont les deux premiers relevés produits avec la consigne mise à jour le 27/11. Total : **963 positions** (+19), pack de test installé (non publié).
**Analyse chiffrée** : [2026-11-28_analyse_comparative_10.md](2026-11-28_analyse_comparative_10.md) (`python outils/comparer.py 10`). Note précédente : [n°9](2026-11-27_recensement_9.md).

---

## 1. Méthode de vérification

- Les deux livrables ont été lus en entier ; chaque citation proposée a été cherchée mot pour mot dans sa source téléchargée (même script que pour la note n°9). **Toutes les citations retenues ont été retrouvées** (10 pour Le Pen, 13 pour Zemmour), dans des pages sans abonnement.
- Le contexte de chaque citation courte (« Oui, il faut travailler plus », « Elle n'est pas dans ma liste maintenant ») a été relu dans la source avant de fixer la valeur.

## 2. Bilan

| Candidat | Ajouts | « À confirmer » levés | Écartées | Autres décisions |
|---|---:|---:|---:|---|
| Marine Le Pen | 6 | 4 | — | retr8 : source officielle, reste « à confirmer » |
| Éric Zemmour | 13 | — | 1 | jus2 : source inchangée (citation du site de campagne) |
| **Total** | **19** | **4** | **1** | |

« À confirmer » : 255 → 268 positions (28 %). Tous les ajouts de Zemmour viennent de la presse ou d'entretiens rapportés : son programme n'est toujours pas publié et le site de son parti est inaccessible.

### Le Pen

- **Ajouts** : san5/san6 (1/−1, remplacement de l'AME par une aide médicale d'urgence, La Dépêche, « à confirmer ») ; plan logement publié sur le site de campagne le 19/11 : log3 (0,5, « 100 000 logements sociaux par an », sous le seuil de 150 000, R2), log4 (1, suppression de la loi SRU), log5 (−1, miroir, « à confirmer ») ; om6 (0,5, accès à l'eau outre-mer « grande cause publique » : un engagement, pas un plan d'urgence ; Hermès la donnait non déduite, saisie « à confirmer »).
- **« À confirmer » levés** (valeurs inchangées, sources officielles) : eco13 (page des déplacements : « priorité nationale dans les 200 milliards annuels de commande publique ») ; retr4, retr5, retr6 (page officielle de la réforme des retraites, publiée le 24/11 : abrogation de la réforme de 2023, « en restaurant la répartition et en instaurant la capitalisation »). La veille du 18/11 (note n°9) n'avait trouvé aucune source primaire ; elle existe désormais.
- **retr8** (critères de pénibilité) : la page officielle dit que ces critères sont « souvent trop complexes » et les remplace par l'âge du premier emploi ; l'opposition à la mesure reste déduite, « à confirmer » maintenu.
- **Non saisie** : imm9 (l'expulsion des étrangers délinquants n'est pas l'exécution systématique des OQTF) — Hermès ne la proposait pas non plus.

### Zemmour

- **Finances publiques** : eco9 (0,5, « grand plan de redressement des finances publiques », sans objectif chiffré, comme Lisnard) et eco10 (−1, baisse des dépenses publiques) — live TF1info du 10/11, « à confirmer ».
- **Immigration** : imm1 (1, « un référendum sur la politique migratoire », TF1info). Écartée le 15/11 faute de source lisible, elle est désormais sourcée. Hermès signale un message du compte officiel du 24/11 (Instagram) qui la confirmerait ; non vérifié (réseau non lisible sans compte), à reprendre au prochain relevé.
- **Retraites** (entretien BFMTV du 17/09) : retr1 et retr3 (−1, « Oui, il faut travailler plus », dans un passage favorable à l'allongement de la durée du travail), retr2 (0,5, « 64 voire 65 ans », fourchette commençant sous le seuil, R2), retr5 (1) et retr6 (−1) (capitalisation, « le système par répartition est mort et condamné »).
- **Défense et Ukraine** (même entretien) : eu6 (0,5, renforcer l'armée sans chiffre), eu8 (−1, « Elle n'est pas dans ma liste maintenant » en réponse à la question sur l'aide à l'Ukraine, motivée par les contraintes budgétaires), eu9 (0,5, « favoriser la paix », sans arrêt des livraisons d'armes).
- **Numérique** (meeting de Toulon du 21/11, compte rendu franceinfo) : num3 (1) et num2 (−1, miroir), sur la citation « L'anonymat sur internet, c'est le secret de l'isoloir ». Hermès proposait pour num3 une autre phrase (« liberté numérique ») qui ne nomme pas l'anonymat : la citation la plus directe a été retenue pour les deux. Ces deux mesures étaient parmi les dernières orphelines du catalogue (note n°8).
- **Écartée** : san1 (−1 déduit des postes de soignants « sanctuarisés » : ne pas supprimer de postes n'est pas s'opposer à 20 000 recrutements ; R1, ne jamais deviner).
- **Non retenu** : changement de source de jus2 (la citation du site de campagne, « Fin des aménagements de peine », est toujours en ligne) ; levée du « à confirmer » de soli3 sur une source de presse (R5).

## 3. Ce que montrent ces relevés

- **La consigne du 27/11 est suivie** : aucun retrait proposé sans vérification (Hermès a relu les pages sources et noté leur état), pas de −1/−1 abusif, sources vidéo remplacées par des textes publiés, articles réservés aux abonnés contournés par un autre média, nature « réseau social » utilisée. Les déductions sont signalées (« déduite : oui ») ; une seule était infondée (san1), contre 4 à 6 par lot auparavant.
- **Les sources officielles finissent par paraître** : la réforme des retraites du RN, connue par la seule presse le 18/11, est publiée sur le site de campagne le 24/11 ; trois « à confirmer » ont pu être levés. Il vaut la peine de rechercher, à chaque complément, la source primaire des positions de presse.
- **Zemmour reste mal couvert sur sources officielles** (32 positions, dont 23 « à confirmer ») : son site ne contient que cinq priorités et le site de Reconquête est inaccessible. La publication de son programme (annoncée, confiée à Sarah Knafo) permettra de lever ces marquages.
- **La VM d'Hermès est sous-dimensionnée** : deux tâches perdues (Ruffin le 26/11, Tondelier le 27/11) par manque de mémoire ; la fermeture d'un navigateur ouvert depuis cinq jours a suffi à relancer la file.

## 4. Points à arbitrer par l'éditeur

1. **Zemmour, plan Knafo (budget2027.fr)** : 24 mesures d'économies signées Sarah Knafo, que le candidat endosse globalement (« 140 milliards ») sans les reprendre une à une. Proposition d'Hermès, retenue en attendant : **ne pas les attribuer au candidat** tant qu'un document de campagne ne les reprend pas. À confirmer.
2. **Zemmour retr5** : « on va progressivement mettre de la capitalisation… ça va prendre très longtemps » — saisi à 1 (la mesure demande seulement d'introduire une part de capitalisation ; il veut aller plus loin). Hermès suggère 0,5 en raison de la lenteur annoncée. Garder 1 ?

## 5. Pistes

1. Revérifier au prochain relevé de Zemmour le message du 24/11 (référendum sur l'immigration) sur une page lisible sans compte, pour lever le « à confirmer » d'imm1 (type `reseau_social`).
2. Relever au prochain passage de Le Pen les annonces postérieures au 21/11 signalées par Hermès : impôt sur les sociétés progressif (26/11) et programme outre-mer (27/11 : autonomie, bouclier tarifaire aérien, octroi de mer).
3. Augmenter la mémoire de la VM d'Hermès (3 Go aujourd'hui) pour éviter de nouvelles interruptions de la file.
