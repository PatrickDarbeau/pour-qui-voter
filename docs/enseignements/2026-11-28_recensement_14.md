# Note d'enseignements n°14 — relevés du 28/11 de Retailleau et de Lisnard vérifiés et saisis

**Date** : 28/11/2026 · **Lot** : 7 (étape 5, suite) · **Périmètre** : compléments d'Hermès du 28/11/2026 pour Bruno Retailleau et David Lisnard. Ce sont les deux derniers livrables de la semaine : la file pqv est vide. Total : **1 048 positions** (+30), pack de test installé (non publié).
**Analyse chiffrée** : [2026-11-28_analyse_comparative_14.md](2026-11-28_analyse_comparative_14.md) (`python outils/comparer.py 14`). Note précédente : [n°13](2026-11-28_recensement_13.md).

---

## 1. Méthode de vérification

- **Extraction et comparaison** (39 lignes) : 37 positions nouvelles, 4 changements de valeur proposés (2 par candidat).
- **Vérification mot pour mot** : chaque citation retenue a été retrouvée dans sa source.
  - Retailleau : tout est retrouvé du premier coup.
  - Lisnard : 8 citations sont d'abord introuvables. Les pages « Questions » du site de Nouvelle Énergie ont été réécrites les 27 et 28/11, après le passage d'Hermès. Cinq citations ont été remplacées par le texte actuel de ces pages, qui dit la même chose. Les trois autres ont été écartées (§2).
- **Le Point est inaccessible**, au téléchargement automatique comme au lecteur web.
- **Source d'agri8/agri9 (Retailleau)** : Hermès proposait de la corriger. Ce n'est pas nécessaire, la citation saisie figure bien dans le livret « Produire plus ».

## 2. Bilan

| Candidat | Ajouts | Valeurs corrigées | « À confirmer » levés | Écartées |
|---|---:|---:|---:|---:|
| Bruno Retailleau | 18 | 2 | 1 | 2 |
| David Lisnard | 12 | 2 | 1 (trav3) | 5 |
| **Total** | **30** | **4** | **2** | **7** |

Le nombre de positions « à confirmer » passe de 297 à 310 (30 %). La hausse vient de deux sources :
- les mesures miroirs et les déductions sur le marché de l'électricité de Retailleau ;
- les pages « Questions » de Lisnard, qui résument ses propos à la troisième personne (R5).

### Retailleau

Hermès a trouvé un nouveau site de campagne, `avecretailleau.fr`, qui publie 133 mesures en 12 thèmes. Le programme complet n'est toujours pas publié.

- **Ajouts** :
  - déficit public sous 3 % en 2031 (eco9 1) ;
  - refus d'un impôt sur les gros patrimoines (eco12 1, entretien à L'Opinion, « à confirmer ») ;
  - marché de l'électricité, avec un prix fixé sur les coûts de production par un contrat pour différence (ecl5 et ecl6 à 0,5, ecl7 −1, ecl8 1 ; ces deux dernières sont déduites du maintien des licences de fourniture) ;
  - part des matières premières non négociable dans les prix agricoles (agri3 0,5) ;
  - suppression de l'AME (san5 1, san6 −1, « à confirmer » : on ne sait pas par quoi elle serait remplacée) ;
  - revenu d'activité avec un socle de 300 € (soli5 0,5) ;
  - uniforme généralisé au collège (edu3 0,5) ;
  - financement du privé sous contrat maintenu (edu8 1, edu7 −1, déduites) ;
  - fin des régularisations par les métiers en tension (imm4 −1, imm5 1) ;
  - regroupement familial durci (imm6 1) ;
  - soutien militaire à l'Ukraine (eu8 1 dans 20 Minutes, eu9 −1 dans le titre de BFMTV ; presse, « à confirmer »).
- **Valeurs corrigées** :
  - num4 −1 → 0,5 : Retailleau interdit expressément la reconnaissance faciale en temps réel pour la surveillance de masse, tout en gardant des usages de sécurité (num5 reste à 0,5) ;
  - imm1 0,5 → 1 : le « référendum sur la maîtrise de l'immigration » est l'un des trois actes immédiats de la FAQ.
- **« À confirmer » levé** : imm8, avec la mesure « conditionner l'accès des étrangers aux prestations sociales à cinq ans de séjour ».
- **Non levés** : imm3 (miroir), ins1 (le RIP abaissé n'est pas un RIC), ins15 (la charte n'est pas une VIe République) et eco11 (la citation porte sur les successions, pas sur la taxe Zucman).
- **Écartées** :
  - eco10 : la citation, qui parle de 197 Md€ d'économies, ne dit rien de l'investissement public ;
  - san2 : la « régulation de l'installation là où l'offre manque » vise les zones sous-dotées, à l'inverse de la mesure (R1).
