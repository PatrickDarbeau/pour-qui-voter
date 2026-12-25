"""Positions de Fabien Roussel (lot 7, étape 5) — BROUILLON à relire.

Sources (archivées le 13/11/2026) :
  - site de campagne https://www.fabienroussel2027.fr : manifeste « VIVRE ! » (sans mesures chiffrées) et page « Matériel » ;
  - plan « Jeunesse 2027-2032 » (document de campagne, 12 p.), seul programme détaillé publié par la campagne ;
  - PCF, son parti : « Cahiers thématiques des Jours heureux » (Sécurité sociale, Logement, Mobilités, Paix & défense),
    documents du parti antérieurs à la campagne → positions tirées de ces cahiers marquées « à confirmer » si elles
    ne sont pas reprises par la campagne.
Pas encore de programme présidentiel complet : couverture volontairement limitée à ce qui est écrit.
Valeurs : 1 soutient · 0.5 soutient en partie · -1 s'oppose ; mesure absente = 0 (non trouvé).
"""
SITE = "https://www.fabienroussel2027.fr"
MAT = SITE + "/materiel"
NB = "https://assets.nationbuilder.com/pcf/pages/"
PJ = NB + "44609/attachments/original/1791282014/Plan_Jeunesse_2027-2032.pdf"
SECU = NB + "36196/attachments/original/1766073347/document_-_cahier_se%CC%81cu_v2.pdf"
LOG = NB + "36197/attachments/original/1766073372/document_-_cahier_logement_ppp.pdf"
MOB = NB + "36198/attachments/original/1766073432/document_-_cahier_mobilite_ppp.pdf"
PAIX = NB + "41211/attachments/original/1779954906/document_cahier_paix_ppp_stc.pdf"

P = {
    # Plan Jeunesse 2027-2032 (campagne)
    "edu1": (1, PJ, "Les classes compteront 2 à 4 élèves de moins, soit 18 à 19 élèves au primaire", False),
    "edu2": (0.5, PJ, "Ces recrutements s'accompagneront de la fin du gel du point d'indice, ainsi que d'une hausse des salaires", True),
    "edu4": (1, PJ, "Parcoursup et MonMaster seront supprimés et la sélection à l'entrée de l'université prendra fin", False),
    "edu5": (-1, PJ, "Parcoursup et MonMaster seront supprimés et la sélection à l'entrée de l'université prendra fin", False),
    "eu6": (-1, PJ, "3,5 Md€ passent du budget de la défense à celui de l'école", True),
    # Site de campagne
    "eco7": (1, SITE, "Des centaines de milliards d'argent public […] sont donnés sans contrepartie aux grandes entreprises", True),
    "soli1": (1, MAT, "Affiche Blocage des prix", True),
    "ecl7": (0.5, MAT, "Affiche L'énergie est notre avenir, nationalisons-la", True),
    # Cahier « Sécurité sociale » (PCF)
    "retr3": (1, SECU, "La retraite à 60 ans, un impératif !", False),
    "retr1": (1, SECU, "La retraite à 60 ans, un impératif !", True),
    "retr2": (-1, SECU, "La retraite à 60 ans, un impératif !", True),
    "retr4": (-1, SECU, "La retraite à 60 ans, un impératif !", True),
    "retr5": (-1, SECU, "La capitalisation « système cannibale »", False),
    "retr6": (1, SECU, "Développer les cotisations sociales, contre la fiscalisation", True),
    "retr8": (0.5, SECU, "Les carrières longues et la pénibilité doivent être pris en compte pour l'âge de départ", True),
    "san4": (0.5, SECU, "Le 100 % passe par le développement des services publics", True),
    # Cahier « Logement » (PCF)
    "log1": (1, LOG, "Généraliser l'encadrement des loyers", False),
    "log2": (-1, LOG, "Généraliser l'encadrement des loyers", True),
    "log3": (1, LOG, "Créer 200 000 nouveaux logements sociaux par an", False),
    "log4": (-1, LOG, "Nous voulons renforcer cette loi SRU : en élevant les critères à 30 % de logements sociaux", False),
    "log5": (1, LOG, "En durcissant les sanctions à l'encontre des maires qui ne souhaitent pas construire", False),
    # Cahier « Mobilités » (PCF)
    "log6": (1, MOB, "Nous rappelons dans ce cadre notre volonté de nationaliser les autoroutes", False),
    "log7": (-1, MOB, "Notre volonté de nationaliser les autoroutes, dont la privatisation a constitué un scandaleux hold-up", True),
    "log9": (0.5, MOB, "Faire baisser de 30 % les billets de train, tendre vers la gratuité des TER et des transports en commun", False),
    "ecl4": (1, MOB, "L'absence de taxation sur le kérosène, aberration économique et écologique", False),
    # Cahier « Paix & défense nationale » (PCF)
    "eu4": (0.5, PAIX, "La réintégration de la France dans le commandement intégré de l'OTAN en 2007 [citée parmi les reculs]", True),
    "eu9": (0.5, PAIX, "Nous dénonçons le refus de l'UE et de la France de prendre la moindre initiative de paix", True),
}


