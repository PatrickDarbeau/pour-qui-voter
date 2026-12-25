"""Positions de David Lisnard (lot 7, étape 5) — BROUILLON à relire.

Source : programme de Nouvelle Énergie pour 2027, https://www.unenouvelleenergie.fr/notre-programme/
(3 axes et 5 pages thématiques, archivés le 12/11/2026).
Valeurs : 1 soutient · 0.5 soutient en partie · -1 s'oppose ; mesure absente = 0 (non trouvé).
"""
B = "https://www.unenouvelleenergie.fr/notre-programme/"
DESTIN, AMBITION, CIVIQUE = B + "etre-maitre-de-notre-destin/", B + "reussir-une-nouvelle-ambition-francaise/", B + "generer-un-renouveau-civique/"
AGRI, EDU, IMM, SANTE, SECU = B + "agriculture/", B + "education/", B + "immigration/", B + "sante/", B + "securite/"

P = {
    "eco5": (1, AMBITION, "La baisse de la fiscalité de production doit être intensifiée", False),
    "eco9": (0.5, DESTIN, "Pour un plan de réduction des déficits et de la dette publics", True),  # R2 (règles de saisie, 14/11/2026)
    "eco10": (-1, DESTIN, "Cette « règle d'or » s'appliquerait aux dépenses de fonctionnement mais pas à l'investissement", True),
    "trav2": (-1, AMBITION, "Les incitations à travailler davantage doivent stimuler la capacité de croissance française", True),
    "trav3": (0.5, AMBITION, "La simplification et l'assouplissement des règles du code du Travail", True),
    "retr1": (-1, AMBITION, "La norme de l'âge légal de 65 ans est un impératif national urgent", False),
    "retr2": (1, AMBITION, "La norme de l'âge légal de 65 ans est un impératif national urgent", False),
    "retr3": (-1, AMBITION, "La norme de l'âge légal de 65 ans est un impératif national urgent", False),
    "retr4": (-1, AMBITION, "La norme de l'âge légal de 65 ans est un impératif national urgent", True),
    "retr5": (1, AMBITION, "Faire évoluer tous les autres régimes vers la capitalisation", False),
    "retr6": (-1, AMBITION, "Faire évoluer tous les autres régimes vers la capitalisation", False),
    "san2": (-1, SANTE, "Cela ne passe ni par la contrainte, ni par les injonctions administratives", False),
    "san3": (1, SANTE, "La Sécurité sociale rembourse mieux les actes dans les zones sous-dotées que dans les zones saturées", False),
    "san5": (1, IMM, "Supprimer l'Aide Médicale d'État (AME) et la remplacer par une aide d'urgence", False),
    "san6": (-1, IMM, "Supprimer l'Aide Médicale d'État (AME) et la remplacer par une aide d'urgence", False),
    "edu2": (1, EDU, "Une augmentation de 20 % des rémunérations en cinq ans, conditionnée à une réorganisation profonde", False),
    "edu4": (0.5, SANTE, "Supprimer Parcoursup", True),
    "edu7": (-1, EDU, "L'enseignement privé n'est pas le problème", False),
    "edu8": (1, EDU, "Un chèque-éducation : un financement public équivalent, que la famille choisisse l'enseignement public ou privé", False),
    "ecl1": (-1, CIVIQUE, "Favoriser la production d'énergie décarbonée en s'appuyant sur le nucléaire", False),
    "ecl2": (1, CIVIQUE, "Construction d'EPR de nouvelle génération, déploiement de mini-réacteurs nucléaires", False),
    "ecl10": (-1, CIVIQUE, "« Énergies renouvelables » dérogatoires aux prix du marché […] Il faut mettre un terme à cette gabegie", True),
    "agri1": (-1, AGRI, "L'usage raisonné des phytosanitaires sur base scientifique", True),
    "agri2": (1, AGRI, "En finir avec les surtranspositions françaises, l'alignement réglementaire avec le marché commun", False),
    "agri8": (1, AGRI, "Oui aux bassines, lorsqu'elles sont techniquement justifiées et localement décidées", False),
    "agri9": (-1, AGRI, "Oui aux bassines, lorsqu'elles sont techniquement justifiées et localement décidées", False),
    "log4": (1, AMBITION, "La suppression de l'article 55 de la loi SRU […] obligeant les communes à disposer de 20 % et bientôt 25 % de logements sociaux", False),
    "log5": (-1, AMBITION, "La suppression de l'article 55 de la loi SRU", False),
    "sec1": (0.5, AMBITION, "Un plan massif de remise à niveau de la police nationale", False),
    "jus1": (1, SECU, "Rétablir les peines planchers pour les récidivistes", False),
    "jus2": (0.5, AMBITION, "Le recours plus effectif des peines alternatives à la prison", False),
    "jus5": (0.5, AMBITION, "L'augmentation des places de prison", False),  # R2 (règles de saisie, 14/11/2026)
    "jus6": (1, SECU, "Abaisser la majorité pénale à 16 ans", False),
    "jus7": (-1, SECU, "Inverser le principe de l'excuse de minorité dès 13 ans", False),
    "jus8": (0.5, AMBITION, "Donner un budget décent à la justice […] Il faut rattraper la moyenne européenne", False),
    "imm1": (1, AMBITION, "Un référendum sera nécessaire", False),
    "imm2": (0.5, IMM, "Mettre fin à l'automaticité du droit du sol", False),
    "imm3": (-1, IMM, "Mettre fin à l'automaticité du droit du sol", False),
    "imm4": (-1, AMBITION, "Supprimer toute possibilité d'être régularisé après être entré clandestinement sur le territoire", False),
    "imm5": (1, AMBITION, "Supprimer toute possibilité d'être régularisé après être entré clandestinement sur le territoire", False),
    "imm6": (1, IMM, "Conditionner le regroupement familial à des critères de ressources et des tests d'intégration", False),
    "imm7": (0.5, IMM, "Conditionner les prestations sociales non contributives aux étrangers résidant régulièrement […] depuis au moins cinq ans", True),
    "imm9": (0.5, IMM, "Expulser systématiquement les étrangers condamnés pour délits graves et les fichés S étrangers", True),
    "eu2": (1, DESTIN, "Redéfinir les compétences […] et les compétences qui doivent rester de niveau national ou régional", False),
    "eu3": (-1, DESTIN, "L'Europe institutionnelle est une conquête et un outil nécessaire", True),
}


