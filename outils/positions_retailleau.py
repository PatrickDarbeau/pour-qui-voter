"""Positions de Bruno Retailleau (lot 7, étape 5) — BROUILLON à relire.

Source : propositions des Républicains, dont il est le président et le candidat désigné
(https://republicains.fr/nos-propositions/ et 8 documents PDF de décembre 2025 à septembre 2026, archivés le 12/11/2026).
Attention : ce sont des propositions du parti ; la brochure « Le travail gagnant » est préfacée par le candidat.
Complété le 12/11/2026 par ses tribunes et entretiens publiés sur le site de LR (rubrique du candidat).
Thèmes encore peu couverts : sécurité, santé (hors fin de vie), outre-mer, culture, numérique.
Valeurs : 1 soutient · 0.5 soutient en partie · -1 s'oppose ; mesure absente = 0 (non trouvé).
"""
U = "https://republicains.fr/wp-content/uploads/"
PROP = "https://republicains.fr/nos-propositions/"
TRAVAIL = U + "2026/01/51705_LesRepublicains_Brochures_A5-40P_DEF.pdf"
PRODUIRE = U + "2026/02/LR_Produire_Plus_LIVRET.pdf"
AGRI = U + "2026/03/LR_Agriculture.pdf"
ELEC = U + "2026/05/LR_Electricite_vFF070626.pdf"
LOGEMENT = U + "2026/05/LR_Logement.pdf"
IA = U + "2026/07/LR_IA.pdf"
ECOLE = U + "2026/09/LR_Ecole_vF.pdf"
A = "https://republicains.fr/actualites/"
TRIB_TRAVAIL = A + "2026/05/02/priorite-travail-france-35h-salaires-retraites/"
ENT_CONSTIT = A + "2026/09/02/en-france-la-seule-cour-supreme-cest-le-peuple-je-lui-donnerai-le-dernier-mot/"
ENT_SCHENGEN = A + "2026/08/02/lespace-schengen-doit-etre-reserve-aux-europeens/"
ENT_JUSTICE = A + "2026/06/06/il-faut-creer-une-cour-disciplinaire-de-la-magistrature/"
VIDEO_FIN_VIE = A + "2026/07/15/une-grande-nation-ne-repond-pas-a-la-souffrance-par-la-mort/"

