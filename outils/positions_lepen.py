"""Positions de Marine Le Pen (lot 7, étape 5) — BROUILLON à relire.

Recherche confiée à Hermès le 13/11/2026 (rapport : docs/recherche_hermes_2026-11-13_lepen_riner.md),
citations vérifiées par Claude le même jour.
Sources :
  - site de campagne https://marinelepen.com (officiel, édité par le RN) : formulaire de soutien seulement, aucun programme ;
  - site du parti https://rassemblementnational.fr : bandeaux de la page d'accueil (vérifiés le 13/11/2026) ;
  - à défaut de programme publié, presse reconnue rapportant les annonces de la candidate (contre-budget du 06/10/2026,
    retraites le 14/10/2026) → positions marquées « à confirmer ».
Réforme des retraites détaillée annoncée pour le 17/11/2026 : à revérifier.
Valeurs : 1 soutient · 0.5 soutient en partie · -1 s'oppose ; mesure absente = 0 (non trouvé).
"""
RN = "https://rassemblementnational.fr/"
FI = ("https://www.franceinfo.fr/elections/presidentielle/"
      "marine-le-pen-presentera-de-maniere-extremement-precise-sa-reforme-des-retraites-le-17-novembre_8237821.html")
LM = ("https://www.lemonde.fr/politique/article/2026/10/06/"
      "presidentielle-2027-marine-le-pen-promet-140-milliards-d-euros-nets-d-economies-d-ici-2032_6788959_823448.html")

P = {
    # Bandeaux du site du Rassemblement national
    "soli3": (1, RN, "Pour la réduction de la TVA de 20% à 5,5% sur l'énergie", False),
    "ins1": (1, RN, "Pour le RIC le référendum initiative citoyenne", False),
    "ecl2": (1, RN, "Pour investir dans le nucléaire", True),
    "ecl1": (-1, RN, "Pour investir dans le nucléaire", True),
    "retr3": (0.5, RN, "Pour la retraite à 60 ans pour ceux qui commencent à travailler tôt", False),
    # Retraites (franceinfo/AFP, 14/10/2026)
    "retr1": (1, FI, "L'objectif sera « d'augmenter le taux d'activité » pour ramener l'âge de départ à 62 voire 60 ans", True),
    "retr2": (-1, FI, "Ramener l'âge de départ à 62 voire 60 ans", True),
    "retr4": (-1, FI, "Ramener l'âge de départ à 62 voire 60 ans", True),
    # Contre-budget (Le Monde, 06/10/2026)
    "retr5": (1, LM, "Elle a également annoncé « la création d'un véritable pilier de capitalisation »", True),
    "retr6": (-1, LM, "« La création d'un véritable pilier de capitalisation »", True),
    "imm7": (1, LM, "« Reprise en main de [la] politique migratoire et l'instauration de la priorité nationale »", True),
    "imm8": (-1, LM, "L'instauration de la priorité nationale", True),
    "om4": (1, LM, "Appelé à mettre fin à l'octroi de mer", True),
    "om5": (-1, LM, "Appelé à mettre fin à l'octroi de mer", True),
    "eco2": (-1, LM, "Remplacer l'impôt sur la fortune immobilière (IFI) par un « impôt sur la fortune financière »", True),
}


