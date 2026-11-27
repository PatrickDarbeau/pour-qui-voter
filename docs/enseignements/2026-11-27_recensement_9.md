# Note d'enseignements n°9 — veille du 18/11 et relevés du 21/11 vérifiés et saisis

**Date** : 27/11/2026 · **Lot** : 7 (étape 5, suite) · **Périmètre** : la veille d'Hermès du 18/11/2026 (réforme des retraites présentée par Marine Le Pen le 17/11, site de Teddy Riner) et ses relevés complets du 21/11/2026 pour Arthaud, Asselineau, Dupont-Aignan, Philippot et Riner. Total : **944 positions** (+34), pack de test installé (non publié).
**Analyse chiffrée** : [2026-11-27_analyse_comparative_9.md](2026-11-27_analyse_comparative_9.md) (`python outils/comparer.py 9`). Note précédente : [n°8](2026-11-26_recensement_8.md).

---

## 1. Méthode de vérification

- **Extraction** : les tableaux des cinq relevés ont été lus par script (347 lignes, dont 254 positions proposées). Les abréviations de sources (« Éco », « Logt », « p.Santé », « Charte », « Pét. »…) ont été rapportées à leur adresse.
- **Comparaison** avec les positions déjà saisies : 50 positions nouvelles, aucune valeur modifiée, 4 retraits proposés (Asselineau).
- **Vérification mot pour mot** des citations proposées : 232 sur 248 retrouvées d'emblée (les 6 autres renvoient à des vidéos), les écarts examinés un à un. Les 37 citations finalement saisies ont toutes été revérifiées dans leur source avant écriture.
- **Revérification des 208 positions déjà saisies** de ces cinq candidats (piste n°2 de la note n°8) : 199 citations retrouvées par le script, les 9 autres présentes après examen (césures des PDF : « eu rope », « opposi tion », « pro ductions »). **Aucune position existante n'a perdu sa source.**

## 2. Bilan

| Candidat | Ajouts | Écartées | Autres décisions |
|---|---:|---:|---|
| Nathalie Arthaud | 3 | 5 | changement de source d'eco6 non retenu |
| François Asselineau | 8 | — | 4 retraits proposés **non retenus** |
| Nicolas Dupont-Aignan | 15 | 6 | — |
| Florian Philippot | 7 | 5 | changement de source d'eu8/eu9 non retenu |
| Teddy Riner | — | 1 | toujours aucun programme ni site |
| Marine Le Pen (veille) | 1 | — | 3 citations actualisées (retr1, retr5, retr6) |
| **Total** | **34** | **17** | |

« À confirmer » : 232 → 255 positions (27 %). La hausse vient surtout des mesures « miroir » (R5) et des entretiens publiés sur le site de l'UPR (type `interview`).

### Positions ajoutées