P = {
    "eco5": (1, PRODUIRE, "Cotisation sur la valeur ajoutée des entreprises (CVAE) : suppression définitive", False),
    "trav2": (-1, TRIB_TRAVAIL, "Instaurer la Priorité Travail, c'est sortir des 35 heures par le haut", False),
    "trav3": (1, TRIB_TRAVAIL, "Que l'organisation du temps de travail soit laissée à la négociation collective […] en arrêtant de se référer à une durée hebdomadaire de 35 heures", False),
    "trav4": (1, TRAVAIL, "Elle réduit la durée maximale d'indemnisation, adapte les droits en fonction de la conjoncture", False),
    "trav5": (-1, TRAVAIL, "Réformer l'assurance chômage, en resserrant les conditions d'indemnisation", False),
    "trav8": (1, TRAVAIL, "Au-delà [de 1 623 heures], les heures travaillées sont exonérées de cotisations sociales, salariales comme patronales", False),
    "retr5": (1, PRODUIRE, "Notre proposition de créer un étage de retraite par capitalisation pour tous", False),
    "retr6": (-1, PRODUIRE, "Créer un étage de retraite par capitalisation pour tous", False),
    "soli4": (0.5, TRAVAIL, "Si elle s'investit dans une formation ou une recherche active d'emploi, justifiant d'au moins quinze heures d'activité hebdomadaires, son RIA est complété", True),
    "edu2": (0.5, ECOLE, "135 euros nets de plus par mois en début de carrière, jusqu'à 300 euros en milieu", False),
    "edu4": (-1, ECOLE, "Rétablir l'évaluation qui dit la vérité et la sélection au mérite", True),
    "edu5": (1, ECOLE, "Rétablir l'évaluation qui dit la vérité et la sélection au mérite", True),
    "ecl1": (-1, PROP, "Inscrire le parc nucléaire dans une trajectoire « 80 ans »", False),
    "ecl2": (1, ELEC, "Nous confirmerons la commande de huit EPR2 supplémentaires dès les deux premières années du mandat", False),
    "ecl9": (0.5, PRODUIRE, "Nous mettrons fin aux soutiens publics aux nouvelles capacités solaires et éoliennes et reporterons les projets déjà autorisés", False),
    "ecl10": (-1, PRODUIRE, "Nous mettrons fin aux soutiens publics aux nouvelles capacités solaires et éoliennes", False),
    "agri1": (-1, AGRI, "Même marché, même règles : interdiction des sur-transpositions", True),
    "agri2": (1, AGRI, "Aligner nos règles sur l'Europe, pas au-delà", False),
    "agri4": (0.5, PRODUIRE, "La France portera au niveau européen l'imposition systématique de clauses de réciprocité dans tous les accords commerciaux", True),
    "agri8": (1, PRODUIRE, "Déclaration des retenues d'eau agricoles comme étant d'Intérêt général majeur", False),
    "agri9": (-1, PRODUIRE, "Déclaration des retenues d'eau agricoles comme étant d'Intérêt général majeur", False),
    "log1": (-1, LOGEMENT, "Nous supprimerons l'encadrement des loyers", False),
    "log2": (1, LOGEMENT, "Nous supprimerons l'encadrement des loyers", False),
    "log4": (0.5, LOGEMENT, "Les quotas aveugles de la loi SRU, imposés depuis Paris, laisseront place à des contrats fondés sur les besoins réels des territoires", False),
    "log5": (-1, LOGEMENT, "Les quotas aveugles de la loi SRU […] laisseront place à des contrats", False),
    "num4": (-1, IA, "Refuser a priori ces technologies quand nos voisins les utilisent, c'est a[ccepter un retard]", True),
    "num5": (0.5, IA, "Garanties […] interdiction de la reconnaissance faciale en temps réel dans l'espace public à des fins de surveillance de masse", True),
    "num9": (1, IA, "Héberger les données sensibles (État, santé, secteurs vitaux) en Europe, à la norme SecNumCloud", False),
    # --- Tribunes et entretiens du candidat (site de LR)
    "retr1": (-1, TRIB_TRAVAIL, "Nous ne ferons pas l'économie de partir un peu plus tard à la retraite", False),
    "retr2": (0.5, TRIB_TRAVAIL, "Nous ne ferons pas l'économie de partir un peu plus tard à la retraite, en prenant en compte […] la pénibilité", True),
    "retr3": (-1, TRIB_TRAVAIL, "Nous ne ferons pas l'économie de partir un peu plus tard à la retraite", False),
    "retr4": (-1, TRIB_TRAVAIL, "Nous ne ferons pas l'économie de partir un peu plus tard à la retraite", True),
    "retr8": (0.5, TRIB_TRAVAIL, "En prenant en compte, évidemment, la pénibilité des métiers", False),
    "soli9": (1, TRIB_TRAVAIL, "Un revenu familial, pour aider toutes les familles : 240 euros pour chaque enfant, quel que soit le niveau de revenus des parents", False),
    "imm7": (0.5, TRIB_TRAVAIL, "Pour en bénéficier, les nouveaux venus devront justifier de cinq ans d'activité", True),
    "imm8": (-1, ENT_CONSTIT, "La fin des aides sociales automatiques pour les étrangers […] serait appliquée aujourd'hui", True),
    "imm1": (0.5, ENT_CONSTIT, "Le peuple français doit pouvoir décider, par référendum, de toute question législative […] la politique migratoire", True),
    "ins1": (0.5, ENT_CONSTIT, "Alléger les contraintes nécessaires à l'organisation d'un référendum d'initiative partagée : plutôt que 5 millions de signatures, il en faudrait moitié moins", True),
    "eu1": (-1, ENT_SCHENGEN, "Je ne suis pas du tout fédéraliste", False),
    "eu2": (1, ENT_CONSTIT, "Remettre le droit de l'UE à sa juste place : au-dessus des lois […] mais en dessous de notre Constitution", False),
    "eu3": (-1, ENT_CONSTIT, "Sinon, c'est un Frexit juridique, que je ne souhaite pas", False),
    "jus6": (0.5, ENT_JUSTICE, "Le Conseil constitutionnel a censuré un texte pourtant timide sur le durcissement de la justice des mineurs", True),
    "jus7": (-1, ENT_JUSTICE, "Le Conseil constitutionnel a censuré un texte pourtant timide sur le durcissement de la justice des mineurs", True),
    "san7": (-1, VIDEO_FIN_VIE, "Une grande nation ne répond pas à la souffrance par la mort", False),
}


