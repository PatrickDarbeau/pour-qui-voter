# Note d'enseignements n°11 — complément d'Attal (21/11), veille du 23/11 et premiers relevés du 28/11 vérifiés et saisis

**Date** : 28/11/2026 · **Lot** : 7 (étape 5, suite) · **Périmètre** : six livrables d'Hermès exécutés le 28/11 avec la consigne du 27/11 — complément d'Attal daté du 21/11, veille du 23/11 (meeting de Zemmour à Toulon, site de Riner), relevés du 28/11 d'Arthaud, Asselineau, Dupont-Aignan et Philippot. Total : **988 positions** (+25), pack de test installé (non publié).
**Analyse chiffrée** : [2026-11-28_analyse_comparative_11.md](2026-11-28_analyse_comparative_11.md) (`python outils/comparer.py 11`). Note précédente : [n°10](2026-11-28_recensement_10.md).

---

## 1. Méthode de vérification

- **Extraction** des tableaux de positions des cinq relevés (364 lignes) et **comparaison** avec les positions saisies : 30 positions nouvelles, 3 changements de valeur ; les autres lignes reprennent une position saisie (même valeur), le plus souvent avec la même citation.
- **Vérification mot pour mot** des citations nouvelles ou modifiées dans leur source téléchargée : **32 sur 34 retrouvées** ; les 2 autres renvoient à un article du Monde réservé aux abonnés. Le contexte des citations courtes et des déductions a été relu. Les 2 « à confirmer » levés pour Attal ont fait l'objet du même contrôle.
- Les positions déjà saisies ne sont pas revérifiées une à une : Hermès les a revérifiées sur leurs sources (pages relues, PDF retéléchargés) et ne propose **aucun retrait** ; la revérification complète du 27/11 (note n°9) les avait toutes retrouvées.

## 2. Bilan

| Candidat | Ajouts | Valeurs corrigées | « À confirmer » levés | Écartées |
|---|---:|---:|---:|---:|
| Gabriel Attal (21/11) | 9 | — | 2 | — |
| Nathalie Arthaud | 3 | — | — | 1 |
| François Asselineau | — | — | — | — |
| Nicolas Dupont-Aignan | 12 | 3 | — | 4 |
| Florian Philippot | 1 | — | — | — |
| Veille du 23/11 (Zemmour, Riner) | — | — | — | — |
| **Total** | **25** | **3** | **2** | **5** |

« À confirmer » : 268 → 277 positions (28 %).

### Attal

