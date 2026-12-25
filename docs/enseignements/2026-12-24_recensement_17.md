# Note d'enseignements n°17 — trois premiers relevés du 19/12 vérifiés et saisis

**Date** : 24/12/2026 · **Lot** : 7 (étape 5, suite) · **Périmètre** : relevés d'Hermès du 19/12 pour Arthaud, Asselineau et Dupont-Aignan. Les six autres (Philippot, Riner, Villepin, Roussel, Retailleau, Lisnard) sont encore dans la file.
Total : **1 196 positions** (−1), pack de test installé (non publié).
**Analyse chiffrée** : [2026-12-24_analyse_comparative_17.md](2026-12-24_analyse_comparative_17.md) (`python outils/comparer.py 17`). Note précédente : [n°16](2026-12-15_recensement_16.md).

---

## 1. Vérification

Les 184 citations déjà saisies de ces trois candidats ont été recherchées par script dans leurs 55 sources (pages et PDF), avec les 3 nouvelles proposées sur la page Santé : 181 sur 187 retrouvées. Les 6 autres :

- **Dupont-Aignan san1, san3, soli4** : la page Santé du parti a été réécrite le 18/12/2026 (§2) ;
- **Arthaud log3** : la citation saisie n'était pas mot pour mot ; elle est remplacée par le texte exact, valeur inchangée ;
- **Dupont-Aignan log1, log2** : pap.fr refuse le téléchargement (403). Non revérifiées, conservées « à confirmer ».

## 2. Bilan

| Candidat | Ajoutées | Retirées | Autres changements |
|---|---:|---:|---|
| Arthaud | 0 | 0 | citation de log3 corrigée |
| Asselineau | 0 | 0 | — |
| Dupont-Aignan | 0 | 1 | san1 et san3 : citation et date actualisées ; retr1 et retr4 : nouvelle adresse de la page Économie |

- **soli4 retirée (Dupont-Aignan, 0,5)** : « Conditionner l'accès aux aides sociales à la volonté d'insertion dans la société » a disparu de la page Santé. Le retrait a été vérifié comme un ajout : recherche de « RSA », « carence », « aides sociales », « 15 heures » et « assistanat » dans 44 documents du parti. Il ne reste que des conditions visant les étrangers ou les familles de mineurs délinquants, qui sont un autre objet.

### Écartées

- **Dupont-Aignan san2** (0,5 proposé) : « Organiser progressivement une participation des nouveaux médecins à l'effort national dans les territoires les moins bien dotés » ne dit rien des zones bien dotées, et les modalités restent à définir. Hermès signalait lui-même le doute. Voir §3.
- **Arthaud eco11** (note n°16), **Dupont-Aignan cult9 et log3** (notes n°9 et n°16) : reproposées sans élément nouveau.

## 3. Arbitrage demandé à l'éditeur

1. **Dupont-Aignan san2** : laisser vide (choix actuel), ou saisir 0,5 « à confirmer » en lisant cette « participation » comme une contrainte atténuée ? Pour comparaison, Philippe est à 0,5 parce qu'il conditionne explicitement l'installation dans les territoires où les médecins sont nombreux. **Arbitré le 25/12/2026 : san2 reste vide.** Une source qui viserait les zones bien dotées, ou une contrainte explicite, pourra rouvrir la question.

Les arbitrages des notes n°10, n°11, n°14 et n°15 restent ouverts.

## 4. Lecture comparative (neutre)

La semaine n'apporte aucune position nouvelle pour ces trois candidats. Arthaud et Asselineau (20 % de couverture chacun) n'ont toujours pas publié de programme complet ; Asselineau annonce le sien « prochainement ». Leur faible couverture tient à cette absence, pas à la collecte.

## 5. Fonctionnement et pistes

- **File GLM bloquée trois heures** : la tâche Philippot a été tuée à 15 h 38 par manque de mémoire sur la VM (3 Go). Hermès l'a classée « unknown », état que la file prenait pour une tâche en cours. Corrigé sur la VM : une exécution « unknown » qui a une date de fin est traitée comme terminée. Philippot a été recréée et relancée.
- L'augmentation de la mémoire de la VM, déjà proposée dans la note n°10, éviterait ces interruptions.
- Les pages de projet de Debout la France changent en ce moment (cinq modifiées dans la semaine) : revérifier toutes ses citations avant le pack du 15/01/2027.
- Joindre à la consigne d'Hermès la liste des positions écartées avec leur motif (déjà proposé, note n°16) : trois propositions sur quatre étaient des reprises.