# --- Actualisation du 15/11/2026 -------------------------------------------------------------------------
# Relevé d'Hermès : docs/hermes/rapports/2026-11-15_positions-lepen.md (mode « complément »).
# Citations vérifiées mot pour mot dans la source par Claude le 26/11/2026 ; date de la source : 2026-11-15.
# Tuple : (valeur, URL, citation, à confirmer, type de source, date). Remplace l'entrée précédente s'il y en a une.
P.update({
    # Positions nouvelles
    'eco11': (-1, 'https://www.lefigaro.fr/politique/budget-2026-la-taxe-zucman-c-est-non-ni-light-ni-hard-ni-rien-du-tout-declare-marine-le-pen-20251028', 'non, ni light ni hard ni rien du tout', True, 'presse', '2026-11-15'),
    'eco13': (1, 'https://www.franceinfo.fr/economie/industrie/made-in-france-quand-la-presidentielle-s-invite-au-salon_8282180.html', 'le développement de la commande publique avec une priorité nationale dans la commande publique', True, 'presse', '2026-11-15'),
    'eco14': (-1, 'https://www.assemblee-nationale.fr/dyn/17/textes/l17b3115_proposition-resolution.pdf', "aucune règle de la commande publique française ne permet de favoriser l'économie nationale", False, 'programme_pdf', '2026-11-15'),
    'ecl11': (1, 'https://www.federationrn56.fr/revue-de-presse-interdiction-des-vehicules-thermiques-neufs-en-2035-pas-si-sur/', "la fin de l'interdiction de la vente de véhicules à moteur thermique neufs à partir de 2035", True, 'presse', '2026-11-15'),
    'ecl12': (-1, 'https://www.europe1.fr/societe/ecologie-pour-le-pen-le-plan-de-macron-nest-pas-une-transition-mais-une-destruction-4205667', "Ce calendrier ne sera jamais tenu, c'est une fausse promesse qui est faite", True, 'presse', '2026-11-15'),
    'sec10': (-1, 'https://www.bfmtv.com/politique/front-national/marine-le-pen-se-dit-totalement-contre-la-legalisation-du-cannabis_AP-202405060272.html', "L'idée que les dealers vont devenir, le jour où le cannabis va devenir légal, plâtrier ou boulanger est une aberration", True, 'presse', '2026-11-15'),
    'sec11': (1, 'https://www.bfmtv.com/politique/front-national/marine-le-pen-se-dit-totalement-contre-la-legalisation-du-cannabis_AP-202405060272.html', "C'est l'inverse qu'il faut lancer, un message de fermeté", True, 'presse', '2026-11-15'),
    'eu10': (-1, 'https://www.leparisien.fr/elections/presidentielle/presidentielle-2027-cette-europe-que-veulent-marine-le-pen-et-jean-luc-melenchon-03-11-2026-UAUUVFBUDBFQPEMZOESVUYLZXA.php', "Longtemps partisane d'une sortie de l'Europe et de l'euro", True, 'presse', '2026-11-15'),
    'eu11': (1, 'https://marinelepen.com/actualites/marine-le-pen-presente-un-plan-de-redressement-budgetaire-pour-la-france', 'Marine Le Pen veut que la France retrouve sa crédibilité dans la zone euro', False, 'site_officiel', '2026-11-15'),
    'ins15': (-1, 'https://www.lejdd.fr/politique/marine-le-pen-au-jdd-dissoudre-ou-durer-macron-doit-choisir-162105', "L'extrême gauche réclame une VIe, mais les seuls à défendre la Ve, ce sont les députés du RN", True, 'presse', '2026-11-15'),
    'ins16': (1, 'https://www.lejdd.fr/politique/marine-le-pen-au-jdd-dissoudre-ou-durer-macron-doit-choisir-162105', "Les institutions de la Ve République sont un travail d'orfèvre", True, 'presse', '2026-11-15'),
    'eco1': (0.5, 'https://marinelepen.com/actualites/marine-le-pen-presente-un-plan-de-redressement-budgetaire-pour-la-france', "remplacement de l'impôt sur la fortune immobilière par un impôt sur la fortune financière", False, 'site_officiel', '2026-11-15'),
    'eco5': (1, 'https://marinelepen.com/actualites/marine-le-pen-presente-un-plan-de-redressement-budgetaire-pour-la-france', '20 milliards de baisse des impôts de production', False, 'site_officiel', '2026-11-15'),
    'eco10': (-1, 'https://marinelepen.com/actualites/discours-de-marine-le-pen-a-orleans', "par l'adoption d'une règle d'or qui interdit les dérives budgétaires", False, 'site_officiel', '2026-11-15'),
    'imm1': (1, 'https://www.publicsenat.fr/actualites/politique/revision-de-la-constitution-110-constitutionnalistes-rappellent-a-marine-le-pen-et-jean-luc-melenchon-quils-ne-pourront-pas-avoir-recours-au-referendum-via-larticle-11', 'mesures que Marine Le Pen a annoncé soumettre aux Français par référendum', True, 'presse', '2026-11-15'),
    'sec8': (-1, 'https://www.bfmtv.com/politique/front-national/marine-le-pen-se-dit-totalement-contre-la-legalisation-du-cannabis_AP-202405060272.html', 'Marine Le Pen se dit « totalement contre » la légalisation du cannabis', True, 'presse', '2026-11-15'),
    'sec9': (1, 'https://www.bfmtv.com/politique/front-national/marine-le-pen-se-dit-totalement-contre-la-legalisation-du-cannabis_AP-202405060272.html', "C'est l'inverse qu'il faut lancer, un message de fermeté", True, 'presse', '2026-11-15'),
    'eu1': (-1, 'https://marinelepen.com/actualites/deplacement-a-bruxelles-pour-une-renaissance-europeenne', "Ils voulaient l'Europe puissance ? Nous avons eu l'Europe impuissance.", False, 'site_officiel', '2026-11-15'),
    'eu2': (1, 'https://marinelepen.com/actualites/deplacement-a-bruxelles-pour-une-renaissance-europeenne', 'Rendre le pouvoir aux nations.', False, 'site_officiel', '2026-11-15'),
    'cult2': (1, 'https://www.lejdd.fr/politique/marine-le-pen-au-jdd-dissoudre-ou-durer-macron-doit-choisir-162105', "appelle à privatiser l'audiovisuel public", True, 'presse', '2026-11-15'),
    'cult3': (-1, 'https://www.lejdd.fr/politique/marine-le-pen-au-jdd-dissoudre-ou-durer-macron-doit-choisir-162105', "appelle à privatiser l'audiovisuel public", True, 'presse', '2026-11-15'),
    # « À confirmer » levé : source officielle trouvée
    'ecl2': (1, 'https://marinelepen.com/actualites/deplacement-a-bruxelles-pour-une-renaissance-europeenne', 'le traité Euratom sera relancé pour que les pays européens puissent construire des réacteurs français', False, 'site_officiel', '2026-11-15'),
    'eco2': (-1, 'https://marinelepen.com/actualites/marine-le-pen-presente-un-plan-de-redressement-budgetaire-pour-la-france', "remplacement de l'impôt sur la fortune immobilière par un impôt sur la fortune financière", False, 'site_officiel', '2026-11-15'),
    'imm7': (1, 'https://marinelepen.com/actualites/marine-le-pen-presente-un-plan-de-redressement-budgetaire-pour-la-france', "Maîtriser l'immigration et instaurer la priorité nationale", False, 'site_officiel', '2026-11-15'),
    'om4': (1, 'https://www.assemblee-nationale.fr/dyn/17/amendements/3210A/AN/694.pdf', "La loi n° 2004-639 du 2 juillet 2004 relative à l'octroi de mer est abrogée à compter du 1er janvier 2027", False, 'programme_pdf', '2026-11-15'),
})

