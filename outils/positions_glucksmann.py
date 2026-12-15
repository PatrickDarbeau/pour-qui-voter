"""Positions de Raphaël Glucksmann (lot 7, étape 5) — BROUILLON à relire.

Sources (archivées le 12/11/2026) :
  - site de campagne https://glucks2027.fr : livret « Révolution écologique — les premiers 100 jours » (novembre 2026) ;
  - Place publique, son parti : projet « Acte I » (42 chantiers), page des combats, lettre aux Français, prises de position.
L'Acte I est le projet du parti, antérieur à la campagne : le livret de campagne est présenté comme une « première partie ».
Valeurs : 1 soutient · 0.5 soutient en partie · -1 s'oppose ; mesure absente = 0 (non trouvé).
"""
LIVRET = "https://glucks2027.fr/wp-content/uploads/2026/11/livret_progr_revolution_ecologique_2027.pdf"
ACTE1 = "https://place-publique.eu/document/6J8wjk3EW8dBCLwKxa7J96/projet-placepublique-acte1.pdf"
FRANCHISES = "https://place-publique.eu/posts/5alHI42mxxIp7GNFA9ImFX/franchises-medicales-s-lecornu-envoie-la-facture-du-deficit-aux-malades"

P = {
    "eco1": (0.5, LIVRET, "Notre contribution exceptionnelle pour l'investissement climatique sur les plus hauts patrimoines […] rapportera 50 milliards d'euros", True),
    "eco7": (1, ACTE1, "L'absence de conditionnement des aides publiques aux entreprises", True),
    "trav1": (0.5, ACTE1, "Augmenter le SMIC à 1600 euros net dans les deux ans qui suivent notre accession au pouvoir", True),
    "trav4": (-1, ACTE1, "Abroger la réforme Macron de l'assurance chômage, injuste et inefficace", False),
    "trav5": (1, ACTE1, "Abroger la réforme Macron de l'assurance chômage, injuste et inefficace", False),
    "trav7": (0.5, ACTE1, "Intégrer davantage les représentants des salariés dans les conseils d'administration des entreprises, dès 100 salariés", False),
    "trav9": (0.5, ACTE1, "Travailler à limiter les écarts de salaires dans une même entreprise", False),
    "retr1": (0.5, ACTE1, "La réforme de 2023 […] est injuste. Elle doit être abrogée. Mais cette abrogation n'est pas un horizon en soi", True),
    "retr2": (-1, ACTE1, "La réforme de 2023 […] est injuste. Elle doit être abrogée", False),
    "retr4": (-1, ACTE1, "La réforme de 2023 […] est injuste. Elle doit être abrogée", False),
    "san9": (1, FRANCHISES, "Place publique s'oppose avec force à ce type de mesures [hausse des franchises médicales]", True),
    "edu2": (0.5, ACTE1, "Revaloriser le salaire de tous les enseignants de manière continue et planifiée sur 5 ans", False),
    "edu4": (0.5, ACTE1, "Repenser en profondeur Parcoursup à travers une concertation", True),
    "cult6": (0.5, ACTE1, "Supprimer la part individuelle du pass Culture au profit du financement d'artistes intervenant en milieu scolaire", False),
    "cult7": (-1, ACTE1, "Supprimer la part individuelle du pass Culture", False),
    "cult9": (1, ACTE1, "Renforcer le statut des artistes-auteurs par une loi garantissant continuité de revenus et droits sociaux adaptés", False),
    "ecl1": (-1, LIVRET, "Le mix s'appuiera sur un déploiement massif des énergies renouvelables et la pérennisation de l'énergie nucléaire", False),
    "ecl10": (1, LIVRET, "Plus que doubler la production d'énergie renouvelable d'ici 2035", False),
    "ecl3": (1, ACTE1, "Étendre l'interdiction des vols intérieurs avec alternative ferroviaire viable", False),
    "ecl4": (1, LIVRET, "Dès les 100 premiers jours, nous mettrons fin aux exonérations fiscales sur le carburant pour les vols intérieurs", False),
    "agri1": (1, ACTE1, "Interdisant les pesticides les plus néfastes, glyphosate, néonicotinoïdes", False),
    "agri2": (-1, ACTE1, "Interdisant les pesticides les plus néfastes, glyphosate, néonicotinoïdes", True),
    "agri3": (1, ACTE1, "Garantir le revenu des agriculteurs par la mise en place de prix planchers rémunérateurs", False),
    "agri4": (1, ACTE1, "S'opposer aux traités comme le Mercosur", False),
    "agri5": (-1, ACTE1, "S'opposer aux traités comme le Mercosur", False),
    "agri6": (0.5, ACTE1, "Faire de la cantine le lieu d'accès universel à une alimentation saine, locale et bio", True),
    "agri8": (-1, ACTE1, "Refuser les méga-bassines au profit de solutions locales réfléchies avec les agriculteurs", False),
    "agri9": (1, ACTE1, "Refuser les méga-bassines", False),
    "log1": (1, ACTE1, "Encadrer les loyers dans les zones en grande tension", False),
    "log2": (-1, ACTE1, "Encadrer les loyers dans les zones en grande tension", False),
    "log3": (0.5, ACTE1, "Accélérer la construction de logements sociaux en réhaussant les objectifs nationaux annuels", False),
    "om4": (-1, ACTE1, "Flécher une part des revenus de l'octroi de mer vers des projets d'investissements locaux", True),
    "om5": (1, ACTE1, "Flécher une part des revenus de l'octroi de mer vers des projets d'investissements locaux", True),
    "om1": (0.5, ACTE1, "Plafonner les prix des biens de première nécessité et des produits essentiels", True),
    "num1": (1, ACTE1, "Interdire les réseaux sociaux pour les moins de 15 ans", False),
    "num6": (1, ACTE1, "Une hausse ciblée de la taxe GAFAM", False),
    "num7": (0.5, ACTE1, "Un plan national d'investissement dans les infrastructures algorithmiques d'intérêt général : logiciels libres", True),
    "sec7": (1, ACTE1, "Faire renaître une police de proximité moderne, ancrée localement", False),
    "sec8": (0.5, ACTE1, "Organiser une convention citoyenne sur la politique vis-à-vis des drogues, notamment la question de la légalisation du cannabis", True),
    "jus2": (1, ACTE1, "Déployer massivement la justice restaurative et les travaux d'intérêt général (TIG)", False),
    "imm4": (1, ACTE1, "Faciliter les démarches de régularisation des travailleurs sans papiers", False),
    "imm5": (-1, ACTE1, "Faciliter les démarches de régularisation des travailleurs sans papiers", False),
    "imm9": (0.5, ACTE1, "Mettre fin au système de la politique du chiffre sur les OQTF, et appliquer celles délivrées", True),
    "eu1": (1, ACTE1, "Prendre la tête de l'effort commun pour construire une puissance européenne digne de ce nom", False),
    "eu2": (-1, ACTE1, "Construire une puissance européenne digne de ce nom", True),
    "eu7": (-1, ACTE1, "Recréer un rite de passage républicain et universel autour de la majorité pour remplacer le service militaire", True),
    "ins1": (0.5, ACTE1, "Instaurer un droit d'initiative citoyenne, permettant de déclencher […] des référendums à l'échelle locale et nationale", True),
    "ins2": (1, ACTE1, "Instaurer immédiatement la proportionnelle", False),
    "ins10": (0.5, ACTE1, "Agir contre le pantouflage", True),
    "ins12": (1, ACTE1, "Instaurer la motion de censure « constructive » […] ce qui permettra de mettre fin au 49.3", False),
}


