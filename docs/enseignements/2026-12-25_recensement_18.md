# Note d'enseignements n°18 — six derniers relevés du 19/12 vérifiés et saisis

**Date** : 25/12/2026 · **Lot** : 7 (étape 5, suite) · **Périmètre** : relevés d'Hermès du 19/12 (livrés le 24/12) pour Philippot, Riner, Villepin, Roussel, Retailleau et Lisnard. La veille du 19/12 est terminée.
Total : **1 225 positions** (+29), pack de test installé (non publié).
**Analyse chiffrée** : [2026-12-25_analyse_comparative_18.md](2026-12-25_analyse_comparative_18.md) (`python outils/comparer.py 18`). Note précédente : [n°17](2026-12-24_recensement_17.md).

---

## 1. Vérification

Toutes les citations de Riner, Villepin, Roussel, Retailleau et Lisnard, anciennes et nouvelles, ont été recherchées par script dans leurs sources : 295 sur 300 sont retrouvées. Les cinq autres :

- **Retailleau eu6** (nouvelle) : le site du Sénat ne répond pas depuis le PC ; citation lue dans le compte rendu depuis la VM ;
- **Retailleau trav8** : la citation contient une précision entre crochets ; le reste est exact ;
- **Riner eu8, eu9** : France 24 refuse le téléchargement (403). Non revérifiées ici, relues par Hermès le 24/12 ;
- **Lisnard num1** : message X, illisible sans compte. Non revérifiée.

**Philippot** : `les-patriotes.fr` refuse désormais nos téléchargements (403), y compris pour son livret et sa charte. L'essentiel de ses 75 positions n'a donc **pas** été revérifié par nous. Hermès les a contrôlées le 24/12 (livret identique octet pour octet à celui du 12/12) et ne propose aucun changement. À relire dans un navigateur avant le pack du 15/01/2027.

## 2. Bilan

| Candidat | Ajoutées | Valeurs corrigées | Autres changements |
|---|---:|---:|---|
| Philippot | 0 | 0 | — |
| Riner | 1 | 0 | — |
| Villepin | 8 | 1 | — |
| Roussel | 11 | 1 | 6 « à confirmer » levés en plus d'eco13 ; 3 adresses disparues remplacées |
| Retailleau | 3 | 0 | citation d'eco5 rétablie mot pour mot |
| Lisnard | 6 | 1 | citations d'imm8 et d'edu8 actualisées |

Les positions « à confirmer » passent de 365 à 379 (31 %).

- **Riner** : eco5 = 1, « moins d'impôts de production » (Toulouse, 16/12). C'est son premier « soutient ». Presse, donc « à confirmer ».
- **Villepin** : loi SRU (log4 −1, log5 1), pass Culture (cult6 0,5, cult7 −1), cloud souverain (num9 0,5), euro (eu11 1), Sénat (ins14 1), eco12 −1 ; **eco11 0,5 → −1** (« non pas la taxe Zucman »).
- **Roussel** : son site publie 20 mesures. Nucléaire (ecl1 −1, ecl2 1), sortie du marché européen de l'électricité (ecl5 1, ecl6 −1), renouvelables (ecl10 1), TVA sur l'énergie (soli3 0,5), marges de la distribution (soli8 0,5), hôpital (san1 1), audiovisuel public (cult3 1), régularisations (imm4 1), commande publique (eco14 −1 ; **eco13 0,5 → 1**, part fixée à 60 %).
- **Retailleau** : voitures thermiques (ecl11 1, ecl12 −1) et défense à 3,5 % du PIB (eu6 1), toutes « à confirmer ».
- **Lisnard** : OTAN (eu4 −1, eu5 1), fin de vie (san7 −1, san8 1), « Buy American Act » européen (eco13 0,5), chômage (trav5 −1), toutes « à confirmer » ; **eu6 0,5 → 1** (3 % du PIB en trois ans). Sa condition de résidence pour les prestations passe de cinq à dix ans (imm8, valeur inchangée).