# --- Arbitrage du 27/11/2026 (note n°8, §4, point 1) : troisième option (R4) ---
# L'« impôt sur la fortune financière » remplaçant l'IFI n'est ni la taxe Zucman (eco11) ni l'absence
# d'impôt spécifique sur les hauts patrimoines (eco12) : -1 sur les deux, validé par l'éditeur.
P.update({
    'eco12': (-1, 'https://marinelepen.com/actualites/marine-le-pen-presente-un-plan-de-redressement-budgetaire-pour-la-france', "remplacement de l'impôt sur la fortune immobilière par un impôt sur la fortune financière", False, 'site_officiel', '2026-11-15'),
})

# --- Veille du 18/11/2026 (réforme des retraites présentée le 17/11) ---
P.update({
    # Position nouvelle
    'retr8': (-1, 'https://www.franceinfo.fr/economie/retraite/reforme-des-retraites/age-de-depart-part-de-capitalisation-referendum-que-propose-le-rassemblement-national-pour-reformer-les-retraites_8286419.html', "Le RN a également dit qu'il supprimerait les critères de pénibilité", True, 'presse', '2026-11-17'),
    # Citations mises à jour (présentation du 17/11/2026, valeurs inchangées)
    'retr1': (1, 'https://www.publicsenat.fr/actualites/politique/presidentielle-2027-que-contient-la-reforme-des-retraites-presentee-par-marine-le-pen', 'Jordan Bardella a détaillé cinq paliers, de 60 à 62 ans, par tranches de six mois.', True, 'presse', '2026-11-17'),
    'retr5': (1, 'https://www.franceinfo.fr/economie/retraite/reforme-des-retraites/age-de-depart-part-de-capitalisation-referendum-que-propose-le-rassemblement-national-pour-reformer-les-retraites_8286419.html', "un flux minimum de 12 milliards d'euros par an, versé à un fonds de capitalisation universel et individuel", True, 'presse', '2026-11-17'),
    'retr6': (-1, 'https://www.franceinfo.fr/economie/retraite/reforme-des-retraites/age-de-depart-part-de-capitalisation-referendum-que-propose-le-rassemblement-national-pour-reformer-les-retraites_8286419.html', "un flux minimum de 12 milliards d'euros par an, versé à un fonds de capitalisation universel et individuel", True, 'presse', '2026-11-17'),
})