# --- Actualisation du 15/11/2026 -------------------------------------------------------------------------
# Relevé d'Hermès : docs/hermes/rapports/2026-11-15_positions-glucksmann.md (mode « complément »).
# Citations vérifiées mot pour mot dans la source par Claude le 26/11/2026 ; date de la source : 2026-11-15.
# Tuple : (valeur, URL, citation, à confirmer, type de source, date). Remplace l'entrée précédente s'il y en a une.
P.update({
    # Positions nouvelles
    'eco11': (0.5, 'https://glucks2027.fr/wp-content/uploads/2026/11/livret_progr_revolution_ecologique_2027.pdf', "notre contribution exceptionnelle pour l'investissement climatique sur les plus hauts patrimoines", True, 'programme_pdf', '2026-11-15'),
    'eco12': (-1, 'https://glucks2027.fr/wp-content/uploads/2026/11/livret_progr_revolution_ecologique_2027.pdf', "notre contribution exceptionnelle pour l'investissement climatique sur les plus hauts patrimoines", False, 'programme_pdf', '2026-11-15'),
    'eco13': (0.5, 'https://glucks2027.fr/wp-content/uploads/2026/11/livret_progr_revolution_ecologique_2027.pdf', 'des conditions de commande publique privilégiant les véhicules fabriqués en France ou en Europe', True, 'programme_pdf', '2026-11-15'),
    'eu10': (-1, 'https://place-publique.eu/document/6J8wjk3EW8dBCLwKxa7J96/projet-placepublique-acte1.pdf', 'nous assumerons un bond en avant de la construction politique européenne', True, 'programme_pdf', '2026-11-15'),
    'eu11': (1, 'https://glucks2027.fr/wp-content/uploads/2026/11/livret_progr_revolution_ecologique_2027.pdf', 'un grand emprunt pour le financement de la transition écologique au niveau européen', True, 'programme_pdf', '2026-11-15'),
    'ins15': (1, 'https://place-publique.eu/document/6J8wjk3EW8dBCLwKxa7J96/projet-placepublique-acte1.pdf', "Lancer en parallèle une grande convention citoyenne qui jettera les bases d'une assemblée constituante pour changer la Constitution", False, 'programme_pdf', '2026-11-15'),
    'ins16': (-1, 'https://place-publique.eu/document/6J8wjk3EW8dBCLwKxa7J96/projet-placepublique-acte1.pdf', 'une régénération constitutionnelle ensuite', True, 'programme_pdf', '2026-11-15'),
    'ecl2': (1, 'https://place-publique.eu/document/6J8wjk3EW8dBCLwKxa7J96/projet-placepublique-acte1.pdf', 'Conforter le rôle du nucléaire, énergie pilotable et décarbonée, en assurant la sûreté des centrales existantes et la construction à temps de nouvelles unités', False, 'programme_pdf', '2026-11-15'),
    'edu1': (0.5, 'https://place-publique.eu/document/6J8wjk3EW8dBCLwKxa7J96/projet-placepublique-acte1.pdf', "Réduire le nombre d'élèves par enseignant en primaire et l'expérimenter dans le second degré", False, 'programme_pdf', '2026-11-15'),
    'eu8': (1, 'https://place-publique.eu/document/6J8wjk3EW8dBCLwKxa7J96/projet-placepublique-acte1.pdf', "Augmenter drastiquement l'aide militaire à l'Ukraine qui est notre première ligne de défense", False, 'programme_pdf', '2026-11-15'),
    'soli2': (1, 'https://glucks2027.fr/wp-content/uploads/2026/11/livret_progr_revolution_ecologique_2027.pdf', 'nous verserons un chèque énergie de 500 euros pour six millions de familles', False, 'programme_pdf', '2026-11-15'),
    # « À confirmer » levé : source officielle trouvée
    'agri6': (0.5, 'https://place-publique.eu/document/6J8wjk3EW8dBCLwKxa7J96/projet-placepublique-acte1.pdf', "Faire de la cantine le lieu d'accès universel à une alimentation saine, locale et bio", False, 'programme_pdf', '2026-11-15'),
    'eco1': (0.5, 'https://glucks2027.fr/wp-content/uploads/2026/11/livret_progr_revolution_ecologique_2027.pdf', "notre contribution exceptionnelle pour l'investissement climatique sur les plus hauts patrimoines", False, 'programme_pdf', '2026-11-15'),
    'eu2': (-1, 'https://place-publique.eu/document/6J8wjk3EW8dBCLwKxa7J96/projet-placepublique-acte1.pdf', "attribuer à l'Union des ressources propres nouvelles", False, 'programme_pdf', '2026-11-15'),
    'eu7': (-1, 'https://place-publique.eu/document/6J8wjk3EW8dBCLwKxa7J96/projet-placepublique-acte1.pdf', 'Travailler à recréer un rite de passage républicain et universel autour de la majorité pour remplacer le service militaire', False, 'programme_pdf', '2026-11-15'),
    'imm9': (0.5, 'https://place-publique.eu/document/6J8wjk3EW8dBCLwKxa7J96/projet-placepublique-acte1.pdf', 'Mettre fin au système de la politique du chiffre sur les OQTF, et appliquer celles délivrées', False, 'programme_pdf', '2026-11-15'),
    'ins1': (0.5, 'https://place-publique.eu/document/6J8wjk3EW8dBCLwKxa7J96/projet-placepublique-acte1.pdf', "Instaurer un droit d'initiative citoyenne, permettant de déclencher des séquences démocratiques avec des référendums à l'échelle locale et nationale", False, 'programme_pdf', '2026-11-15'),
    'ins10': (0.5, 'https://place-publique.eu/document/6J8wjk3EW8dBCLwKxa7J96/projet-placepublique-acte1.pdf', 'Agir contre le pantouflage, renforcer la transparence comme la lutte contre la corruption', False, 'programme_pdf', '2026-11-15'),
    'num7': (0.5, 'https://place-publique.eu/document/6J8wjk3EW8dBCLwKxa7J96/projet-placepublique-acte1.pdf', "plan national d'investissement dans les infrastructures algorithmiques d'intérêt général : logiciels libres, données ouvertes, IA souveraine", False, 'programme_pdf', '2026-11-15'),
    'om1': (0.5, 'https://place-publique.eu/document/6J8wjk3EW8dBCLwKxa7J96/projet-placepublique-acte1.pdf', 'Plafonner les prix des biens de première nécessité et des produits essentiels', False, 'programme_pdf', '2026-11-15'),
    'om4': (-1, 'https://place-publique.eu/document/6J8wjk3EW8dBCLwKxa7J96/projet-placepublique-acte1.pdf', "Flécher une part des revenus de l'octroi de mer vers des projets d'investissements locaux", False, 'programme_pdf', '2026-11-15'),
    'san9': (1, 'https://place-publique.eu/posts/5alHI42mxxIp7GNFA9ImFX/franchises-medicales-s-lecornu-envoie-la-facture-du-deficit-aux-malades', "Place publique s'oppose avec force à ce type de mesures injustes et inefficaces", False, 'site_officiel', '2026-11-15'),
})
P.pop('sec8')  # retirée : convention citoyenne sur la légalisation : processus, pas une position (R1)

