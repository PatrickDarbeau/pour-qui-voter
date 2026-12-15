"""Positions de Gabriel Attal (lot 7, étape 5) — BROUILLON à relire.

Source : site de campagne https://attalpresident.fr (édité par Renaissance, directeur de la publication
Gabriel Attal), rubrique « Mes chantiers capitaux » : 4 chantiers, 2 « dettes à résorber » et 96 mesures annoncées
(34 pages archivées le 13/11/2026). Site non trouvé lors du recensement du 12/11 (le domaine
gabrielattal2027.fr redirige vers attalpresident.fr).
Valeurs : 1 soutient · 0.5 soutient en partie · -1 s'oppose ; mesure absente = 0 (non trouvé).
"""
B = "https://attalpresident.fr/programme"
M = B + "/mesures/"
DETTE, EDU, FRONT, TRAV = B + "/dette-de-letat", B + "/education", B + "/frontieres", B + "/travail-salaires"

P = {
    # Finances publiques et fiscalité
    "eco9": (1, B, "Ramener le déficit sous 3% avant 2032", False),
    "eco10": (-1, DETTE, "L'objectif est clair : zéro déficit en 10 ans maximum", True),
    "eco1": (-1, M + "loi-de-stabilite-fiscale", "La suppression de l'ISF, qui [a] restauré l'attractivité du pays", False),
    "eco5": (1, M + "loi-de-stabilite-fiscale", "La CVAE, impôt qui pèse sur la production et nous désavantage, disparaît", False),
    # Travail et retraites
    "trav1": (-1, M + "test-pme-avant-chaque-loi", "Son programme économique tient en trois mots : débureaucratiser, désmicardiser, déverrouiller", True),
    "trav4": (1, TRAV, "Je porte une réforme de l'assurance chômage qui incite au travail", True),
    "trav5": (-1, TRAV, "Réformer l'assurance chômage et réaliser cinq milliards d'économies", False),
    "retr5": (1, M + "capitalisation-startups", "Introduire un véritable pilier de capitalisation dans le système de retraite, à côté de la répartition", False),
    "retr6": (-1, M + "capitalisation-startups", "La retraite par répartition ne peut plus reposer sur le seul rapport entre actifs et retraités", False),
    "retr4": (-1, B, "Les petites pensions protégées, et l'âge légal remplacé par la durée de cotisation", True),
    "retr1": (-1, M + "aucune-hausse-impots", "Année blanche, réforme de l'assurance chômage, nouvelle réforme des retraites", True),
    # Pouvoir d'achat
    "soli2": (1, M + "aides-directes-plutot-que-baisses-de-taxes", "Une baisse de taxe générale profite d'abord aux plus aisés", False),
    "soli3": (-1, M + "aides-directes-plutot-que-baisses-de-taxes", "Une baisse de taxe générale profite d'abord aux plus aisés et elle finit toujours par être payée plus tard", True),
    "soli1": (-1, M + "aides-directes-plutot-que-baisses-de-taxes", "Des aides directes plutôt que des baisses de taxes [sur les carburants]", True),
    # Éducation et numérique
    "edu2": (0.5, EDU, "200 à 500 euros nets de plus par mois pour les enseignants", False),  # R2 (règles de saisie, 14/11/2026)
    "num1": (1, EDU, "Nous irons au bout de leur interdiction pour les moins de 15 ans", False),
    # Agriculture
    "agri3": (1, B, "Des prix planchers indexés sur les coûts de production", False),
    "agri4": (1, B, "Refuser le traité Mercosur", False),
    "agri5": (-1, B, "Refuser le traité Mercosur", False),
    # Justice et immigration
    "jus6": (0.5, M + "comparution-immediate-mineurs", "Ouvrir la comparution immédiate aux mineurs récidivistes", True),
    "jus7": (-1, M + "comparution-immediate-mineurs", "Les mineurs de 2026 ne sont plus ceux de 1945, mais le droit, lui, n'a pas bougé", True),
    "jus9": (0.5, B, "Instaurer la perpétuité réelle pour les prédateurs sexuels en série", False),
    "imm6": (1, M + "durcir-regroupement-familial", "Durcir les exigences de revenus, de logement et de durée de résidence pour demander le regroupement familial", False),
    # Institutions, Europe, défense
    "ins1": (0.5, M + "journee-referendaire-annuelle", "Une journée par an consacrée à des référendums sur les grands choix du pays", True),
    "eu1": (1, FRONT, "La défense de l'Europe repose en partie sur nos épaules, nous devons les renforcer", True),
    "eu2": (-1, FRONT, "La défense de l'Europe repose en partie sur nos épaules", True),
    "eu6": (0.5, FRONT, "Nous avons commencé notre réarmement avec des hausses historiques en matière de défense depuis 2017", True),
}