# --- Relevé du 21/11/2026 (complément, exécuté le 28/11) ---
LOGT = 'https://marinelepen.com/actualites/liberer-la-construction-au-grand-oral-de-la-construction-marine-le-pen-presente-son-plan-pour-le-logement'
RETR = 'https://marinelepen.com/actualites/marine-le-pen-presente-sa-reforme-pour-reparer-le-systeme-de-retraites'
AMU = 'https://www.ladepeche.fr/2026/10/08/vrai-ou-faux-presidentielle-2027-le-rassemblement-national-peut-il-reellement-faire-140-milliards-deconomies-en-cinq-ans-si-marine-le-pen-est-elue-13590442.php'
P.update({
    # Positions nouvelles
    'san5': (1, AMU, "Le Rassemblement national propose aussi de remplacer l'Aide médicale d'État (AME) par une Aide médicale d'urgence (AMU)", True, 'presse', '2026-10-08'),
    'san6': (-1, AMU, "Le Rassemblement national propose aussi de remplacer l'Aide médicale d'État (AME) par une Aide médicale d'urgence (AMU)", True, 'presse', '2026-10-08'),
    'log3': (0.5, LOGT, 'Une ambition : 100 000 logements sociaux par an.', False, 'site_officiel', '2026-11-19'),
    'log4': (1, LOGT, 'On supprime la loi SRU, on supprime la loi ZAN, on supprime les contraintes du DPE', False, 'site_officiel', '2026-11-19'),
    'log5': (-1, LOGT, 'On supprime la loi SRU, on supprime la loi ZAN, on supprime les contraintes du DPE', True, 'site_officiel', '2026-11-19'),
    'om6': (0.5, 'https://marinelepen.com/actualites/acces-a-leau-dans-les-outremers-le-vote-sectaire-du-parlement-empeche-ladoption-de-la-resolution-du-rassemblement-national', "faire de l'accès à l'eau une grande cause publique et transpartisane", True, 'site_officiel', '2026-10-08'),
    # Sources officielles trouvées (« à confirmer » levés), valeurs inchangées
    'eco13': (1, 'https://marinelepen.com/deplacements', 'priorité nationale dans les 200 milliards annuels de commande publique', False, 'site_officiel', '2026-11-13'),
    'retr4': (-1, RETR, "l'abrogation de la réforme d'Emmanuel Macron au 1er janvier 2028", False, 'site_officiel', '2026-11-24'),
    'retr5': (1, RETR, 'en restaurant la répartition et en instaurant la capitalisation, un nouveau droit pour les Français', False, 'site_officiel', '2026-11-24'),
    'retr6': (-1, RETR, 'en restaurant la répartition et en instaurant la capitalisation, un nouveau droit pour les Français', False, 'site_officiel', '2026-11-24'),
    # Source officielle, position toujours déduite (« à confirmer » maintenu)
    'retr8': (-1, RETR, 'Les critères de pénibilité, sont souvent trop complexes et très peu de Français ont eu recours à leur compte pénibilité', True, 'site_officiel', '2026-11-24'),
})

# --- Complément du 12/12/2026 (vérifié le 15/12/2026, 23 citations retrouvées mot pour mot) ---
# eco9 ramenée à 0,5 : l'équilibre puis l'excédent « primaires » ne disent pas « déficit sous 3 % » (R2, conversion).
# eu9 écartée : elle cesserait l'aide financière mais continuerait d'« apporter du matériel » (pas d'arrêt des livraisons).
# agri5 sourcée sur le programme Outre-mer plutôt que sur la presse.
ML = "https://marinelepen.com/actualites/"
BUDG = ML + "marine-le-pen-presente-un-plan-de-redressement-budgetaire-pour-la-france"
BXL = ML + "deplacement-a-bruxelles-pour-une-renaissance-europeenne"
OM = ML + "la-france-au-grand-large-une-vision-pour-loutre-mer"
FIOM = "https://www.franceinfo.fr/france/outremer/marine-le-pen-promet-une-grande-loi-programme-pour-l-outre-mer_8303604.html"
FIREF = ("https://www.franceinfo.fr/politique/front-national/presidentielle-2027-richard-ferrand-balaie-la-promesse-"
         "de-marine-le-pen-d-une-revision-de-la-constitution-par-referendum_8235298.html")
LEXP = ("https://www.lexpress.fr/politique/rn/marine-le-pen-et-la-fin-de-laide-a-lukraine-de-la-crainte-de-lescalade-"
        "a-largument-budgetaire-HJO3KZ2CD5GWBKTCXYBE7ZJ3NA/")
