# Note d'enseignements n°15 — premier relevé de Dominique de Villepin vérifié et saisi

**Date** : 29/11/2026 · **Lot** : 7 (étape 5, suite) · **Périmètre** : premier relevé d'Hermès pour Dominique de Villepin (La France humaniste), livré le 29/11 à 0 h 15. Total : **1 105 positions** (+57), pack de test installé (non publié).
**Analyse chiffrée** : [2026-11-29_analyse_comparative_15.md](2026-11-29_analyse_comparative_15.md) (`python outils/comparer.py 15`). Note précédente : [n°14](2026-11-28_recensement_14.md).

---

## 1. Méthode de vérification

- **Source unique** : le programme « Réussir à nouveau » (258 propositions en 25 chapitres), publié le 20/11/2026 sur le site du mouvement, `lafrancehumaniste.fr/programme/reussir-a-nouveau/chapitre-N.html`. Contrairement à ce que disait la consigne du 27/11, le site n'est plus vide : les pages des chapitres se téléchargent sans difficulté.
- **Vérification mot pour mot** : les 60 positions proposées par Hermès (66 fragments de citation, sur 18 chapitres) sont toutes retrouvées du premier coup. Les deux articles de presse (LCP, franceinfo) ne servent que d'appui ; aucune position n'en dépend.
- **Type de source** : `site_officiel`. Le site du mouvement tient lieu de site de campagne, comme celui de Nouvelle Énergie pour Lisnard.
- **Valeurs** : chaque valeur a été confrontée aux décisions déjà prises pour les autres candidats sur la même mesure.

## 2. Bilan

| | Nombre |
|---|---:|
| Positions proposées | 60 |
| Saisies telles quelles | 55 |
| Saisies avec une valeur corrigée | 2 (eco14, ins4) |
| Écartées | 3 (trav1, retr7, soli6) |
| **Saisies** | **57** (18 soutient, 25 en partie, 14 s'oppose) |
| Dont « à confirmer » | 13 |

Villepin couvre 33 % des mesures, au niveau de Roussel ou d'Attal. Le nombre de positions « à confirmer » passe de 310 à 323 (29 %).

### Valeurs corrigées

- **eco14 −1 → 1** (« à confirmer ») : un « Buy European Act » réserve la commande publique aux entreprises européennes. Il la laisse donc ouverte à toutes celles-ci, ce que dit la mesure. Même lecture que pour le « buy green and european act » de Tondelier (eco13 0,5, eco14 1). eco13 reste à 0,5, car la préférence est européenne et non française.
- **ins4 0,5 → −1** (« à confirmer ») : avec Villepin, le vote blanc entraîne une nouvelle élection s'il atteint 50 %, ce qui contredit « sans effet sur le résultat ». Même lecture que pour Mélenchon et Tondelier (ins3 0,5, ins4 −1). Cela évite aussi une paire 0,5/0,5 qui n'est pas un véritable intermédiaire.

### Écartées

- **trav1** (SMIC +10 %) : le programme vise +100 € nets au salaire minimum par une bascule de cotisations vers la CSG. Son introduction met en garde contre les hausses du SMIC, « aussi souhaitables qu'elles puissent être ». L'instrument n'est pas celui de la mesure, et l'orientation est ambiguë.
- **retr7** (minimum de pension au SMIC net) : « une retraite minimum » est garantie, sans niveau chiffré. Rien n'indique une hausse (même décision que pour Lisnard, note n°14).
- **soli6** (RSA dès 18 ans) : la bourse d'autonomie de 400 € est attribuée sur projet et remboursable. Ce n'est pas un revenu minimum.

### Retenues avec une remarque

- **Retraites, troisième option (R4)** : retr1 à retr4 sont à −1, parce que le programme supprime tout âge légal (« Chacun part à l'âge qu'il souhaite »). La paire retr1/retr2 est déclarée dans `PAIRES_EXAMINEES` (§4). Le modèle sera soumis à une méthode de consensus, puis à un référendum en avril 2028 ; il est à revoir à chaque relevé.
- **Positions déduites, toutes « à confirmer »** :
  - eco10 −1 (règle organique sur les déficits) ;
  - eco11 0,5 (ISF rétabli, pas un impôt minimal ; comme Philippot) ;
  - trav6 0,5 (point d'indice seulement) ;
  - retr8 0,5 (pénibilité par points, critères non nommés) ;
  - san4 et san9 0,5 (plafond de reste à charge selon le revenu) ;
  - edu1 0,5 (classes allégées ciblées) ;
  - agri1 0,5 (phytosanitaires réduits de moitié, glyphosate non nommé) ;
  - agri3 0,5 (contrats tenant compte des coûts) ;
  - imm8 1 (rejet des « préférences nationales »).
- **eco12** : aucune position. L'impôt unique sur le patrimoine n'est pas un impôt spécifique sur les très hauts patrimoines.

## 3. Ce que montre ce relevé

- **Un programme complet et citable** : c'est le premier candidat dont presque toutes les positions viennent d'un programme publié en entier. Aucune citation ne repose sur la presse, et aucune page n'a été réécrite entre le passage d'Hermès et la vérification.
- **Des positions souvent intermédiaires** : 25 positions sur 57 sont à 0,5. Le programme choisit volontiers une voie médiane, comme l'OTAN réformée, les autoroutes reprises à l'échéance des concessions ou le privé sous contrat financé selon la mixité sociale.
- **Silences** : 112 mesures restent sans position. Le programme ne parle ni de drogues, ni de droit du sol, ni de proportionnelle, ni de Mercosur, ni de voitures thermiques. Ces sujets seront à chercher dans les entretiens lors des prochains relevés.

## 4. Points à arbitrer par l'éditeur

1. **Retraites, retr1 à retr4 à −1** : la suppression de tout âge légal est-elle bien une troisième option qui exclut les quatre mesures (R4) ? La paire retr1/retr2 est déclarée dans `PAIRES_EXAMINEES` en attendant votre validation.
2. **eco14 à 1 et ins4 à −1** : validez-vous ces deux corrections, alignées sur Tondelier et Mélenchon ?
3. **trav1, retr7, soli6 écartées** : d'accord ?

## 5. Pistes

1. Ajouter à la veille hebdomadaire de Villepin les entretiens et émissions, pour couvrir les sujets absents du programme (immigration, sécurité, institutions).
2. Corriger la consigne d'Hermès, qui décrit encore le site de La France humaniste comme « presque vide ».