# --- Actualisation du 15/11/2026 -------------------------------------------------------------------------
# Relevé d'Hermès : docs/hermes/rapports/2026-11-15_positions-roussel.md (mode « complément »).
# Citations vérifiées mot pour mot dans la source par Claude le 26/11/2026 ; date de la source : 2026-11-15.
# Tuple : (valeur, URL, citation, à confirmer, type de source, date). Remplace l'entrée précédente s'il y en a une.
P.update({
    # Positions nouvelles
    'eco11': (1, 'https://www.pcf.fr/arrachons_des_victoires_2025', "faire gagner la baisse de la CSG, le retour de l'ISF, la taxe Zucman", False, 'site_officiel', '2026-11-15'),
    'eco12': (-1, 'https://www.franceinfo.fr/economie/budget/taxe-zucman-bernard-arnault-est-un-extreme-financier-c-est-le-champion-de-l-optimisation-fiscale-denonce-fabien-roussel_7505566.html', "Cette taxe c'est une bonne proposition que nous soutenons", True, 'presse', '2026-11-15'),
    'eco13': (0.5, 'https://www.humanite.fr/politique/fabien-roussel/presidentielle-2027-au-salon-du-made-in-france-fabien-roussel-veut-booster-lemploi-et-lindustrie-par-la-commande-publique', "Fabien Roussel veut booster l'emploi et l'industrie par la commande publique", True, 'presse', '2026-11-15'),
    'ecl11': (0.5, 'https://assets.nationbuilder.com/pcf/pages/36198/attachments/original/1766073432/document_-_cahier_mobilite_ppp.pdf', "Le développement de l'électrique ne doit ni se faire à marche forcée ni mettre de côté la production de modèles thermiques", True, 'programme_pdf', '2026-11-15'),
    'ecl12': (-1, 'https://assets.nationbuilder.com/pcf/pages/36198/attachments/original/1766073432/document_-_cahier_mobilite_ppp.pdf', 'la production de voitures thermiques peu polluantes doit être développée, à travers un score environnemental renforcé', True, 'programme_pdf', '2026-11-15'),
    'eu11': (1, 'https://assets.nationbuilder.com/pcf/pages/41211/attachments/original/1779954906/document_cahier_paix_ppp_stc.pdf', "la création d'un Fonds européen pour le co-développement avec le Sud, à partir d'une création monétaire en euros", True, 'programme_pdf', '2026-11-15'),
    'ins15': (1, 'https://po.pcf.fr/wp-content/uploads/sites/40/2026/04/base_commune.pdf', "Il est temps d'ouvrir le chantier d'une nouvelle République. Rompre avec le présidentialisme signifie refonder l'État", False, 'programme_pdf', '2026-11-15'),
    'ins16': (-1, 'https://po.pcf.fr/wp-content/uploads/sites/40/2026/04/base_commune.pdf', "La Ve République s'est progressivement enfermée dans un présidentialisme qui marginalise le Parlement", False, 'programme_pdf', '2026-11-15'),
    'eco1': (1, 'https://www.pcf.fr/arrachons_des_victoires_2025', "le retour de l'ISF", False, 'site_officiel', '2026-11-15'),
    'eco2': (-1, 'https://www.pcf.fr/arrachons_des_victoires_2025', "le retour de l'ISF", True, 'site_officiel', '2026-11-15'),
    'ecl3': (0.5, 'https://assets.nationbuilder.com/pcf/pages/36198/attachments/original/1766073432/document_-_cahier_mobilite_ppp.pdf', "Il faut réduire l'usage de l'avion pour celles et ceux qui sont amenés à beaucoup le prendre", True, 'programme_pdf', '2026-11-15'),
    'soli9': (1, 'https://assets.nationbuilder.com/pcf/pages/36196/attachments/original/1766073347/document_-_cahier_se%CC%81cu_v2.pdf', "Le PCF demande depuis longtemps le versement d'une allocation familiale dès le 1er enfant", False, 'programme_pdf', '2026-11-15'),
    'retr7': (1, 'https://assets.nationbuilder.com/pcf/pages/36196/attachments/original/1766073347/document_-_cahier_se%CC%81cu_v2.pdf', 'Aucune pension inférieure au SMIC', False, 'programme_pdf', '2026-11-15'),
    'retr9': (-1, 'https://assets.nationbuilder.com/pcf/pages/36196/attachments/original/1766073347/document_-_cahier_se%CC%81cu_v2.pdf', 'Nous sommes opposés à toute évolution vers la capitalisation et la retraite à points', False, 'programme_pdf', '2026-11-15'),
    'san9': (1, 'https://www.pcf.fr/arrachons_des_victoires_2025', 'la fin des franchises médicales', False, 'site_officiel', '2026-11-15'),
    'sec2': (0.5, 'https://po.pcf.fr/wp-content/uploads/sites/40/2026/04/base_commune.pdf', 'une institution indépendante doit permettre les recours contre tout abus', False, 'programme_pdf', '2026-11-15'),
    'sec4': (-1, 'https://www.fabienroussel2027.fr/non_la_loi_de_presomption_de_legitime_defense', 'Non à la loi de présomption de légitime défense', False, 'site_officiel', '2026-11-15'),
    'sec5': (1, 'https://www.fabienroussel2027.fr/non_la_loi_de_presomption_de_legitime_defense', 'Non à la loi de présomption de légitime défense', True, 'site_officiel', '2026-11-15'),
    'eu1': (-1, 'https://po.pcf.fr/wp-content/uploads/sites/40/2026/04/base_commune.pdf', "Les institutions européennes s'engagent dans une nouvelle étape de fédéralisation au détriment de la souveraineté des peuples", True, 'programme_pdf', '2026-11-15'),
    'eu2': (0.5, 'https://po.pcf.fr/wp-content/uploads/sites/40/2026/04/base_commune.pdf', "la remise en cause des traités européens et de la logique capitaliste de la construction de l'UE", True, 'programme_pdf', '2026-11-15'),
    'eu5': (-1, 'https://po.pcf.fr/wp-content/uploads/sites/40/2026/04/base_commune.pdf', "la sortie immédiate de l'OTAN, première étape vers sa dissolution", True, 'programme_pdf', '2026-11-15'),
    'ins1': (1, 'https://po.pcf.fr/wp-content/uploads/sites/40/2026/04/base_commune.pdf', "référendum d'initiative citoyenne encadré et droit de pétition effectif", False, 'programme_pdf', '2026-11-15'),
    'ins2': (1, 'https://po.pcf.fr/wp-content/uploads/sites/40/2026/04/base_commune.pdf', "L'instauration d'une proportionnelle réelle, assurant à tous les courants une représentation correspondant à leur influence électorale", False, 'programme_pdf', '2026-11-15'),
    # Corrections de valeur
    'eu4': (1, 'https://assets.nationbuilder.com/pcf/pages/41211/attachments/original/1779954906/document_cahier_paix_ppp_stc.pdf', "la sortie du commandement intégré de l'OTAN et la dénonciation de l'article 5", False, 'programme_pdf', '2026-11-15'),
    'san4': (1, 'https://assets.nationbuilder.com/pcf/pages/36196/attachments/original/1766073347/document_-_cahier_se%CC%81cu_v2.pdf', 'la prise en charge à 100% des dépenses de santé par la Sécurité Sociale', False, 'programme_pdf', '2026-11-15'),
    # « À confirmer » levé : source officielle trouvée
    'ecl7': (0.5, 'https://www.fabienroussel2027.fr/affiche_l_energie_est_notre_avenir_nationalisons_la', "L'énergie est notre avenir, nationalisons-la", False, 'site_officiel', '2026-11-15'),
    'eco7': (1, 'https://assets.nationbuilder.com/pcf/pages/36196/attachments/original/1766073347/document_-_cahier_se%CC%81cu_v2.pdf', "conditionner ces aides à des conditions précises effectives de création d'emplois et de développement des territoires", False, 'programme_pdf', '2026-11-15'),
    'eu6': (-1, 'https://assets.nationbuilder.com/pcf/pages/44609/attachments/original/1791282014/Plan_Jeunesse_2027-2032.pdf', "3,5 Md€ passent du budget de la défense à celui de l'école", False, 'programme_pdf', '2026-11-15'),
    'edu2': (0.5, 'https://assets.nationbuilder.com/pcf/pages/44609/attachments/original/1791282014/Plan_Jeunesse_2027-2032.pdf', "dégel du point d'indice, rattrapage salariale et revalorisation des grilles tout au long de leur carrière", False, 'programme_pdf', '2026-11-15'),
    'retr1': (1, 'https://assets.nationbuilder.com/pcf/pages/36196/attachments/original/1766073347/document_-_cahier_se%CC%81cu_v2.pdf', 'nous sommes pour la retraite de droit à 60 ans', False, 'programme_pdf', '2026-11-15'),
    'retr4': (-1, 'https://assets.nationbuilder.com/pcf/pages/36196/attachments/original/1766073347/document_-_cahier_se%CC%81cu_v2.pdf', "l'exigence d'abrogation de la réforme des retraites ne faiblit pas", False, 'programme_pdf', '2026-11-15'),
    'retr6': (1, 'https://assets.nationbuilder.com/pcf/pages/36196/attachments/original/1766073347/document_-_cahier_se%CC%81cu_v2.pdf', 'Développer les cotisations sociales, contre la fiscalisation', False, 'programme_pdf', '2026-11-15'),
    'retr8': (0.5, 'https://assets.nationbuilder.com/pcf/pages/36196/attachments/original/1766073347/document_-_cahier_se%CC%81cu_v2.pdf', 'Reconnaissance de la pénibilité et des longues carrières pour des départs à la retraite anticipés', False, 'programme_pdf', '2026-11-15'),
    'soli1': (1, 'https://www.fabienroussel2027.fr/affiche_blocage_des_prix', 'Blocage des prix', False, 'site_officiel', '2026-11-15'),
})

