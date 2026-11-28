# Note d'enseignements n°12 — relevés du 28/11 de Riner et de Ruffin vérifiés et saisis

**Date** : 28/11/2026 · **Lot** : 7 (étape 5, suite) · **Périmètre** : relevés d'Hermès du 28/11/2026 pour Teddy Riner et François Ruffin (mode « relevé »). Celui de Ruffin est le premier à aboutir depuis le 14/11 : les tâches du 21/11 et du 26/11 avaient échoué. Total : **995 positions** (+7), pack de test installé (non publié).
**Analyse chiffrée** : [2026-11-28_analyse_comparative_12.md](2026-11-28_analyse_comparative_12.md) (`python outils/comparer.py 12`). Note précédente : [n°11](2026-11-28_recensement_11.md).

---

## 1. Méthode de vérification

- **Extraction** des tableaux de positions (70 lignes) et **comparaison** avec les positions saisies : 10 positions nouvelles, 1 changement de valeur proposé ; les autres lignes reprennent une position saisie à la même valeur.
- **Vérification mot pour mot** des citations nouvelles. Libération et France 24 refusent le téléchargement automatique (erreur 403) : l'article de France 24 a été lu par un lecteur web, qui a confirmé les citations mot pour mot ; celui de Libération est resté inaccessible.

## 2. Bilan

| Candidat | Ajouts | Écartées | Autres décisions |
|---|---:|---:|---|
| Teddy Riner | 2 | 2 | — |
| François Ruffin | 5 | 1 | trav1 maintenue à 0,5 (R2) |
| **Total** | **7** | **3** | |

« À confirmer » : 277 → 281 positions (28 %).

### Riner

- **Ajouts** (France 24, 25/11, propos tenus au congrès des maires, « à confirmer ») : eu8 (−1, « arrêtons de donner de l'argent que nous n'avons pas » à l'Ukraine ; l'article ne précise pas s'il s'agit d'aide militaire), eu9 (0,5, « s'il faut, je vais m'asseoir avec la Russie et Zelensky demain » : priorité à la négociation, sans arrêt des livraisons d'armes annoncé).
- **Écartées** : jus5 (« plus de places de prison », Libération inaccessible, R6) ; eco5 (normes et « difficultés administratives » : ce ne sont pas les impôts de production, même décision que le 27/11).
- Riner n'a toujours ni site ni programme : 6 positions, toutes « à confirmer ».

### Ruffin

- Le site de campagne `nouspresident.fr` publie désormais des plans d'action détaillés, dont un **plan de redressement** chiffré.
- **Ajouts** : eco11 (1, « Proposition 1 : Taxe Zucman (18,5 Md€) », plan de redressement) et eco12 (−1, miroir) ; eco13 (1, « Buy French Act » visant 80 % de commande publique localisée en France) et eco14 (−1, miroir) ; soli6 (1, « garantie jeune universelle et sans conditions », définie dans le texte comme « un revenu de solidarité active versé tous les mois »).
- **Non retenu** : trav1 0,5 → 1. Un SMIC à 1 600 € net représente environ +98 € par mois, moins que les +10 % de la mesure : 0,5 (R2, décision du 14/11).
- **Écartée** : agri2 (−1 sans citation : Hermès déduit un refus d'alignement des règles de l'objectif de sortie des intrants ; R6).

## 3. Ce que montrent ces relevés

- **Les grands médias bloquent de plus en plus le téléchargement automatique** (Libération, France 24, comme Le Monde) ; un lecteur web permet parfois de vérifier, pas toujours. Pour les candidats sans programme comme Riner, la couverture dépend de ces articles.
- **Hermès réapplique encore des corrections déjà refusées** (trav1 de Ruffin, eco5 de Riner). Joindre à la consigne la liste des décisions déjà prises éviterait de les rejuger chaque semaine.
- **Couverture** : Ruffin atteint 61 positions (35 %) ; ses nouveaux plans d'action permettront d'en ajouter au prochain complément.

## 4. Points à arbitrer par l'éditeur

Aucun.

## 5. Pistes

1. Ajouter à `positions_actuelles.md` (envoyé à Hermès) les décisions de valeur déjà prises et leur motif, pour qu'Hermès ne les repropose pas.
2. Prévoir un moyen de vérifier les articles que le téléchargement automatique ne peut pas lire (lecteur web ou copie manuelle de l'éditeur).