# --- Actualisation du 15/11/2026 -------------------------------------------------------------------------
# Relevé d'Hermès : docs/hermes/rapports/2026-11-15_positions-retailleau.md (mode « complément »).
# Citations vérifiées mot pour mot dans la source par Claude le 26/11/2026 ; date de la source : 2026-11-15.
# Tuple : (valeur, URL, citation, à confirmer, type de source, date). Remplace l'entrée précédente s'il y en a une.
P.update({
    # Positions nouvelles
    'eco11': (-1, 'https://www.publicsenat.fr/actualites/economie/50-nuances-de-taxe-zucman-quelles-autres-options-sont-sur-la-table-pour-taxer-les-ultra-riches', 'Gérard Larcher et Bruno Retailleau se sont tous les deux prononcés contre la taxe Zucman', True, 'presse', '2026-11-15'),
    'eco13': (0.5, 'https://republicains.fr/wp-content/uploads/2026/02/LR_Produire_Plus_LIVRET.pdf', "la commande publique sera plus mobilisée comme levier industriel, en s'appuyant sur des critères mieux adaptés", False, 'programme_pdf', '2026-11-15'),
    'eco14': (1, 'https://republicains.fr/wp-content/uploads/2026/02/LR_Produire_Plus_LIVRET.pdf', 'tout en restant compatibles avec le droit européen. Nous ferons ce que font nos voisins, ni plus ni moins', False, 'programme_pdf', '2026-11-15'),
    'sec10': (-1, 'https://www.publicsenat.fr/actualites/societe/bruno-retailleau-veut-sen-prendre-aux-consommateurs-de-stupefiants-effets-dannonce-ou-politique-penale-ambitieuse', "Il n'y a pas d'offre quand il n'y a pas de demande. Il faut sortir de cette consommation dite récréative", True, 'presse', '2026-11-15'),
    'sec11': (1, 'https://www.publicsenat.fr/actualites/societe/bruno-retailleau-veut-sen-prendre-aux-consommateurs-de-stupefiants-effets-dannonce-ou-politique-penale-ambitieuse', "Je veux vous dire qu'au bout d'un joint, au bout d'un rail de coke, il y a des trafiquants, des proxénètes, des criminels", True, 'presse', '2026-11-15'),
    'ins15': (-1, 'https://republicains.fr/actualites/2026/09/02/en-france-la-seule-cour-supreme-cest-le-peuple-je-lui-donnerai-le-dernier-mot/', 'restaurer le régime fondé par le général de Gaulle, qui a été profondément dénaturé', True, 'site_officiel', '2026-11-15'),
    'ins16': (1, 'https://republicains.fr/actualites/2026/09/02/en-france-la-seule-cour-supreme-cest-le-peuple-je-lui-donnerai-le-dernier-mot/', "Les institutions de la Ve République sont bonnes, c'est leur dévoiement qui a conduit à cette situation", False, 'site_officiel', '2026-11-15'),
    'sec9': (1, 'https://www.publicsenat.fr/actualites/societe/bruno-retailleau-veut-sen-prendre-aux-consommateurs-de-stupefiants-effets-dannonce-ou-politique-penale-ambitieuse', 'Il faut que chacun soit responsabilisé', True, 'presse', '2026-11-15'),
    'jus1': (1, 'https://republicains.fr/actualites/2026/09/02/en-france-la-seule-cour-supreme-cest-le-peuple-je-lui-donnerai-le-dernier-mot/', "si aujourd'hui les peines minimales existent, leur application dépend du juge. Je veux qu'elles soient désormais obligatoires", False, 'site_officiel', '2026-11-15'),
    'imm2': (1, 'https://republicains.fr/actualites/2026/09/02/en-france-la-seule-cour-supreme-cest-le-peuple-je-lui-donnerai-le-dernier-mot/', "abolir le droit du sol et revenir à l'assimilation pour qu'il n'y ait plus de naturalisations automatiques", False, 'site_officiel', '2026-11-15'),
    'imm3': (-1, 'https://republicains.fr/actualites/2026/09/02/en-france-la-seule-cour-supreme-cest-le-peuple-je-lui-donnerai-le-dernier-mot/', 'abolir le droit du sol', True, 'site_officiel', '2026-11-15'),
    'imm9': (1, 'https://republicains.fr/actualites/2026/09/02/en-france-la-seule-cour-supreme-cest-le-peuple-je-lui-donnerai-le-dernier-mot/', "Expulser tous ceux qui n'ont rien à faire en France", False, 'site_officiel', '2026-11-15'),
    # « À confirmer » levé : source officielle trouvée
    'agri1': (-1, 'https://republicains.fr/wp-content/uploads/2026/03/LR_Agriculture.pdf', "interdictions de principe et d'objectifs arbitraires", False, 'programme_pdf', '2026-11-15'),
    'agri4': (0.5, 'https://republicains.fr/wp-content/uploads/2026/02/LR_Produire_Plus_LIVRET.pdf', "l'imposition systématique de clauses de réciprocité dans tous les accords commerciaux", False, 'programme_pdf', '2026-11-15'),
    'edu4': (-1, 'https://republicains.fr/wp-content/uploads/2026/09/LR_Ecole_vF.pdf', "Parcoursup refondé en outil d'information et de sélection", False, 'programme_pdf', '2026-11-15'),
    'edu5': (1, 'https://republicains.fr/wp-content/uploads/2026/09/LR_Ecole_vF.pdf', 'Les universités seront autorisées à choisir leurs étudiants sur des critères transparents', False, 'programme_pdf', '2026-11-15'),
    'imm1': (0.5, 'https://republicains.fr/actualites/2026/09/02/en-france-la-seule-cour-supreme-cest-le-peuple-je-lui-donnerai-le-dernier-mot/', 'il y a des questions interdites aux Français : la politique pénale, la politique migratoire', False, 'site_officiel', '2026-11-15'),
    'imm7': (0.5, 'https://republicains.fr/actualites/2026/09/02/en-france-la-seule-cour-supreme-cest-le-peuple-je-lui-donnerai-le-dernier-mot/', 'la fin des aides sociales automatiques pour les étrangers', False, 'site_officiel', '2026-11-15'),
    'ins1': (0.5, 'https://republicains.fr/actualites/2026/09/02/en-france-la-seule-cour-supreme-cest-le-peuple-je-lui-donnerai-le-dernier-mot/', 'plutôt que 5 millions de signatures, il en faudrait moitié moins', False, 'site_officiel', '2026-11-15'),
    'num5': (0.5, 'https://republicains.fr/wp-content/uploads/2026/07/LR_IA.pdf', "nous autoriserons, dans un cadre légal et contrôlé, l'usage de la vision par ordinateur pour certains objectifs de sécurité", False, 'programme_pdf', '2026-11-15'),
    'soli4': (0.5, 'https://republicains.fr/wp-content/uploads/2026/01/51705_LesRepublicains_Brochures_A5-40P_DEF.pdf', "justifiant d'au moins quinze heures d'activité hebdomadaires", False, 'programme_pdf', '2026-11-15'),
})