- **Arthaud** : eco13 (−1, « made in France » jugé « une absurdité économique »), retr7 (1, 2 200 € minimum « y compris pour les retraités »), soli1 (1, carburant « à prix coûtant ») — toutes « à confirmer » (déduites).
- **Asselineau** : eco13/eco14 (0,5/−1, préférence nationale impossible dans l'UE), om1 et om6 (0,5, entretien outre-mer), eu10/eu11 (1/−1, « Triple libération : EU, €, OTAN »), ins13/ins14 (−1/0,5, Sénat ramené à 100 membres).
- **Dupont-Aignan** : eco11/eco12 (−1/1, IFI allégé, pas d'impôt nouveau), eco13/eco14 (« BUY French ACT »), soli4 (0,5), ecl11/ecl12 (thermiques), log6/log7 (autoroutes renationalisées), eu10/eu11 (« notre nouvelle monnaie »), ins13/ins14 (Sénat réduit à 300 membres), ins15/ins16 (−1/1, « l'esprit de la Ve République a été trahi par les partis »).
- **Philippot** : eco11 (0,5, rétablissement de l'ISF), ecl11/ecl12, eu10/eu11 (retour au franc), ins13/ins14 (suppression du Sénat, Charte point 4 — source écrite trouvée en remplacement de la vidéo proposée).
- **Le Pen** : retr8 (−1, « supprimerait les critères de pénibilité », presse).

### Positions écartées (17)

- **Renvoi dos à dos (R3)** — Arthaud eco14, agri4, agri5, eu1, eu2 : la candidate rejette à la fois libre-échange et protectionnisme (« deux politiques possibles pour la bourgeoisie »), à la fois l'intégration européenne et le retour aux frontières nationales. Hermès proposait −1 sur les deux membres de chaque paire au titre de R4 ; mais l'alternative défendue (expropriation, internationalisme) ne porte pas sur l'objet des mesures : c'est le cas du renvoi dos à dos, sans position.
- **Vidéo, transcription automatique (R6)** — Dupont-Aignan san7 ; Philippot eco13, eco14, num8 (discours d'Arras, transcription YouTube « [sic] »).
- **Source inaccessible (R6)** — Dupont-Aignan retr1/retr4 (Le Monde, réservé aux abonnés). La page « Retraites » du site du parti (« nous ne reculerons pas l'âge de la retraite ») évoque les réformes de 2010 et 2015 : elle n'a pas été retenue comme source 2027.
- **Citation introuvable** — Dupont-Aignan eco10 (« lutter contre les gaspillages… » absent du livret Économie).
- **Déduction non fondée** — Dupont-Aignan cult9 (le maintien du régime des intermittents n'est pas la création d'un régime pour les artistes-auteurs), log3 (400 000 logements par an, sans part sociale) ; Riner eco5 (« difficultés administratives et fiscales » : aucune mesure, a fortiori pas sur les impôts de production).
- **Pas de position intermédiaire explicite (R4)** — Philippot ins15/ins16 : le livret énumère trois voies pour le Frexit sans en choisir une ; 0,5/0,5 n'est admis que pour un intermédiaire affirmé.

### Propositions d'Hermès non retenues

- **Asselineau, retrait de trav1, retr5, retr6, retr7** (« liste supprimée de la page le-frexit ») : la liste figure **toujours** dans le HTML de `https://upr.fr/le-frexit` au 27/11 (« augmenter substantiellement le SMIC… », « minimum vieillesse équivalant à 950 € par mois »). Positions maintenues. De même, les nouvelles sources proposées pour imm1, ins1 et ins4 sont inutiles : les citations saisies sont toujours en ligne.
- **Changements de source** (Arthaud eco6, Philippot eu8/eu9) : les citations saisies, tirées des programmes, restent valables ; les nouvelles (éditorial du 18/11, pétition du 17/11) sont plus récentes mais n'apportent pas de changement de valeur. Non retenus pour garder la source programmatique.

### Veille du 18/11 — Le Pen et Riner

- **Réforme des retraites du RN (17/11)** : aucune source primaire publiée (ni marinelepen.com ni rassemblementnational.fr) ; tout vient de la presse. Elle confirme les positions saisies (retr1 1, retr2 et retr4 −1, retr3 0,5, retr5 1, retr6 −1). Les citations de retr1, retr5 et retr6 sont actualisées sur Public Sénat et franceinfo (Le Monde, réservé aux abonnés, écarté) ; retr8 ajoutée. Restent « à confirmer » jusqu'à publication d'un document officiel.
- **Minimum de pension (retr7)** : non trouvé, pas de position.
- **Divergences de chiffrage entre médias** (coût 18,6 Md€ ou 10,1 Md€, décote 5 % ou 2,5 %) : sans effet sur les positions, qui ne portent pas sur les montants.
- **Riner** : site `riner2027.fr` toujours inaccessible, programme « à construire » ; aucune position nouvelle.

## 3. Ce que montrent ces relevés

- **Les relevés complets valent revérification** : rejouer chaque semaine le relevé d'un candidat permet de contrôler toutes ses citations. Ici, aucune n'avait disparu — la refonte du site d'Édouard Philippe (note n°8) reste l'exception.
- **Hermès surestime les disparitions** : les 4 retraits d'Asselineau reposaient sur une lecture incomplète de la page (la liste est en bas de l'article, après le renvoi au programme). Un retrait doit être vérifié comme un ajout.
- **La règle R4 « troisième option » est mal appliquée** : Hermès l'invoque pour tout double rejet. Elle ne vaut que si l'option défendue porte sur le même objet (Le Pen : un autre impôt sur la fortune). Une contestation globale du système (Arthaud) relève de R3.
- **Les vidéos restent la principale perte** : 6 positions écartées faute de texte. La piste n°4 de la note n°8 (horodatage et transcription officielle) reste à transmettre à Hermès.
- **Couverture** : Dupont-Aignan passe à 58 % (100 positions), Philippot à 43 %. Arthaud (19 %), Asselineau (18 %) et surtout Riner (2 %) restent faibles faute de programme 2027.

## 4. Points à arbitrer par l'éditeur

1. **Arthaud, règle R3** : confirmer que le double rejet « ni libre-échange ni protectionnisme », « ni intégration européenne ni retour aux nations » ne donne pas de position (5 mesures). **Arbitré le 27/11/2026 : R3 confirmée**, aucune position saisie sur eco14, agri4, agri5, eu1 et eu2.
2. **Asselineau, entretiens publiés sur upr.fr** : type `interview` et « à confirmer » (R5) retenus pour les résumés d'entretiens rédigés par le parti. Faut-il les traiter comme le site officiel ? **Arbitré le 27/11/2026 : type `interview` conservé, « à confirmer »** (om1, om6, ins13, ins14) : un résumé d'entretien rédigé par le parti reste une parole rapportée, pas un document programmatique.
3. **Dupont-Aignan ins15/ins16** : « l'esprit de la Ve République a été trahi » suffit-il à classer le candidat pour la Ve République révisée (1) et contre une VIe (−1), « à confirmer » ? **Arbitré le 27/11/2026 : validées**, ins15 −1 et ins16 1, maintenues « à confirmer » (position déduite, R5). Tous les arbitrages de la note n°9 sont rendus.

## 5. Pistes

1. Demander à Hermès, dans la prochaine consigne, de **vérifier un retrait comme un ajout** (citation recherchée dans tout le HTML de la page) et de réserver R4 « troisième option » aux options portant sur le même objet.
2. Verser le contrôle mot pour mot dans `outils/verifier_citations.py` (pistes des notes n°7 et n°8) : les scripts de cette session l'ont encore utilisé pour 456 citations.