# --- Complément du 05/12/2026 (exécuté le 14/12, vérifié le 15/12/2026, citations retrouvées mot pour mot) ---
# trav1 laissée à 0,5 : le simulateur de campagne atteint +10 % net en ajoutant une baisse de CSG à la hausse du
# SMIC (+4,6 % brut seulement), comme pour Villepin (note n°15). eco14 à 1 : même lecture du « Buy European Act »
# que pour Tondelier et Villepin. eco13 : source du projet Acte I, « à confirmer » levé.
DEBAT = ("https://www.bfmtv.com/politique/elections/presidentielle/colere-lyceenne-retraites-guerre-en-ukraine-ce-qu-il-faut-"
         "retenir-du-dernier-debat-entre-les-candidats-de-la-primaire-sociale-democrate-sur-bfmtv_AN-202610040470.html")
CAPI = "Nous abrogerons la réforme injuste de 2023 et il n'y aura pas de capitalisation"
P.update({
    'retr5': (-1, DEBAT, CAPI, True, 'presse', '2026-10-04'),
    'retr6': (1, DEBAT, CAPI, True, 'presse', '2026-10-04'),
    'edu6': (1, "https://www.publicsenat.fr/actualites/politique/fiscalite-ecole-immigration-ce-que-propose-raphael-glucksmann",
             "Tous les jeunes Français et toutes les jeunes Françaises consacreront dix mois de leur vie à la nation.", True, 'presse', '2026-08-24'),
    'eco13': (0.5, ACTE1, "en orientant la commande publique française avec des critères durables et souverains et un indice d'achat local", False, 'programme_pdf', '2026-10-15'),
    'eco14': (1, ACTE1, "Porter une loi « Acheter européen » […] pour prioriser les productions européennes dans les marchés publics", True, 'programme_pdf', '2026-10-15'),
})