# --- Actualisation du 15/11/2026 -------------------------------------------------------------------------
# Relevé d'Hermès : docs/hermes/rapports/2026-11-15_positions-lisnard.md (mode « complément »).
# Citations vérifiées mot pour mot dans la source par Claude le 26/11/2026 ; date de la source : 2026-11-15.
# Tuple : (valeur, URL, citation, à confirmer, type de source, date). Remplace l'entrée précédente s'il y en a une.
P.update({
    # Positions nouvelles
    'eco11': (-1, 'https://www.lejdd.fr/politique/david-lisnard-la-taxe-zucman-est-une-illusion-dangereuse-162101', "le vrai problème est le principe : en s'attaquant à la propriété, elle coûterait plus qu'elle ne rapporterait", True, 'presse', '2026-11-15'),
    'eco12': (1, 'https://www.lejdd.fr/politique/david-lisnard-la-taxe-zucman-est-une-illusion-dangereuse-162101', "On ne souffre pas d'un manque mais d'un excès d'impôts et d'un État inefficace", True, 'presse', '2026-11-15'),
    'ins13': (-1, 'https://nouvelle-energie-media-prod.s3.fr-par.scw.cloud/media/legacy/2026/06/Discours-de-David-Lisnard-a-Bayeux-17062026.pdf', "Le Sénat retrouvera une mission essentielle que l'on a laissé glisser vers la Cour des comptes et les juridictions : évaluer les politiques publiques", True, 'programme_pdf', '2026-11-15'),
    'ins14': (1, 'https://nouvelle-energie-media-prod.s3.fr-par.scw.cloud/media/legacy/2026/06/Discours-de-David-Lisnard-a-Bayeux-17062026.pdf', "Le Sénat retrouvera une mission essentielle que l'on a laissé glisser vers la Cour des comptes et les juridictions : évaluer les politiques publiques", False, 'programme_pdf', '2026-11-15'),
    'ins15': (-1, 'https://www.unenouvelleenergie.fr/notre-programme/etre-maitre-de-notre-destin/', 'Pour un fonctionnement rénové des institutions de la Vème République', True, 'site_officiel', '2026-11-15'),
    'ins16': (1, 'https://nouvelle-energie-media-prod.s3.fr-par.scw.cloud/media/legacy/2026/06/Discours-de-David-Lisnard-a-Bayeux-17062026.pdf', 'La Constitution doit pouvoir, à terme, être révisée directement par référendum', False, 'programme_pdf', '2026-11-15'),
    'eco1': (-1, 'https://www.lejdd.fr/politique/david-lisnard-la-taxe-zucman-est-une-illusion-dangereuse-162101', "L'ISF en a été la démonstration : chaque euro collecté détruisait davantage de richesse", True, 'presse', '2026-11-15'),
    'eco7': (-1, 'https://www.unenouvelleenergie.fr/questions/quel-candidat-veut-supprimer-les-subventions-aux-entreprises', 'nous cesserons de subventionner les entreprises pour compenser les charges', True, 'site_officiel', '2026-11-15'),
    'eco8': (-1, 'https://www.unenouvelleenergie.fr/questions/quel-candidat-veut-supprimer-les-subventions-aux-entreprises', 'nous cesserons de subventionner les entreprises pour compenser les charges', True, 'site_officiel', '2026-11-15'),
    'ins1': (0.5, 'https://nouvelle-energie-media-prod.s3.fr-par.scw.cloud/media/legacy/2026/06/Discours-de-David-Lisnard-a-Bayeux-17062026.pdf', "Le référendum d'initiative populaire sera vraiment institué et rendu praticable, avec un seuil de signatures atteignable", True, 'programme_pdf', '2026-11-15'),
    # « À confirmer » levé : source officielle trouvée
    'agri1': (-1, 'https://www.unenouvelleenergie.fr/notre-programme/agriculture/', "l'usage raisonné des phytosanitaires sur base scientifique", False, 'site_officiel', '2026-11-15'),
    'eco9': (0.5, 'https://www.unenouvelleenergie.fr/notre-programme/etre-maitre-de-notre-destin/', "la France doit désormais s'astreindre à une règle institutionnelle de limitation des déficits publics", False, 'site_officiel', '2026-11-15'),
    'eco10': (-1, 'https://www.unenouvelleenergie.fr/notre-programme/etre-maitre-de-notre-destin/', "la France doit désormais s'astreindre à une règle institutionnelle de limitation des déficits publics", False, 'site_officiel', '2026-11-15'),
    'edu4': (0.5, 'https://www.unenouvelleenergie.fr/notre-programme/sante/', "doubler le nombre d'étudiants en médecine d'ici 2030, supprimer Parcoursup, simplifier la LAS/PASS", False, 'site_officiel', '2026-11-15'),
    'eu3': (-1, 'https://nouvelle-energie-media-prod.s3.fr-par.scw.cloud/media/legacy/2026/06/Discours-de-David-Lisnard-a-Bayeux-17062026.pdf', "Nous n'avons pas vocation à sortir de l'Europe", False, 'programme_pdf', '2026-11-15'),
    'imm7': (0.5, 'https://www.unenouvelleenergie.fr/notre-programme/immigration/', 'Conditionner les prestations sociales non contributives aux étrangers résidant régulièrement sur le territoire national depuis au moins cinq ans', False, 'site_officiel', '2026-11-15'),
    'imm9': (0.5, 'https://www.unenouvelleenergie.fr/notre-programme/reussir-une-nouvelle-ambition-francaise/', 'Le retour des "déboutés" doit être réglé par de meilleures procédures et des accords avec les pays d\'origine', False, 'site_officiel', '2026-11-15'),
    'retr4': (-1, 'https://www.unenouvelleenergie.fr/notre-programme/reussir-une-nouvelle-ambition-francaise/', "la norme de l'âge légal de 65 ans est un impératif national urgent", False, 'site_officiel', '2026-11-15'),
    'trav2': (-1, 'https://www.unenouvelleenergie.fr/notre-programme/reussir-une-nouvelle-ambition-francaise/', 'les incitations à travailler davantage doivent stimuler la capacité de croissance française', False, 'site_officiel', '2026-11-15'),
})