# --- Relevé du 28/11/2026 (complément) ---
P.update({
    # Positions nouvelles (site de campagne avecretailleau.fr)
    'eco9': (1, 'https://www.avecretailleau.fr/projet/mesure/reduire-le-deficit-pour-retrouver-notre-souverainete-146-md', 'le déficit repasse sous 3 % en 2031 (2,8 %) et atteint 2,2 % en 2032', False, 'site_officiel', '2026-11-12'),
    'eco12': (1, 'https://republicains.fr/actualites/2026/08/26/je-serai-le-president-qui-baissera-les-impots-de-succession/', "Je propose exactement l'inverse : faire circuler le patrimoine vers les jeunes générations et protéger l'outil de travail", True, 'interview', '2026-08-26'),
    'ecl5': (0.5, 'https://www.avecretailleau.fr/projet/mesure/stabiliser-le-prix-de-l-electricite', 'Un prix indexé sur nos coûts de production, plus sur les marchés.', False, 'site_officiel', '2026-11-28'),
    'ecl6': (0.5, 'https://www.avecretailleau.fr/projet/mesure/stabiliser-le-prix-de-l-electricite', 'instaurer un contrat pour différence bidirectionnel entre EDF et les fournisseurs', False, 'site_officiel', '2026-11-28'),
    'ecl7': (-1, 'https://www.avecretailleau.fr/projet/mesure/stabiliser-le-prix-de-l-electricite', "les fournisseurs qui bénéficient d'un accès à la production nucléaire devront s'engager sur des durées longues", True, 'site_officiel', '2026-11-28'),
    'ecl8': (1, 'https://www.avecretailleau.fr/projet/mesure/stabiliser-le-prix-de-l-electricite', "La participation au mécanisme pourra conditionner l'obtention de la licence de fourniture", True, 'site_officiel', '2026-11-28'),
    'agri3': (0.5, 'https://www.avecretailleau.fr/projet/mesure/encadrer-les-negociations-et-controler-les-importations', 'Sanctuariser la part non négociable liée aux matières premières', False, 'site_officiel', '2026-11-28'),
    'san5': (1, 'https://www.avecretailleau.fr/projet/mesure/reduire-les-aides-sociales-accessibles-aux-etrangers', "la suppression de l'AME, le resserrement de la PUMa", True, 'site_officiel', '2026-11-12'),
    'san6': (-1, 'https://www.avecretailleau.fr/projet/mesure/reduire-les-aides-sociales-accessibles-aux-etrangers', "la suppression de l'AME, le resserrement de la PUMa", True, 'site_officiel', '2026-11-12'),
    'soli5': (0.5, 'https://www.avecretailleau.fr/projet/mesure/faire-gagner-plus-a-ceux-qui-reprennent-un-emploi', "Sans activité ni revenu : 300 euros par mois, complétés par 250 euros dès quinze heures de formation ou de recherche d'emploi", False, 'site_officiel', '2026-11-28'),
    'edu3': (0.5, 'https://www.avecretailleau.fr/projet/faq', "l'uniforme généralisé au collège", False, 'site_officiel', '2026-11-28'),
    'edu8': (1, 'https://www.avecretailleau.fr/projet/mesure/instaurer-une-veritable-gestion-des-ressources-humaines-et', 'emploie des professeurs agréés et rémunérés par la Nation', True, 'site_officiel', '2026-11-28'),
    'edu7': (-1, 'https://www.avecretailleau.fr/projet/mesure/instaurer-une-veritable-gestion-des-ressources-humaines-et', 'emploie des professeurs agréés et rémunérés par la Nation', True, 'site_officiel', '2026-11-28'),
    'imm4': (-1, 'https://www.avecretailleau.fr/projet/mesure/interdire-les-regularisations-automatiques', "Supprimer l'admission exceptionnelle au séjour et le mécanisme des métiers en tension", False, 'site_officiel', '2026-11-12'),
    'imm5': (1, 'https://www.avecretailleau.fr/projet/mesure/interdire-les-regularisations-automatiques', "Ne subsistera qu'une voie exceptionnelle, très étroite, pour les victimes d'exploitation", False, 'site_officiel', '2026-11-12'),
    'imm6': (1, 'https://www.avecretailleau.fr/projet/mesure/rendre-l-immigration-familiale-exceptionnelle', 'Porter la présence requise à deux ans avant de faire venir sa famille, relever les ressources exigées', False, 'site_officiel', '2026-11-12'),
    'eu8': (1, 'https://www.20minutes.fr/diaporama/diaporama-4264443-images-guerre-ukraine-aider-aider-kiev-pensent-candidats-presidentielle-2027', "Bruno Retailleau soutient l'aide militaire française pour l'Ukraine", True, 'presse', '2026-11-28'),
    'eu9': (-1, 'https://www.bfmtv.com/politique/elections/presidentielle/video-guerre-en-ukraine-quand-on-veut-la-paix-il-faut-se-preparer-militairement-explique-bruno-retailleau-candidat-lr-a-la-presidentielle-qui-maintient-l-aide-a-kiev_VN-202611030976.html', 'quand on veut la paix, il faut se préparer militairement', True, 'presse', '2026-11-03'),
    # Valeurs corrigées
    'num4': (0.5, 'https://www.avecretailleau.fr/projet/mesure/repondre-a-la-guerre-informationnelle', "interdiction expresse de la reconnaissance faciale en temps réel dans l'espace public à des fins de surveillance de masse", False, 'site_officiel', '2026-10-15'),
    'imm1': (1, 'https://www.avecretailleau.fr/projet/faq', "lancement du référendum sur la maîtrise de l'immigration", False, 'site_officiel', '2026-11-28'),
    # « À confirmer » levé (citation qui nomme la mesure)
    'imm8': (-1, 'https://www.avecretailleau.fr/projet/mesure/conditionner-les-prestations-sociales-a-cinq-ans-de-sejour', "Conditionner l'accès des étrangers aux prestations sociales à cinq ans de séjour régulier et de travail", False, 'site_officiel', '2026-11-28'),
})