# --- Relevé du 28/11/2026 (complément) ---
P.update({
    # Positions nouvelles
    'eco6': (0.5, 'https://assets.nationbuilder.com/pcf/pages/45896/attachments/original/1795092820/document_1109_CommunisteS.pdf', 'Les salariés et leurs élus doivent pouvoir vérifier à quoi ces aides ont servi', True, 'programme_pdf', '2026-11-28'),
    'trav1': (1, 'https://www.bfmtv.com/politique/elections/presidentielle/video-nous-demandons-de-porter-le-smic-a-2-200-euros-brut-declare-fabien-roussel-candidat-pcf-a-la-presidentielle_VN-202611070513.html', 'Nous demandons de porter le SMIC à 2.200 euros brut', True, 'presse', '2026-11-07'),
    'trav6': (1, 'https://www.bfmtv.com/politique/elections/presidentielle/video-il-faut-un-coup-de-pouce-sur-le-smic-mais-en-meme-temps-une-indexation-des-salaires-declare-fabien-roussel-candidat-pcf-a-la-presidentielle_VN-202611070519.html', 'Il faut un coup de pouce sur le SMIC mais en même temps une indexation des salaires', True, 'presse', '2026-11-07'),
    'agri4': (1, 'https://assets.nationbuilder.com/pcf/pages/36789/attachments/original/1768386321/document_-_tract_Mercosur.pdf', "l'abandon de l'accord UE-Mercosur tel qu'il est proposé", False, 'programme_pdf', '2026-11-28'),
    'agri5': (-1, 'https://assets.nationbuilder.com/pcf/pages/36789/attachments/original/1768386321/document_-_tract_Mercosur.pdf', "NON À L'ACCORD UE-MERCOSUR", True, 'programme_pdf', '2026-11-28'),
    'sec1': (1, 'https://www.franceinfo.fr/elections/presidentielle/presidentielle-fabien-roussel-propose-la-mise-en-place-de-60-000-policiers-gendarmes-et-douaniers-de-proximite_8279156.html', '60 000 postes de "policiers, gendarmes et douaniers" de proximité', True, 'presse', '2026-11-12'),
    'sec7': (1, 'https://www.franceinfo.fr/elections/presidentielle/presidentielle-fabien-roussel-propose-la-mise-en-place-de-60-000-policiers-gendarmes-et-douaniers-de-proximite_8279156.html', '60 000 postes de "policiers, gendarmes et douaniers" de proximité', True, 'presse', '2026-11-12'),
})