# --- Actualisation du 15/11/2026 -------------------------------------------------------------------------
# Relevé d'Hermès : docs/hermes/rapports/2026-11-15_positions-attal.md (mode « complément »).
# Citations vérifiées mot pour mot dans la source par Claude le 26/11/2026 ; date de la source : 2026-11-15.
# Tuple : (valeur, URL, citation, à confirmer, type de source, date). Remplace l'entrée précédente s'il y en a une.
P.update({
    # Positions nouvelles
    'eco11': (-1, 'https://www.assemblee-nationale.fr/dyn/17/scrutins/3300', "scrutin public n° 3300 sur l'amendement n° 2359 de M. Vallaud […] Contre : 60 […] M. Gabriel Attal", True, 'vote', '2026-11-15'),
    'eco12': (1, 'https://attalpresident.fr/programme/mesures/aucune-hausse-impots', 'le redressement passe par les économies, pas par les impôts', True, 'site_officiel', '2026-11-15'),
    'eco13': (0.5, 'https://attalpresident.fr/programme/mesures/preference-europeenne-defense', 'augmenter la part européenne des achats de défense français dès le premier budget', True, 'site_officiel', '2026-11-15'),
    'eco14': (1, 'https://attalpresident.fr/programme/mesures/preference-europeenne-defense', "L'effort de défense profite aux industries et aux emplois européens", True, 'site_officiel', '2026-11-15'),
    'eu10': (-1, 'https://doc.parti.re/2026/Discours_Europe.pdf', "La paix, la PAC, le marché unique, l'euro sont des réussites politiques, économiques et historiques incontestables", True, 'programme_pdf', '2026-11-15'),
    'eu11': (1, 'https://doc.parti.re/2026/Discours_Europe.pdf', "Avec l'Euro, la monnaie unique. Ce que je vous propose aujourd'hui, c'est de faire une économie unique", True, 'programme_pdf', '2026-11-15'),
    'ins13': (-1, 'https://www.cnews.fr/france/2026-08-14/reduction-du-nombre-de-parlementaires-gabriel-attal-reprend-et-ajuste-une', 'ramener le nombre de députés à 350', True, 'presse', '2026-11-15'),
    'ins14': (1, 'https://www.cnews.fr/france/2026-08-14/reduction-du-nombre-de-parlementaires-gabriel-attal-reprend-et-ajuste-une', 'Notre Parlement est trop pléthorique pour bien fonctionner', True, 'presse', '2026-11-15'),
    'ins15': (-1, 'https://www.sudouest.fr/politique/gabriel-attal/gabriel-attal-propose-d-inscrire-un-principe-de-non-regression-societale-dans-la-constitution-26028283.php', 'le Président de la République doit rester notre clé de voûte', True, 'presse', '2026-11-15'),
    'ins16': (1, 'https://www.sudouest.fr/politique/gabriel-attal/gabriel-attal-propose-d-inscrire-un-principe-de-non-regression-societale-dans-la-constitution-26028283.php', "Cessons de croire au mythe de l'homme providentiel et acceptons de partager le pouvoir", True, 'presse', '2026-11-15'),
    'retr9': (1, 'https://www.capital.fr/votre-retraite/pas-d-age-de-depart-la-capitalisation-gabriel-attal-presente-son-programme-pour-les-retraites-1529629', "Édouard Philippe propose de repousser l'âge de départ, je propose qu'on ait un système universel", True, 'presse', '2026-11-15'),
    'ecl2': (1, 'https://attalpresident.fr/programme/mesures/plan-messmer-2', 'sécuriser le programme de 14 EPR, avec une vraie capacité de construction en série', False, 'site_officiel', '2026-11-15'),
    'ecl1': (-1, 'https://attalpresident.fr/programme/mesures/plan-messmer-2', 'un réacteur construit par an', True, 'site_officiel', '2026-11-15'),
    'ecl10': (1, 'https://attalpresident.fr/programme/mesures/plan-messmer-2', "L'hydraulique, le solaire, l'éolien, les gaz renouvelables et la géoénergie doivent accélérer aussi", False, 'site_officiel', '2026-11-15'),
    'ecl9': (-1, 'https://attalpresident.fr/programme/mesures/plan-messmer-2', "L'hydraulique, le solaire, l'éolien, les gaz renouvelables et la géoénergie doivent accélérer aussi", True, 'site_officiel', '2026-11-15'),
    'eu8': (1, 'https://attalpresident.fr/programme/frontieres', "Nous allons continuer sans relâche à soutenir l'Ukraine", False, 'site_officiel', '2026-11-15'),
    'eu9': (-1, 'https://attalpresident.fr/programme/frontieres', "si l'Ukraine tombe, Poutine ne s'arrêtera pas là", True, 'site_officiel', '2026-11-15'),
    'edu1': (1, 'https://attalpresident.fr/programme/education', "moins d'élèves par classe notamment en primaire où nous devons viser moins de 20 élèves par classe", False, 'site_officiel', '2026-11-15'),
    'log1': (-1, 'https://attalpresident.fr/actualites/gabriel-attal-sud-ouest-tous-proprietaires-banque-investissement-logement', 'il estime que ce dispositif ne permet pas de créer de nouveaux logements et peut contribuer à bloquer le marché', False, 'site_officiel', '2026-11-15'),
    'agri2': (1, 'https://attalpresident.fr/programme/mesures/prix-planchers-agricoles', "pas d'interdiction sans solution, pas de surtransposition des normes européennes", True, 'site_officiel', '2026-11-15'),
    'agri1': (-1, 'https://attalpresident.fr/programme/mesures/prix-planchers-agricoles', "pas d'interdiction sans solution", True, 'site_officiel', '2026-11-15'),
    'trav3': (0.5, 'https://attalpresident.fr/programme/travail-salaires', "donner ensuite plus de liberté au dialogue social pour fixer l'organisation du travail", True, 'site_officiel', '2026-11-15'),
    'trav2': (-1, 'https://attalpresident.fr/programme/travail-salaires', 'il faut que nous soyons plus nombreux à travailler', True, 'site_officiel', '2026-11-15'),
    # Corrections de valeur
    'agri3': (0.5, 'https://attalpresident.fr/programme/mesures/prix-planchers-agricoles', 'des prix planchers indexés sur les coûts réels de production pour le lait, la viande et les céréales', False, 'site_officiel', '2026-11-15'),
    # « À confirmer » levé : source officielle trouvée
    'eu6': (0.5, 'https://attalpresident.fr/programme/frontieres', 'poursuivre et amplifier ce réarmement', False, 'site_officiel', '2026-11-15'),
    'soli3': (-1, 'https://attalpresident.fr/programme/mesures/aides-directes-plutot-que-baisses-de-taxes', "Une baisse de taxe générale profite d'abord aux plus aisés", False, 'site_officiel', '2026-11-15'),
    'trav4': (1, 'https://attalpresident.fr/programme/mesures/reforme-assurance-chomage-cinq-milliards', 'Gabriel Attal veut la reprendre dès le début du mandat', False, 'site_officiel', '2026-11-15'),
})