# --- Relevé du 28/11/2026 (complément) ---
P.update({
    # Positions nouvelles
    'trav4': (0.5, 'https://www.unenouvelleenergie.fr/questions/quel-candidat-veut-reformer-l-assurance-chomage/', 'il se prononce pour la dégressivité, avec, parallèlement, une vraie formation des personnes en difficulté', True, 'site_officiel', '2026-11-28'),
    'retr9': (0.5, 'https://www.unenouvelleenergie.fr/pour-une-reforme-des-retraites-qui-reconcilie-les-generations/', 'faire converger les règles de retraite entre le public et le privé et de mettre fin aux régimes spéciaux', False, 'site_officiel', '2026-11-17'),
    'soli1': (0.5, 'https://www.unenouvelleenergie.fr/questions/quel-candidat-veut-faire-baisser-le-prix-du-carburant/', "Suspendre pendant six mois l'obligation CEE sur les carburants est la meilleure solution, pour baisser pour tous le prix du carburant", True, 'site_officiel', '2026-09-22'),
    'soli2': (-1, 'https://www.unenouvelleenergie.fr/questions/quel-candidat-veut-faire-baisser-le-prix-du-carburant/', 'On ne libère pas les automobilistes avec des chèques sans provision', True, 'site_officiel', '2026-04-10'),
    'agri4': (0.5, 'https://www.unenouvelleenergie.fr/questions/quel-candidat-defend-les-agriculteurs/', "discuter avec les partenaires sud-américains pour sortir l'élevage de l'accord général", True, 'site_officiel', '2026-10-26'),
    'agri5': (0.5, 'https://www.unenouvelleenergie.fr/questions/quel-candidat-defend-les-agriculteurs/', "il fallait garder l'essentiel de l'accord du Mercosur, qu'il décrit comme un bon accord pour les semenciers", True, 'site_officiel', '2026-10-26'),
    'num1': (-1, 'https://x.com/davidlisnard/status/2016554703786524732', "L'interdiction des réseaux sociaux aux moins de 15 ans risque de s'avérer inefficace et dangereuse pour les libertés fondamentales", False, 'reseau_social', '2026-01-28'),
    'imm8': (-1, 'https://www.unenouvelleenergie.fr/notre-programme/immigration/', 'Conditionner les prestations sociales non contributives aux étrangers résidant régulièrement sur le territoire national depuis au moins cinq ans', False, 'site_officiel', '2026-11-28'),
    'eu1': (-1, 'https://www.unenouvelleenergie.fr/notre-programme/etre-maitre-de-notre-destin/', "les corbeilles des « compétences » de l'Europe se sont élargies à un trop grand nombre de domaines au détriment de la souveraineté nécessaire des Etats", False, 'site_officiel', '2026-11-28'),
    'eu6': (0.5, 'https://www.unenouvelleenergie.fr/questions/quel-candidat-veut-renforcer-l-armee/', "il faut augmenter le budget de la défense en tout cas. Oui c'est incontournable", False, 'site_officiel', '2026-04-01'),
    'eu8': (1, 'https://www.unenouvelleenergie.fr/questions/quelle-est-la-position-de-david-lisnard-sur-la-guerre-en-ukraine/', "l'urgence pour l'Ukraine, c'est d'envoyer des armes. Déjà de les produire.", True, 'site_officiel', '2024-02-29'),
    'eu9': (-1, 'https://www.unenouvelleenergie.fr/questions/quelle-est-la-position-de-david-lisnard-sur-la-guerre-en-ukraine/', "l'intérêt de la France c'est que la Russie ne gagne pas cette guerre", True, 'site_officiel', '2024-02-29'),
    # Valeurs corrigées
    'jus5': (1, 'https://www.unenouvelleenergie.fr/questions/quel-candidat-propose-de-construire-des-places-de-prison/', 'Nous construirons enfin les vingt mille places de prison', False, 'site_officiel', '2026-11-28'),
    'trav3': (1, 'https://www.unenouvelleenergie.fr/api/media/file/Nouvelle_energie_Livre_noir_pages_20_24_inversees.pdf', "permettre à tout accord d'entreprise de déroger à la durée légale, à la hausse comme à la baisse", False, 'programme_pdf', '2026-11-28'),
})