OCTROI = "L'octroi de mer, cette surtaxe injuste, ne visera plus que les produits qui concurrencent la production locale"
PRIX = "Marine Le Pen renégociera avec nos partenaires la fixation du prix de l'électricité. La France fixera elle-même son prix intérieur"
P.update({
    'eco9': (0.5, BUDG, "Un équilibre primaire en 18 mois, puis un excédent primaire début 2029", True, 'site_officiel', '2026-10-06'),
    'san4': (0.5, BUDG, "Les économies supplémentaires serviront à financer […] l'accès aux soins dentaires, optiques et auditifs", False, 'site_officiel', '2026-10-06'),
    'san7': (-1, "https://www.bfmtv.com/politique/parlement/marine-le-pen-sophia-chikirou-gabriel-attal-qu-ont-vote-les-deputes-sur-le-texte-creant-un-droit-a-l-aide-a-mourir_AN-202607160390.html",
             "Parmi les députés RN opposés à l'aide à mourir, on retrouve, sans surprise ici non plus, Marine Le Pen", True, 'presse', '2026-07-16'),
    'ecl5': (0.5, BXL, PRIX, False, 'site_officiel', '2026-10-14'),
    'ecl6': (0.5, BXL, PRIX, False, 'site_officiel', '2026-10-14'),
    'agri3': (0.5, BXL, "une politique agricole qui garantit des prix rémunérateurs et donne la priorité à l'installation des jeunes", False, 'site_officiel', '2026-10-14'),
    'agri4': (1, "https://www.europe1.fr/international/accord-ue-mercosur-cest-un-acte-de-violence-majeur-contre-lagriculture-tranche-marine-le-pen-875698",
              "l'accord Mercosur constitue \"vraiment un acte d'agression majeure contre l'agriculture\"", True, 'presse', '2025-12-18'),
    'agri5': (-1, OM, "L'exception agriculturelle sortira l'agriculture des accords de libre-échange qui sacrifient les producteurs", False, 'site_officiel', '2026-11-27'),
    'agri6': (0.5, OM, "Les produits locaux seront prioritaires dans les cantines et les hôpitaux", True, 'site_officiel', '2026-11-27'),
    'om2': (-1, FIOM, "pas de réforme institutionnelle pour leur accorder davantage d'autonomie", True, 'presse', '2026-11-27'),
    'om3': (1, FIOM, "pas de réforme institutionnelle pour leur accorder davantage d'autonomie", True, 'presse', '2026-11-27'),
    # om4/om5 : 1/−1 → 0,5/0,5 (octroi de mer recentré, ni supprimé ni maintenu) ; paire déclarée dans valider.py
    'om4': (0.5, OM, OCTROI, False, 'site_officiel', '2026-11-27'),
    'om5': (0.5, OM, OCTROI, False, 'site_officiel', '2026-11-27'),
    'om6': (1, OM, "L'État pilotera un plan d'urgence pour l'eau, évalué chaque année devant le Parlement", False, 'site_officiel', '2026-11-27'),
    'om7': (1, OM, "Le programme prévoit l'abrogation du droit du sol", True, 'site_officiel', '2026-11-27'),
    'om9': (1, OM, "un bouclier tarifaire garantira un prix de continuité, avec une vraie transparence des tarifs", False, 'site_officiel', '2026-11-27'),
    'imm2': (1, FIREF, "elle consultera les électeurs pour instaurer la préférence nationale et abroger le droit du sol", True, 'presse', '2026-10-13'),
    'imm3': (-1, FIREF, "elle consultera les électeurs pour instaurer la préférence nationale et abroger le droit du sol", True, 'presse', '2026-10-13'),
    'imm6': (1, FIREF, "comme la fin du droit du sol et du regroupement familial", True, 'presse', '2026-10-13'),
    'eu7': (1, "https://www.franceinfo.fr/replay-radio/le-tour-de-la-question/trente-ans-apres-sa-suppression-le-service-national-redevient-un-enjeu-politique-pour-la-presidentielle_8289488.html",
            "Marine Le Pen veut un service militaire obligatoire de trois mois", True, 'presse', '2026-11-19'),
    'eu8': (0.5, LEXP, "on peut continuer à leur apporter du matériel pour pouvoir se défendre", True, 'presse', '2026-10-15'),
    'ins2': (1, ML + "discours-de-marine-le-pen-a-orleans", "nous établirons un mode de scrutin proportionnel, avec prime majoritaire pour permettre de dégager des majorités", False, 'site_officiel', '2026-10-25'),
})

# --- Mesures san7/san8 et sec4/sec5 reformulées le 25/12/2026 (lois promulguées) ---
# san7 et san8 vides : le RN a dit ne pas revenir sur la loi (16/07/2026), puis réfléchir à un référendum d'abrogation (20/07/2026).
P.pop('san7')