- **Ajouts** (pages de campagne) : aide à mourir (san7 1 ; san8 −1, miroir, « à confirmer »), RSA conditionné à 15 heures d'activité (soli4 1 ; soli5 −1, miroir), prestations sociales attribuées selon le travail et non la nationalité (imm7 −1), places de prison sans chiffre (jus5 0,5, R2), 3 000 magistrats et greffiers (jus8 0,5, « à confirmer » : ce n'est pas un doublement du budget), Parcoursup maintenu (edu4 −1), retenues d'eau agricoles (agri8 0,5).
- **« À confirmer » levés** : retr4 (−1, « Supprimer l'âge légal de départ et ne garder que la durée de cotisation ») et ins14 (1, « le Sénat à 200 sénateurs » : réduit, donc conservé) ; ins13 reprend la même citation mais reste « à confirmer » (miroir), comme pour Dupont-Aignan.
- **Non retenus** : Hermès propose de lever « toutes » les positions « à confirmer » d'Attal. Pour la plupart, la citation nouvelle ne nomme pas la mesure (eco13/eco14, eu1/eu2, eu10 : préférence et « économie » européennes ; retr9 : système « universel », sans les points) ou la position est un miroir : marquage maintenu.
- Attal a publié le 23/11 une soixantaine de pages de mesures (173 au total). Elles seront exploitées au relevé suivant.

### Arthaud

- **Ajouts** (journal de Lutte ouvrière, « à confirmer » sauf sec4) : sec4 (−1, titre « Loi « permis de tuer » : impunité policière renforcée »), log2 (−1, critique des amendements visant à supprimer l'encadrement des loyers), ecl11 (−1, assouplir l'échéance de 2035, c'est « céder aux desiderata des constructeurs automobiles » ; article de septembre 2025).
- **Écartée** : eco11 (−1 sur la taxe Zucman, déduit de « en appeler aux États pour réguler le capitalisme… ») : la mesure n'est pas nommée et le rejet de toute réforme relève plutôt du renvoi dos à dos (R3).

### Asselineau

- Aucune position nouvelle. Hermès **rétablit lui-même** les quatre positions qu'il proposait de retirer le 21/11 (trav1, retr5, retr6, retr7) : la liste de mesures de `upr.fr/le-frexit` n'apparaît qu'au rendu du navigateur, pas dans l'extraction statique qu'il avait utilisée. Ces positions n'avaient pas été retirées (note n°9).

### Dupont-Aignan

- **Ajouts** : investissement au prix du déficit (eco10 −1, « à confirmer »), réindexation des pensions et des traitements des fonctionnaires (trav6 0,5, « à confirmer »), opposition à l'aide à mourir (san7 −1, « à confirmer »), AAH relevée au seuil de pauvreté pour le handicap lourd (soli7 0,5), allocations familiales dès le premier enfant (soli9 1), 1 % du budget à la culture (cult1 1), encadrement des loyers (log1 −1 ; log2 0,5, entretien rapporté par pap.fr, « à confirmer »), octroi de mer conservé ou remplacé selon la production locale (om4 0,5), opposition à l'interdiction des réseaux sociaux aux moins de 15 ans (num1 −1), anonymat en ligne (num3 1 ; num2 −1, miroir).
- **Valeurs corrigées** : eco9 0,5 → 1 (plan de financement du 16/11 : déficit à 2,9 % du PIB en 2030) ; ecl9 0,5 → 1 (« Stopper les projets éoliens ») ; **edu4 −1 → 1** (« Suppression de Parcoursup », communiqué de Limoges du 20/10, confirmé le 29/10), « à confirmer » parce que la page du projet, non datée, dit encore « Réformer le système Parcoursup ».
- **Écartées** : retr1 et retr4 (Le Monde, réservé aux abonnés, comme le 21/11) ; cult9 et log3 (mêmes déductions qu'au 21/11 : le régime des intermittents n'est pas celui des artistes-auteurs ; 400 000 logements sans part sociale).
- **Paire om4/om5 à 0,5/0,5** : position intermédiaire explicite, tirée du même passage (« le conserver quand il y a des productions locales, le remplacer par une TVA… »). Déclarée dans `PAIRES_EXAMINEES` en attendant la validation de l'éditeur (§4).

### Philippot

- **Ajout** : num2 (−1, pétition contre l'obligation de « fournir une pièce d'identité pour accéder à ses réseaux sociaux »). Les 74 autres lignes reprennent les positions saisies, revérifiées sur le livret et la Charte.

### Veille du 23/11

- **Zemmour** : le meeting de Toulon n'est connu que par la presse ; les deux positions qu'il apporte (anonymat en ligne) sont déjà saisies (note n°10). Ses autres annonces (suppression de l'Arcom, loi de 1881, CSG, droits de succession) sont hors catalogue.
- **Riner** : `riner2027.fr` toujours inaccessible, aucun programme. Ses propos sur l'Ukraine (25/11) sont postérieurs à la veille, à reprendre au prochain relevé.

## 3. Ce que montrent ces relevés

- **La consigne du 27/11 produit des relevés plus sûrs** : aucun retrait infondé, aucun −1/−1 abusif, aucune source vidéo, et Hermès a corrigé de lui-même son erreur sur Asselineau en expliquant sa cause (contenu affiché par le navigateur, absent du HTML statique). Les citations ne sont plus retouchées.
- **Il reste deux faiblesses** : Hermès continue de présenter des miroirs comme « non déduits », et il propose de lever des « à confirmer » sur des citations qui ne nomment pas la mesure (Attal). Une source officielle ne suffit pas : il faut aussi qu'elle tranche la mesure.
- **Les relevés hebdomadaires suivent bien l'actualité des programmes** : Dupont-Aignan publie un plan de financement chiffré (16/11) et un communiqué contredisant une page plus ancienne (Parcoursup) ; Attal met en ligne une soixantaine de mesures. Les pages non datées des sites de partis peuvent être en retard sur les communiqués : c'est la source la plus récente et la plus explicite qui l'emporte, signalée « à confirmer » tant que les deux coexistent.
- **Couverture** : Dupont-Aignan atteint 112 positions (65 %), Philippot 75 (44 %), Attal 59 (34 %). Arthaud (35) et Asselineau (31) restent faibles faute de programme.

## 4. Points à arbitrer par l'éditeur

1. **Dupont-Aignan om4/om5** (octroi de mer) : 0,5 sur les deux mesures, position intermédiaire explicite (conservé s'il protège une production locale, remplacé par une TVA sinon). Valider la paire ?
2. **Dupont-Aignan edu4** : le communiqué du 20/10 (« Suppression de Parcoursup ») l'emporte-t-il sur la page du projet (« Réformer le système Parcoursup ») ? Saisi à 1, « à confirmer ».

## 5. Pistes

1. Préciser dans la consigne d'Hermès qu'un « à confirmer » ne se lève qu'avec une citation officielle **qui nomme la mesure**, et qu'une position miroir est toujours « déduite : oui ».
2. Exploiter au prochain relevé d'Attal les pages de mesures publiées le 23/11 et le 27/11.