# --- Relevé du 19/12/2026 (complément, vérifié le 25/12/2026, citations retrouvées mot pour mot) ---
# Écartées : jus2 à 1 (les travaux d'intérêt général « dès le premier acte délictueux » ne visent que les mineurs :
# reste à 0,5) ; retr7 (minimum vieillesse « maintenu à son niveau actuel », ni hausse ni SMIC net).
NE = "https://www.unenouvelleenergie.fr/"
EXP = NE + "dans-lexpress-david-lisnard-devoile-sa-vision-de-la-politique-etrangere/"
VAL = NE + "dans-valeurs-actuelles-david-lisnard-detaille-sa-revolution-educative/"
LYON = NE + "a-lyon-le-souffle-de-lespoir-15-000-francais-reunis-autour-de-david-lisnard/"
P.update({
    # Positions nouvelles
    'eu4': (-1, EXP, "un système de défense collective dans lequel la France pèse pleinement sur la prise de décision, y compris au sein du commandement intégré, me semble pertinent", True, 'interview', '2026-12-18'),
    'eu5': (1, EXP, "un système de défense collective dans lequel la France pèse pleinement sur la prise de décision, y compris au sein du commandement intégré, me semble pertinent", True, 'interview', '2026-12-18'),
    'eco13': (0.5, NE + "face-a-france-industrie-david-lisnard-presente-ses-propositions-pour-refaire-de-la-france-une-grande-puissance-industrielle/", "la mise en place d'un équivalent européen du Buy American Act", True, 'site_officiel', '2026-12-04'),
    'san7': (-1, VAL, "Je pense néanmoins que cette loi est mauvaise. Elle n'aurait jamais dû être votée", True, 'interview', '2026-12-18'),
    'san8': (1, VAL, "La loi Claeys-Leonetti me paraît être un très bon équilibre. Je pense donc qu'il faudrait revenir à cette loi", True, 'interview', '2026-12-18'),
    'trav5': (-1, NE + "questions/quel-candidat-veut-reformer-l-assurance-chomage/", "David Lisnard ne conteste pas le principe de la réforme de l'assurance chômage", True, 'site_officiel', '2026-11-27'),
    # Valeur corrigée (chiffre de 3 % désormais donné)
    'eu6': (1, LYON, "Le candidat a annoncé sa volonté de porter l'effort de défense à 3 % du PIB en trois ans", False, 'site_officiel', '2026-12-18'),
    # Citations actualisées (valeurs inchangées)
    'imm8': (-1, LYON, "conditionner l'accès aux prestations sociales non contributives à dix années de résidence régulière", False, 'site_officiel', '2026-12-18'),
    'edu8': (1, NE + "notre-programme/education/", "crédit scolarité : un financement public équivalent, que la famille choisisse l'enseignement public ou privé", False, 'site_officiel', '2026-12-25'),
})

# --- Mesure san10 (100 % Sécu) ajoutée au catalogue le 25/12/2026 ---
# −1 : guichet unique, mais au choix entre l'Assurance maladie et un assureur privé, à l'inverse d'une intégration.
P['san10'] = (-1, NE + "sur-rtl-david-lisnard-precise-son-projet-liberer-le-travail-sauver-notre-modele-social-et-restaurer-lautorite/", "choisir l'Assurance maladie comme guichet unique ou de recourir à un organisme d'assurance privé à but non lucratif", True, 'site_officiel', '2026-12-18')
# Contrepoint san11 (partage Sécurité sociale / complémentaires), ajouté le 25/12/2026
# −1 sur les deux : troisième option (guichet unique au choix, public ou privé), R4.
P['san11'] = (-1, P['san10'][1], "mettre fin à la double gestion administrative entre l'Assurance maladie et les complémentaires santé", True, 'site_officiel', '2026-12-18')