# --- Relevé du 19/12/2026 (complément, vérifié le 25/12/2026, citations retrouvées mot pour mot) ---
# ecl11/ecl12 : tribune du parti cosignée par le candidat, antérieure à sa candidature et non reprise depuis,
# donc « à confirmer ». eu6 : explication de vote au Sénat (compte rendu intégral), assimilée à une interview.
TR = "https://republicains.fr/actualites/2025/07/02/rebatir-un-parc-nucleaire-et-stopper-le-financement-des-renouvelables-notre-plan-pour-lenergie/"
P.update({
    'ecl11': (1, TR, "en sortant d'un agenda qui impose une seule technologie pour la voiture à horizon 2035", True, 'site_officiel', '2025-07-02'),
    'ecl12': (-1, TR, "la règle même doit maintenant être entièrement remise à plat", True, 'site_officiel', '2025-07-02'),
    'eu6': (1, "https://www.senat.fr/seances/s202606/s20260602/s20260602021.html", "nous devons respecter le chiffre cible selon lequel il nous faut consacrer 3,5 % de la richesse produite à la défense", True, 'interview', '2026-06-02'),
    # Citation rétablie mot pour mot (valeur inchangée)
    'eco5': (1, "https://republicains.fr/wp-content/uploads/2026/02/LR_Produire_Plus_LIVRET.pdf", "Cotisation sur la valeur ajoutée des entreprises (CVAE, 4,3 milliards d'euros) : suppression définitive", False),
})

# --- Mesures san7/san8 et sec4/sec5 reformulées le 25/12/2026 (lois promulguées) ---
P['san7'] = P['san7'][:3] + (True,) + P['san7'][4:]
# 0,5 : référendum envisagé après un bilan d'un an, sans engagement d'abroger.
P['san8'] = (0.5, "https://www.franceinfo.fr/societe/euthanasie/presidentielle-2027-les-candidats-hostiles-a-la-loi-sur-la-fin-de-vie-vont-ils-promettre-de-l-abroger_8108582.html", "Je ferai un bilan au bout d'un an et, en fonction, je verrai si je ne demande pas aux Français de trancher par eux-mêmes", True, 'presse', '2026-07-17')