# --- Relevé du 21/11/2026 (complément, exécuté le 28/11) ---
P.update({
    # Positions nouvelles
    'san7': (1, 'https://attalpresident.fr/actualites/gabriel-attal-fin-de-vie-l-aboutissement-d-un-long-chemin-et-la-consecration-d-un-droit-nouveau', "Un droit nouveau, très strictement encadré. L'aide à mourir ne sera ouverte qu'aux personnes majeures", False, 'site_officiel', '2026-11-21'),
    'san8': (-1, 'https://attalpresident.fr/actualites/gabriel-attal-fin-de-vie-l-aboutissement-d-un-long-chemin-et-la-consecration-d-un-droit-nouveau', "C'est un aboutissement. C'est la consécration d'un droit nouveau et d'une liberté nouvelle pour les Français", True, 'site_officiel', '2026-11-21'),
    'soli4': (1, 'https://attalpresident.fr/actualites/gabriel-attal-petits-patrons-professionnels-liberaux-lci', "rappelé sa volonté de poursuivre les réformes favorisant le retour à l'emploi, notamment avec les 15 heures d'activité pour les bénéficiaires du RSA", False, 'site_officiel', '2026-11-21'),
    'soli5': (-1, 'https://attalpresident.fr/actualites/gabriel-attal-petits-patrons-professionnels-liberaux-lci', "rappelé sa volonté de poursuivre les réformes favorisant le retour à l'emploi, notamment avec les 15 heures d'activité pour les bénéficiaires du RSA", True, 'site_officiel', '2026-11-21'),
    'imm7': (-1, 'https://attalpresident.fr/actualites/gabriel-attal-lci-restos-du-coeur-nouveau-modele-social', "une attribution davantage fondée sur le travail que sur la nationalité, s'opposant ainsi aux propositions de Marine Le Pen", False, 'site_officiel', '2026-11-21'),
    'jus5': (0.5, 'https://attalpresident.fr/actualites/gabriel-attal-services-publics-ecole-justice-logement-franceinfo', "la suppression du juge de l'application des peines et des réductions automatiques de peine, ainsi que la construction de nouvelles places de prison", False, 'site_officiel', '2026-11-21'),
    'jus8': (0.5, 'https://attalpresident.fr/programme/mesures/trois-mille-magistrats-greffiers', 'Recruter 3 000 magistrats et greffiers pour raccourcir les délais de jugement', True, 'site_officiel', '2026-11-21'),
    'edu4': (-1, 'https://attalpresident.fr/programme/mesures/parcoursup-outil-accompagnement', "Supprimer Parcoursup ne ferait pas mieux réussir les lycéens dans l'enseignement supérieur", False, 'site_officiel', '2026-11-21'),
    'agri8': (0.5, 'https://attalpresident.fr/programme/mesures/retenues-d-eau-agricoles', "Un soutien aux petites retenues d'eau agricoles, intégrées au paysage", False, 'site_officiel', '2026-11-21'),
})