- **Point de vigilance** : retr2 et retr4 reposent sur la tribune de mai (« partir un peu plus tard à la retraite »). Le projet « Retraites » du site de campagne (15/10) ne reprend pas cette idée. Positions laissées « à confirmer » jusqu'au chiffrage officiel.

### Lisnard

- **Ajouts** :
  - dégressivité des allocations chômage (trav4 0,5, « à confirmer ») ;
  - convergence des régimes de retraite public et privé, sans système par points (retr9 0,5) ;
  - suspension des CEE pour baisser le carburant « pour tous » et refus des « chèques sans provision » (soli1 0,5, soli2 −1, « à confirmer ») ;
  - Mercosur : garder l'essentiel de l'accord mais en « sortir l'élevage » (agri4 et agri5 à 0,5). Le texte actuel de la page est plus nuancé que la version lue par Hermès (« pas signable ») ;
  - opposition à l'interdiction des réseaux sociaux aux moins de 15 ans (num1 −1, compte X) ;
  - prestations aux étrangers conditionnées à cinq ans de séjour (imm8 −1) ;
  - compétences de l'UE trop étendues (eu1 −1) ;
  - hausse « incontournable » du budget de la défense, sans le chiffre de 3 % (eu6 0,5) ;
  - Ukraine : « envoyer des armes » (eu8 1, eu9 −1, propos de 2024 rapportés par la FAQ, « à confirmer »).
- **Valeurs corrigées** :
  - jus5 0,5 → 1 : « Nous construirons enfin les vingt mille places de prison » ;
  - trav3 0,5 → 1 : « déroger à la durée légale » par accord d'entreprise, dans le Livre noir (PDF du programme). Le « à confirmer » est levé.
- **Écartées** :
  - trav1 : « pas en imposant une hausse de salaire » ne nomme pas le SMIC ;
  - retr7 : un minimum vieillesse à 1 000 € correspond à peu près au niveau actuel de l'ASPA, ce n'est ni une hausse ni le SMIC net ;
  - trav5 : citation absente de la page actuelle ;
  - san7 et san8 : Le Point est inaccessible (R6).

## 3. Ce que montrent ces relevés

- **Les sites de campagne évoluent plus vite que la vérification** : les pages « Questions » de Lisnard (environ 116 pages, optimisées pour le référencement) ont été réécrites entre le passage d'Hermès et notre vérification. Une citation n'est saisie que si elle figure dans la version actuelle de la page.
- **Les pages « Questions » résument souvent les propos du candidat à la troisième personne** (« il se prononce pour… ») au lieu de les citer. Ces résumés sont traités comme des comptes rendus d'entretien et marqués « à confirmer » (R5). Quand la page contient une citation directe, c'est elle qui est retenue.
- **Positions intermédiaires** : quatre paires à 0,5 sur les deux mesures, explicites dans les sources, sont déclarées dans `PAIRES_EXAMINEES` en attendant votre validation (§4).
- **Couverture** : Retailleau atteint 74 positions (43 %) et Lisnard 67 (39 %).

## 4. Points à arbitrer par l'éditeur

1. **Paires 0,5/0,5** :
   - Retailleau **ecl5/ecl6** : prix de l'électricité fixé sur les coûts par un contrat pour différence, dans le respect des traités ;
   - Retailleau **soli4/soli5** : socle de 300 € versé sans activité, majoré de 250 € à partir de 15 heures ;
   - Retailleau **num4/num5** : reconnaissance faciale de masse interdite, usages de sécurité ciblés ;
   - Lisnard **agri4/agri5** : garder l'accord avec le Mercosur, sauf pour l'élevage.

   Validez-vous ces quatre paires ?
2. **Retailleau imm1 → 1** : le référendum annoncé par la FAQ porte sur « la maîtrise de l'immigration », mais il passe par une révision constitutionnelle plus large. Faut-il garder 1 ?

## 5. Pistes

1. Vérifier les relevés le jour même de leur livraison quand le site du candidat change vite (Lisnard).
2. Reprendre au prochain relevé de Retailleau les thèmes annoncés mais pas encore publiés sur son site : justice, sécurité, santé, culture et écologie.