# --- Relevé du 19/12/2026 (complément, vérifié le 25/12/2026, citations retrouvées mot pour mot) ---
# Site de campagne restructuré : page « Nos propositions » (20 mesures) ; trois anciennes adresses (soli1, ecl7,
# sec4/sec5) ont disparu et sont remplacées. ecl1 et ecl6 : miroirs de ecl2 et ecl5.
FR = "https://www.fabienroussel2027.fr/"
NP = FR + "pages/1rwsiNi7SAI0XvTGq0MO4N/nos-propositions"
ELEC = FR + "pages/6xDKxBBXCBTEznQxPJm2CE/diminution-de-30-des-prix-du-gaz-et-de-l-electricite"
NUC = FR + "pages/3TcFZTwh09md7Y2CNQEMj2/doublement-de-la-production-d-electricite-decarbonee-d-ici-2050"
PME = FR + "resources/ZXolDQ2YjnR1AjXONvShY/files/jONNyuDLMuFcElm6UtCRR"
O = 'site_officiel'
P.update({
    # Positions nouvelles
    'eco14': (-1, PME, "Garantir 60% de la commande publique aux entreprises françaises", True, 'programme_pdf', '2026-12-25'),
    'san1': (1, NP, "un vaste plan de développement de l'hôpital public, avec l'ouverture de 100 000 emplois", False, O, '2026-11-30'),
    'soli3': (0.5, ELEC, "afin que la France fixe ses prix selon ses propres coûts de production, et de baisser la TVA sur l'énergie", False, O, '2026-11-20'),
    'soli8': (0.5, FR + "posts?page=4", "L'État doit intervenir pour réguler les marges, notamment de la grande distribution", True, O, '2026-11-29'),
    'cult3': (1, FR + "pages/XRvM6DhVKLRek6jmxHS0n/defendre-l-audiovisuel-public-sanctuariser-les-budgets-et-l-independance-des-medias-publics", "Il réclame pour France Télévisions et Radio France un financement plus important et garanti dans la durée", False, O, '2026-11-20'),
    'ecl1': (-1, NUC, "Le nucléaire public en serait un pilier, avec la construction de 20 EPR2 et de 12 petits réacteurs d'ici 2050", True, O, '2026-11-20'),
    'ecl2': (1, NUC, "Le nucléaire public en serait un pilier, avec la construction de 20 EPR2 et de 12 petits réacteurs d'ici 2050", False, O, '2026-11-20'),
    'ecl5': (1, ELEC, "il propose de sortir de ce marché, qu'il juge spéculatif, afin que la France fixe ses prix selon ses propres coûts de production", False, O, '2026-11-20'),
    'ecl6': (-1, ELEC, "il propose de sortir de ce marché, qu'il juge spéculatif, afin que la France fixe ses prix selon ses propres coûts de production", True, O, '2026-11-20'),
    'ecl10': (1, "https://pcf21.fr?p=606", "Les énergies renouvelables seraient multipliées par cinq", True, O, '2026-12-14'),
    'imm4': (1, "https://www.pcf.fr/resources/4MgWJ13g2bvBKAJgFcyaEv/files/3WUYHrS7cjJV6C41HDIaAs", "la régularisation des travailleuses et travailleurs sans papiers comme des familles dont les enfants sont scolarisés sur le sol français", False, 'programme_pdf', '2026-12-16'),
    # Valeur corrigée (part chiffrée)
    'eco13': (1, PME, "Garantir 60% de la commande publique aux entreprises françaises", False, 'programme_pdf', '2026-12-25'),
    # « À confirmer » levés (sources du candidat ou du parti)
    'trav1': (1, NP, "Porter le SMIC à 2 200€ brut, contre 1 867€", False, O, '2026-11-30'),
    'trav6': (1, NP, "les salaires augmenteraient automatiquement au rythme de la hausse des prix", False, O, '2026-11-30'),
    'retr2': (-1, NP, "le retour de la retraite à 60 ans à taux plein", False, O, '2026-11-30'),
    'sec7': (1, NP, "Fabien Roussel propose de la rétablir avec des recrutements de policiers, gendarmes et douaniers de proximité", False, O, '2026-11-30'),
    'eu5': (-1, NP, "Il propose donc que la France sorte de l'OTAN", False, O, '2026-11-30'),
    'sec5': (1, "https://www.pcf.fr/posts/7IiU6gSXFw8Kz9hHwwHDnE/presomption-de-legitime-defense-une-remise-en-cause-dangereuse-de-l-etat-de-droit", "l'autorité judiciaire, seule garante d'une appréciation indépendante et impartiale des faits", False, O, '2026-07-08'),
    # Adresses disparues, remplacées (valeurs inchangées)
    'sec4': (-1, "https://www.pcf.fr/presomption_de_legitime_defense_une_dangereuse_regression_pour_letat_de_droit", "condamne fermement l'adoption définitive, ce vendredi 20 novembre, de la loi instaurant une présomption d'usage légal des armes", False, O, '2026-11-21'),
    'soli1': (1, NP, "Fabien Roussel a proposé de plafonner le prix du gazole et du sans-plomb à 1,60€ le litre", False, O, '2026-11-30'),
    'ecl7': (0.5, NP, "Aux côtés d'EDF et d'Engie, elle aussi nationalisée, TotalEnergies formerait un grand pôle public de l'énergie", False, O, '2026-11-30'),
})

# --- Mesure san10 (100 % Sécu) ajoutée au catalogue le 25/12/2026 ---
# 0,5 : remboursement à 100 % demandé, mais l'intégration des mutuelles n'est pas mentionnée.
P['san10'] = (0.5, NP, "Fabien Roussel propose de réformer la Sécurité sociale pour qu'elle prenne en charge 100% des soins prescrits", False, O, '2026-11-30')
# Contrepoint san11 (partage Sécurité sociale / complémentaires), ajouté le 25/12/2026
P['san11'] = (-1, "https://assets.nationbuilder.com/pcf/pages/36196/attachments/original/1766073347/document_-_cahier_se%CC%81cu_v2.pdf", "Il est temps de mettre fin à la dualité du remboursement des soins, non solidaire, source d'inégalités sociales", False, 'programme_pdf', '2025-12-18')

# --- Mesures san7/san8 et sec4/sec5 reformulées le 25/12/2026 (lois promulguées) ---
# sec5 retirée : opposition à la loi (sec4), mais aucune source ne parle de l'abroger.
P.pop('sec5')