# --- Relevé du 21/11/2026 : sources officielles trouvées (« à confirmer » levés), valeurs inchangées ---
P.update({
    'retr4': (-1, 'https://attalpresident.fr/programme/mesures/retraite-duree-cotisation', "Supprimer l'âge légal de départ et ne garder que la durée de cotisation", False, 'site_officiel', '2026-08-27'),
    'ins14': (1, 'https://attalpresident.fr/programme/mesures/trois-cent-cinquante-deputes', "Ramener l'Assemblée à 350 députés et le Sénat à 200 sénateurs", False, 'site_officiel', '2026-08-02'),
    'ins13': (-1, 'https://attalpresident.fr/programme/mesures/trois-cent-cinquante-deputes', "Ramener l'Assemblée à 350 députés et le Sénat à 200 sénateurs", True, 'site_officiel', '2026-08-02'),
})

# --- Complément du 12/12/2026 (vérifié le 15/12/2026, 11 citations retrouvées mot pour mot) ---
# retr2/retr3 : troisième option (suppression de l'âge légal), comme retr1/retr4 ; paire déclarée dans valider.py.
AP = "https://attalpresident.fr/"
PDF = "https://doc.attal.app/programme.pdf"
SANS_AGE = "Supprimer l'âge légal de départ et ne garder que la durée de cotisation"
P.update({
    'retr2': (-1, AP + "programme/mesures/retraite-duree-cotisation", SANS_AGE, False, 'site_officiel', '2026-08-27'),
    'retr3': (-1, AP + "programme/mesures/retraite-duree-cotisation", SANS_AGE, False, 'site_officiel', '2026-08-27'),
    'retr8': (0.5, AP + "actualites/gabriel-attal-1000-euros-chaque-bebe", "Les mères célibataires, les carrières hachées, les métiers pénibles et les carrières longues seront protégés.", True, 'site_officiel', '2026-12-12'),
    'cult3': (0.5, PDF, "défendre l'exception culturelle française et assumer un audiovisuel public fort", False, 'programme_pdf', '2026-12-02'),
    'cult7': (1, PDF, "conforter le pass Culture, pour que chacun accède aux livres, aux spectacles et au patrimoine", False, 'programme_pdf', '2026-12-02'),
    'ecl12': (0.5, AP + "programme/mesures/voiture-electrique-dix-mille-euros", "Gabriel Attal propose un virage massif vers la voiture électrique.", True, 'site_officiel', '2026-10-10'),
    'om6': (0.5, AP + "programme/mesures/plan-investissement-dix-ans-outre-mer", "Lancer un plan d'investissement sur dix ans pour l'eau potable, le logement, les écoles, la santé et les déchets", False, 'site_officiel', '2026-12-02'),
    'sec1': (0.5, AP + "programme/mesures/reservistes-police-gendarmerie-voie-publique", "Mobiliser 47 000 réservistes de la police et de la gendarmerie en priorité sur la voie publique.", True, 'site_officiel', '2026-12-02'),
    'sec7': (0.5, AP + "programme/mesures/police-municipale-armee-villes-10-000-habitants", "Une police municipale armée et formée dans chaque ville de plus de 10 000 habitants.", True, 'site_officiel', '2026-12-02'),
    'jus1': (1, PDF, "Réduire à quatre les types de peines avec des seuils minimaux.", False, 'programme_pdf', '2026-12-02'),
    'jus2': (0.5, PDF, "Des travaux d'intérêt général exécutés dans les 3 mois en cas d'incivilité ou de délit", False, 'programme_pdf', '2026-12-02'),
    'imm9': (0.5, AP + "programme/mesures/places-de-retention-3-000-en-plus-2030", "Une décision d'expulsion doit être exécutée.", False, 'site_officiel', '2026-12-02'),
})