### Différences avec les propositions d'Hermès

- **Écartées** :
  - Lisnard **jus2 à 1** : les travaux d'intérêt général « dès le premier acte délictueux » ne visent que les mineurs. Reste à 0,5 ;
  - Lisnard **retr7** : le minimum vieillesse est « maintenu à son niveau actuel », ce n'est ni une hausse ni le SMIC net (même décision que dans la note n°14) ;
  - Villepin **soli3** : il garde le taux réduit de TVA, il ne le baisse pas ;
  - Villepin **eu1** : aucune compétence nouvelle pour l'Union ; le même discours accepte de perdre « un peu d'unité » ;
  - Villepin **ecl10 à 1** : la chronique qui cite l'éolien terrestre et le solaire date d'août 2025, et le programme, plus récent, ne nomme que l'éolien en mer. Reste à 0,5 ;
  - Villepin **trav1, retr7, soli6, ecl11, ecl12, eco14, ins4** : reproposées sans élément nouveau (notes n°15 et n°16).
- **Valeur modifiée** : Villepin **eu11** et **ins14**, 0,5 proposé, saisies à 1 « à confirmer ». Le doute se signale par « à confirmer », pas par une valeur atténuée (R1, R5) ; même lecture que pour les autres candidats.

## 3. Arbitrages demandés à l'éditeur

1. **Mesures dépassées par l'actualité (catalogue)** : selon les sources lues, deux lois ont été votées.
   - **sec4/sec5** : une présomption d'usage légal des armes a été adoptée définitivement le 20/11/2026 (communiqué du PCF). « Instaurer » et « conserver le régime actuel » ne décrivent plus la situation. **Réglé le 25/12/2026** : loi n° 2026-1237 du 23 décembre 2026, mesures reformulées (maintenir / abroger).
   - **san7/san8** : une loi ouvre l'accès à l'euthanasie (question de Valeurs actuelles à Lisnard, 18/12/2026). « Légaliser » est dépassé. **Réglé le 25/12/2026** : loi n° 2026-794 du 18 août 2026, mesures reformulées (maintenir / abroger).
   - À vérifier au Journal officiel, puis reformuler avant le 15/01/2027 ? Rien n'a été modifié.
2. **Villepin eco11/eco12 à −1/−1** : troisième option (ISF rétabli), comme Le Pen. Paire ajoutée à `PAIRES_EXAMINEES`.
3. **Riner eco5 à 1**, ou 0,5 parce que le « pacte jeunesse industrie » vise surtout l'industrie ?
4. **Retailleau ecl11/ecl12** : tribune cosignée de juillet 2025, antérieure à sa candidature. La garder ?
5. **Villepin eu11 et ins14 à 1** : déduites de phrases indirectes. Les garder ?
6. **Lisnard trav5 à −1** : déduite de ce qu'il « ne conteste pas le principe » de la réforme. La garder ?

Les arbitrages des notes n°10, n°11, n°14 et n°15 restent ouverts.

## 4. Lecture comparative (neutre)

Roussel (40 %), Villepin (41 %), Lisnard (42 %) et Retailleau (45 %) se rapprochent du niveau de Philippot (44 %). Riner reste à 7 % et n'a pas publié de programme. Les écarts de couverture tiennent toujours d'abord à ce que chacun a publié : Mélenchon et Tondelier sont à 85 %.

## 5. Fonctionnement et pistes

- Les sites de campagne sont refaits en pleine campagne : trois adresses de Roussel ont disparu en un mois. Revérifier toutes les sources juste avant chaque pack.
- Le balayage complet des 53 chroniques de Villepin a fourni l'essentiel de ses ajouts. Ces textes sont parfois antérieurs au programme : en cas de divergence, le plus récent prime.
- Joindre à la consigne d'Hermès la liste des positions écartées avec leur motif (déjà proposé, notes n°16 et n°17) : huit propositions de cette livraison étaient des reprises.
