"""Positions de Jean-Luc Mélenchon (lot 7, étape 5) — BROUILLON à relire.

Source : livre-programme « L'Avenir en commun » (6e édition, 2026), publié en ligne
chapitre par chapitre sur https://melenchon2027.fr/programme/livre/ (archivé le 12/11/2026).
Chaque position renvoie au chapitre et cite un court extrait.
Valeurs : 1 soutient · 0.5 soutient en partie · 0 ne se prononce pas (non trouvé) · -1 s'oppose.
Une mesure absente de ce fichier vaut 0 (aucun passage trouvé dans le programme).
"""
L = "https://melenchon2027.fr/programme/livre/"
ECO, SEC, BIF, FUT, REP, MON, INTRO = (L + "une-economie-au-service-des-besoins/chapitre2", L + "mettre-en-securite-sociale/chapitre1",
                                       L + "pour-une-bifurcation-ecologique-et-sociale/chapitre3", L + "le-gout-du-futur-aux-nouvelles-frontieres-de-l-humanite/",
                                       L + "fonder-la-6e-republique/", L + "un-monde-ordonne/chapitre1", L + "introduction")

# mesure : (valeur, source, citation courte, à confirmer)
P = {
    "eco3": (1, ECO, "Instaurer un impôt universel sur les entreprises […] et sur les revenus des particuliers pour lutter contre l'évasion fiscale", False),
    "eco5": (-1, ECO, "Remplacer la CVAE par un nouvel impôt sur les entreprises, dont la progressivité sera fonction du chiffre d'affaires", True),
    "eco7": (1, INTRO, "Pas d'arrosage d'aides publiques sans contreparties écologiques et sociales", False),
    "eco8": (-1, INTRO, "Pas d'arrosage d'aides publiques sans contreparties écologiques et sociales", False),
    "eco9": (-1, MON, "La suspension pour tous des règles budgétaires des 3 % de déficit", False),
    "eco10": (1, "https://melenchon2027.fr/programme/decouvrir/", "D'immenses investissements productifs sont nécessaires […] la droite brandit la dette pour justifier son inaction", False),
    "trav1": (1, ECO, "Porter immédiatement le SMIC mensuel à 1 700 euros net", False),
    "trav2": (0.5, SEC, "Passer aux 32 heures dans les métiers pénibles ou de nuit et favoriser leur généralisation par la négociation collective", False),
    "trav3": (-1, SEC, "Rétablir immédiatement la durée légale hebdomadaire du temps de travail à 35 heures", False),
    "trav4": (-1, SEC, "Rétablir une assurance chômage protectrice", False),
    "trav5": (1, SEC, "Rétablir une assurance chômage protectrice", False),
    "trav6": (1, ECO, "Indexer les salaires sur l'inflation dans le privé comme dans la fonction publique", False),
    "trav8": (-1, SEC, "En majorant les heures supplémentaires, cotisations incluses, à 25 % pour les quatre premières et 50 % au-delà", True),
    "trav9": (1, ECO, "Fixer un salaire maximal autorisé pour limiter l'écart de 1 à 20", False),
    "retr1": (1, SEC, "Abroger la réforme Macron passant l'âge de départ à la retraite à 64 ans, puis abaisser l'âge de départ", False),
    "retr2": (-1, SEC, "Abroger la réforme Macron passant l'âge de départ à la retraite à 64 ans", False),
    "retr3": (1, SEC, "Restaurer le droit à la retraite à 60 ans à taux plein pour 40 annuités de cotisations", False),
    "retr4": (-1, SEC, "Abroger la réforme Macron passant l'âge de départ à la retraite à 64 ans", False),
    "retr5": (-1, SEC, "Supprimer les avantages fiscaux de la retraite par capitalisation pour financer le système par répartition", False),
    "retr6": (1, SEC, "Supprimer les avantages fiscaux de la retraite par capitalisation pour financer le système par répartition", False),
    "retr7": (1, SEC, "Porter, a minima, toutes les pensions pour une carrière complète […] au niveau du SMIC revalorisé", False),
    "retr8": (1, L + "mettre-en-securite-sociale/chapitre3", "Réinstaurant les facteurs de risques supprimés par Macron en 2017", False),
    "san1": (1, "https://melenchon2027.fr/programme/plans-thematiques/sante/", "Plan de recrutement pluriannuel pour avoir 100 000 soignant·es et médecins supplémentaires à l'hôpital", False),
    "san2": (0.5, FUT + "chapitre4", "Actionner tous les leviers contre les déserts médicaux", True),
    "san4": (1, SEC, "Garantir le zéro reste à charge", False),
    "san5": (-1, SEC, "Intégrer l'aide médicale d'État (AME) au régime général de la Sécurité sociale […] et renforcer sa couverture", False),
    "san6": (1, SEC, "Intégrer l'aide médicale d'État (AME) au régime général de la Sécurité sociale […] et renforcer sa couverture", False),
    "san7": (1, L + "mettre-en-securite-sociale/chapitre2", "Ajouter dans la Constitution le droit de mourir dans la dignité (y compris avec assistance)", False),
    "san8": (-1, L + "mettre-en-securite-sociale/chapitre2", "Le droit de mourir dans la dignité (y compris avec assistance) et l'accès garanti à des soins palliatifs", False),
    "san9": (1, SEC, "Garantir le zéro reste à charge en supprimant les franchises médicales", False),
    "soli1": (1, ECO, "Bloquer et encadrer les prix des produits de première nécessité (alimentation, énergie, carburant)", False),
    "soli2": (-1, ECO, "Bloquer et encadrer les prix des produits de première nécessité (alimentation, énergie, carburant)", True),
    "soli6": (0.5, L + "mettre-en-securite-sociale/chapitre2", "Financer l'autonomie des jeunes […] grâce à la garantie d'autonomie", False),
    "soli7": (1, L + "mettre-en-securite-sociale/chapitre2", "Revalorisant l'allocation aux adultes handicapés (AAH) à hauteur du SMIC", False),
    "soli8": (1, ECO, "Bloquer et encadrer les prix des produits de première nécessité (alimentation, énergie, carburant)", False),
    "edu1": (1, FUT + "chapitre2", "Réduire partout les effectifs par classe pour faire mieux que la moyenne européenne de 19 élèves", False),
    "edu2": (0.5, FUT + "chapitre2", "Revaloriser l'ensemble des personnels de l'Éducation nationale", True),
    "edu3": (-1, FUT + "chapitre2", "Mettre fin à l'expérimentation de l'uniforme", False),
    "edu4": (1, FUT + "chapitre2", "Garantir à tous les bacheliers l'accès sans sélection […] en démantelant le système Parcoursup", False),
    "edu5": (-1, FUT + "chapitre2", "Garantir à tous les bacheliers l'accès sans sélection à la formation de leur choix", False),
    "edu6": (-1, FUT + "chapitre2", "Le service national universel (SNU) […] a été aussi coûteux qu'inutile", False),
    "edu7": (1, FUT + "chapitre2", "Appliquer un malus au financement public des établissements privés sous contrat", False),
    "edu8": (-1, FUT + "chapitre2", "Abolir les privilèges de l'enseignement privé", False),
    "edu9": (1, FUT + "chapitre2", "La gratuité […] y compris de la cantine, du transport, des activités périscolaires", False),
    "cult2": (-1, REP + "chapitre1", "Garantir l'indépendance, le pluralisme et le financement de l'audiovisuel public", False),
    "cult3": (1, REP + "chapitre1", "Instaurant une contribution audiovisuelle dédiée, universelle et progressive", False),
    "cult4": (1, REP + "chapitre1", "Démanteler les empires médiatiques des milliardaires. Adopter une loi anti-concentration dans les médias", False),
    "cult5": (-1, REP + "chapitre1", "Élargir les règles anti-concentration", False),
    "cult6": (0.5, FUT + "chapitre3", "Réorientant les moyens du pass Culture vers des projets collectifs à l'école", False),
    "cult7": (-1, FUT + "chapitre3", "Réorientant les moyens du pass Culture vers des projets collectifs à l'école", False),
    "cult8": (1, FUT + "chapitre3", "Étendre la gratuité à tous les musées et les bibliothèques", False),
    "cult9": (0.5, FUT + "chapitre3", "Améliorer le régime des intermittents du spectacle […] et l'étendre aux autres professions", False),
    "ecl1": (1, BIF, "Le nucléaire n'est pas non plus une solution d'avenir", False),
    "ecl2": (-1, BIF, "Le nucléaire n'est pas non plus une solution d'avenir", False),
    "ecl3": (1, BIF, "Supprimer les lignes aériennes intérieures quand l'alternative en train est inférieure à quatre heures", False),
    "ecl4": (1, L + "pour-une-bifurcation-ecologique-et-sociale/chapitre2", "Mettre fin aux niches fiscales sur le kérosène", False),
    "ecl5": (1, MON, "La sortie coordonnée du marché européen de l'énergie", False),
    "ecl6": (-1, MON, "La sortie coordonnée du marché européen de l'énergie", False),
    "ecl7": (0.5, BIF, "Créer un pôle public de l'énergie en lien avec des coopératives locales et EDF, et en renationalisant Engie", False),
    "ecl8": (-1, BIF, "Créer un pôle public de l'énergie […] en renationalisant Engie", True),
    "ecl9": (-1, FUT + "chapitre5", "Déployer l'éolien en mer […] pour atteindre au moins 45 gigawatts", False),
    "ecl10": (1, BIF, "Organiser le 100 % d'énergies renouvelables", False),
    "agri1": (1, FUT + "chapitre1", "Interdire immédiatement les plus dangereux (glyphosate, néonicotinoïdes)", False),
    "agri2": (-1, FUT + "chapitre1", "Interdire immédiatement les plus dangereux (glyphosate, néonicotinoïdes)", False),
    "agri3": (1, BIF, "Instaurant des prix planchers pour les agriculteurs", False),
    "agri4": (1, FUT + "chapitre1", "Rompre avec les accords internationaux qui augmentent la déforestation […] : Mercosur", False),
    "agri5": (-1, FUT + "chapitre1", "Rompre avec les accords internationaux […] : Mercosur", False),
    "agri6": (1, FUT + "chapitre4", "Porter l'alimentation dans la restauration collective et scolaire à 100 % biologique et locale", False),
    "agri7": (1, BIF, "Interdire les fermes-usines", False),
    "agri8": (-1, FUT + "chapitre1", "Instaurant un moratoire immédiat sur les méga-bassines", False),
    "agri9": (1, FUT + "chapitre1", "Instaurant un moratoire immédiat sur les méga-bassines", False),
    "log1": (1, REP + "chapitre3", "[Encadrer les loyers] à la baisse dans les grandes villes", True),
    "log2": (-1, REP + "chapitre3", "[Encadrer les loyers] à la baisse dans les grandes villes", True),
    "log3": (1, REP + "chapitre3", "Produire 200 000 logements publics par an", False),
    "log4": (-1, REP + "chapitre3", "Rehausser le seuil de logements sociaux à 30 % dans les villes (loi SRU)", False),
    "log5": (1, REP + "chapitre3", "Aggraver les sanctions contre les communes hors la loi", False),
    "log6": (1, BIF, "Renationaliser les autoroutes en revenant sur les hausses de prix passées", False),
    "log7": (-1, BIF, "Renationaliser les autoroutes", False),
    "log8": (1, FUT + "chapitre4", "Un service public de santé de proximité à moins de 30 minutes de chaque Français", False),
    "om1": (1, REP + "chapitre3", "Un encadrement des prix et des marges sur les produits de première nécessité pour lutter contre la vie chère", False),
    "om2": (0.5, REP + "chapitre1", "Organiser l'accession de la Kanaky-Nouvelle-Calédonie à l'indépendance au 1er janvier 2028", True),
    "om6": (1, FUT + "chapitre1", "Reconnaître le statut de crise sanitaire et écologique concernant l'eau potable [Guadeloupe, Martinique]", False),
    "om7": (-1, L + "mettre-en-securite-sociale/chapitre4", "Garantir le droit du sol intégral […] le rétablir sur l'ensemble du territoire national", False),
    "om9": (1, REP + "chapitre3", "Contrôler le prix des billets d'avion entre les Outre-mer et l'Hexagone", False),
    "num4": (1, REP + "chapitre2", "Interdire la reconnaissance faciale […] dans les espaces publics", False),
    "num5": (-1, REP + "chapitre2", "Interdire la reconnaissance faciale […] dans les espaces publics", False),
    "num7": (1, FUT + "chapitre7", "Généraliser l'usage des logiciels libres dans les administrations publiques", False),
    "num9": (1, FUT + "chapitre7", "Garantir l'hébergement des données des services publics […] sur des serveurs publics situés en France", False),
    "sec2": (1, REP + "chapitre2", "Supprimer l'IGPN et l'IGGN et les remplacer par une autorité indépendante", False),
    "sec3": (-1, REP + "chapitre2", "Supprimer l'IGPN et l'IGGN et les remplacer par une autorité indépendante", False),
    "sec4": (-1, REP + "chapitre2", "Refuser la loi dite « permis de tuer XXL » instaurant une présomption de légitime défense pour les policiers", False),
    "sec5": (1, REP + "chapitre2", "Refuser la loi […] instaurant une présomption de légitime défense pour les policiers", False),
    "sec7": (1, REP + "chapitre2", "Rétablir la police de proximité comme pilier du service public", False),
    "sec8": (1, FUT + "chapitre4", "Légaliser et encadrer par un monopole d'État la consommation, la production et la vente de cannabis", False),
    "sec9": (-1, FUT + "chapitre4", "Légaliser et encadrer par un monopole d'État […] le cannabis", False),
    "jus2": (0.5, REP + "chapitre2", "Sortir de la logique du tout carcéral", False),
    "jus5": (-1, REP + "chapitre2", "Sortir de la logique du tout carcéral […] mécanisme contraignant de régulation carcérale", True),
    "jus6": (-1, L + "mettre-en-securite-sociale/chapitre2", "Revenir sur toutes les mesures qui alignent la justice des mineurs sur celle des adultes", False),
    "jus7": (1, L + "mettre-en-securite-sociale/chapitre2", "Rétablir les principes de l'ordonnance de février 1945 de primauté de l'action éducative", False),
    "imm2": (-1, L + "mettre-en-securite-sociale/chapitre4", "Garantir le droit du sol intégral à tous les enfants nés en France", False),
    "imm3": (1, L + "mettre-en-securite-sociale/chapitre4", "Garantir le droit du sol intégral à tous les enfants nés en France", False),
    "imm4": (1, L + "un-monde-ordonne/chapitre3", "Régulariser les travailleurs, étudiants, parents d'enfants scolarisés sans papiers", False),
    "imm5": (-1, L + "un-monde-ordonne/chapitre3", "Régulariser les travailleurs, étudiants, parents d'enfants scolarisés sans papiers", False),
    "ins1": (1, REP + "chapitre1", "Instaurer le référendum d'initiative citoyenne (RIC)", False),
    "ins2": (1, REP + "chapitre1", "Élire l'Assemblée nationale au scrutin proportionnel", False),
    "ins3": (0.5, REP + "chapitre1", "Reconnaître le vote blanc […] et instaurer un seuil de votes exprimés pour valider une élection", False),
    "ins5": (1, INTRO, "Les référendums citoyens, dont celui permettant de révoquer un élu, du conseiller municipal au président", False),
    "ins6": (-1, INTRO, "Révoquer un élu, du conseiller municipal au président", False),
    "ins10": (1, REP + "chapitre1", "Interdire le pantouflage", False),
    "ins11": (-1, REP + "chapitre1", "Interdire le pantouflage", False),
    "ins12": (1, REP + "chapitre1", "Abolir les procédures de « votes forcés » du Parlement comme l'article 49.3", False),
}


# --- Actualisation du 15/11/2026 -------------------------------------------------------------------------
# Relevé d'Hermès : docs/hermes/rapports/2026-11-15_positions-melenchon.md (mode « complément »).
# Citations vérifiées mot pour mot dans la source par Claude le 26/11/2026 ; date de la source : 2026-11-15.
# Tuple : (valeur, URL, citation, à confirmer, type de source, date). Remplace l'entrée précédente s'il y en a une.
P.update({
    # Positions nouvelles
    'eco11': (1, 'https://melenchon2027.fr/programme/livre/une-economie-au-service-des-besoins/chapitre2', "Introduire une garantie d'impôt de 2 % sur le patrimoine des centimillionaires, dite « taxe Zucman »", False, 'site_officiel', '2026-11-15'),
    'eco12': (-1, 'https://melenchon2027.fr/programme/livre/une-economie-au-service-des-besoins/chapitre2', "Rétablir et renforcer l'impôt de solidarité sur la fortune (ISF) incluant un volet climatique visant à taxer les gros pollueurs", False, 'site_officiel', '2026-11-15'),
    'eco13': (1, 'https://melenchon2027.fr/programme/livre/pour-une-bifurcation-ecologique-et-sociale/chapitre2', "Établir des critères de localisation de l'activité pour la commande publique nationale et locale", False, 'site_officiel', '2026-11-15'),
    'eco14': (-1, 'https://melenchon2027.fr/programme/livre/pour-une-bifurcation-ecologique-et-sociale/chapitre2', "Établir des critères de localisation de l'activité pour la commande publique nationale et locale", True, 'site_officiel', '2026-11-15'),
    'ecl11': (-1, 'https://melenchon2027.fr/programme/plans-investissement/automobile/', "c'est donc la quasi-intégralité de la production des 700 000 voitures thermiques et hybrides fabriquées chaque année qu'il faudra convertir à l'électrique d'ici 2032", True, 'site_officiel', '2026-11-15'),
    'ecl12': (1, 'https://melenchon2027.fr/programme/plans-investissement/automobile/', "c'est donc la quasi-intégralité de la production des 700 000 voitures thermiques et hybrides fabriquées chaque année qu'il faudra convertir à l'électrique d'ici 2032", True, 'site_officiel', '2026-11-15'),
    'sec10': (0.5, 'https://melenchon2027.fr/programme/livre/le-gout-du-futur-aux-nouvelles-frontieres-de-l-humanite/chapitre4', "engager une politique de réduction des risques plutôt que de continuer une politique de répression des consommateurs […] Confier le pilotage de la politique de lutte contre les drogues au ministère de la Santé et non plus de l'Intérieur", True, 'site_officiel', '2026-11-15'),
    'sec11': (-1, 'https://melenchon2027.fr/programme/livre/le-gout-du-futur-aux-nouvelles-frontieres-de-l-humanite/chapitre4', 'engager une politique de réduction des risques plutôt que de continuer une politique de répression des consommateurs', True, 'site_officiel', '2026-11-15'),
    'eu10': (-1, 'https://melenchon2027.fr/programme/livre/un-monde-ordonne/chapitre1', "la France ne sortira ni de l'Union, ni de la zone euro", False, 'site_officiel', '2026-11-15'),
    'eu11': (1, 'https://melenchon2027.fr/programme/livre/un-monde-ordonne/chapitre1', "la France ne sortira ni de l'Union, ni de la zone euro", False, 'site_officiel', '2026-11-15'),
    'ins13': (1, 'https://www.publicsenat.fr/actualites/politique/exclusif-le-temps-passe-et-gerard-larcher-ne-se-bonifie-pas-le-coup-de-griffe-de-jean-luc-melenchon-au-president-du-senat', 'dont le programme présidentiel prévoit la suppression du Sénat', True, 'presse', '2026-11-15'),
    'ins14': (-1, 'https://www.publicsenat.fr/actualites/politique/exclusif-le-temps-passe-et-gerard-larcher-ne-se-bonifie-pas-le-coup-de-griffe-de-jean-luc-melenchon-au-president-du-senat', 'dont le programme présidentiel prévoit la suppression du Sénat', True, 'presse', '2026-11-15'),
    'ins15': (1, 'https://melenchon2027.fr/programme/livre/fonder-la-6e-republique/chapitre1', 'Convoquer une Constituante pour passer à la 6e République', False, 'site_officiel', '2026-11-15'),
    'ins16': (-1, 'https://melenchon2027.fr/programme/livre/fonder-la-6e-republique/chapitre1', 'La Ve République a fait son temps. […] sera soumis à référendum', False, 'site_officiel', '2026-11-15'),
    'eco1': (1, 'https://melenchon2027.fr/programme/livre/une-economie-au-service-des-besoins/chapitre2', "Rétablir et renforcer l'impôt de solidarité sur la fortune (ISF) incluant un volet climatique", False, 'site_officiel', '2026-11-15'),
    'eco6': (0.5, 'https://melenchon2027.fr/programme/livre/une-economie-au-service-des-besoins/chapitre2', 'Rendre obligatoire la publication du montant des aides publiques perçues par les plus grandes entreprises', False, 'site_officiel', '2026-11-15'),
    'eu1': (0.5, 'https://melenchon2027.fr/programme/livre/un-monde-ordonne/chapitre1', "La mise en place de règles d'harmonisation sociale, fiscale et écologique à l'intérieur de l'Union", False, 'site_officiel', '2026-11-15'),
    'eu2': (0.5, 'https://melenchon2027.fr/programme/livre/un-monde-ordonne/chapitre1', 'La souveraineté budgétaire des parlements nationaux', False, 'site_officiel', '2026-11-15'),
    'eu3': (-1, 'https://melenchon2027.fr/programme/livre/un-monde-ordonne/chapitre1', "la France ne sortira ni de l'Union, ni de la zone euro", False, 'site_officiel', '2026-11-15'),
    'eu4': (1, 'https://melenchon2027.fr/programme/livre/un-monde-ordonne/chapitre2', "Se retirer immédiatement du commandement intégré de l'OTAN puis, par étapes, de l'organisation elle-même", True, 'site_officiel', '2026-11-15'),
    'eu5': (-1, 'https://melenchon2027.fr/programme/livre/un-monde-ordonne/chapitre2', "Se retirer immédiatement du commandement intégré de l'OTAN puis, par étapes, de l'organisation elle-même", True, 'site_officiel', '2026-11-15'),
    'eu7': (0.5, 'https://melenchon2027.fr/programme/livre/le-gout-du-futur-aux-nouvelles-frontieres-de-l-humanite/chapitre2', "un service citoyen obligatoire avant l'âge de 25 ans […] comprend également une formation militaire initiale (avec droit d'objection de conscience)", True, 'site_officiel', '2026-11-15'),
    'eu9': (0.5, 'https://melenchon2027.fr/programme/livre/un-monde-ordonne/chapitre2', "En Ukraine, agir pour créer un cadre diplomatique permettant d'obtenir un cessez-le-feu, le retrait des troupes russes et l'ouverture de négociations", True, 'site_officiel', '2026-11-15'),
    'ins4': (-1, 'https://melenchon2027.fr/programme/livre/fonder-la-6e-republique/chapitre1', 'instaurer un seuil de votes exprimés pour valider une élection', True, 'site_officiel', '2026-11-15'),
    # Corrections de valeur
    'san2': (1, 'https://melenchon2027.fr/programme/livre/le-gout-du-futur-aux-nouvelles-frontieres-de-l-humanite/chapitre4', "Réguler l'installation des médecins", False, 'site_officiel', '2026-11-15'),
    'edu6': (0.5, 'https://melenchon2027.fr/programme/livre/le-gout-du-futur-aux-nouvelles-frontieres-de-l-humanite/chapitre2', "nous proposons à la place un service citoyen obligatoire avant l'âge de 25 ans", False, 'site_officiel', '2026-11-15'),
})

# --- Complément du 05/12/2026 (exécuté le 15/12, vérifié le 15/12/2026, citations retrouvées mot pour mot) ---
# Écartée : imm9 (la citation de 20 Minutes porte sur les personnes renvoyées par le Royaume-Uni, pas sur les OQTF).
# « À confirmer » levés quand la source officielle énonce directement la position (ecl8, edu2, eu4, eu5, log1, log2,
# trav8) ; maintenus pour les positions déduites (eco5, eco14, eu9, ins4, jus5, om2, sec10, sec11, soli2).
# eu7 : seconde partie de la citation disparue de la page, remplacée.
L6 = L + "fonder-la-6e-republique/chapitre"
SECU = L + "mettre-en-securite-sociale/chapitre"
FUT2 = L + "le-gout-du-futur-aux-nouvelles-frontieres-de-l-humanite/chapitre"
ECO1 = L + "une-economie-au-service-des-besoins/chapitre"
OTAN = "Se retirer immédiatement du commandement intégré de l'OTAN puis, par étapes, de l'organisation elle-même"
LOY = "Geler les loyers le temps de déployer un encadrement des loyers partout sur le territoire et à la baisse dans les grandes villes"
RSA = ("Nous abrogeons les dispositions de la loi pour le plein emploi qui conditionnent le RSA à une durée minimale d'activité "
       "et renforcent les sanctions contre les allocataires")
P.update({
    'eco2': (-1, ECO1 + "2", "Rétablir et renforcer l'impôt de solidarité sur la fortune (ISF) incluant un volet climatique visant à taxer les gros pollueurs", True, 'site_officiel', '2026-11-06'),
    'trav7': (1, ECO1 + "1", "Renforcer la représentation des salariés dans les instances de décision des grandes entreprises à hauteur d'un tiers au moins", False, 'site_officiel', '2026-11-06'),
    'soli4': (-1, SECU + "1", "Abroger la loi dite « France Travail » et l'obligation de réaliser 15 heures d'activité hebdomadaire contre un revenu de remplacement", False, 'site_officiel', '2026-11-06'),
    'soli5': (1, "https://melenchon2027.fr/plans-thematiques/pauvrete/", RSA, False, 'site_officiel', '2026-11-16'),
    'cult1': (1, FUT2 + "3", "Porter la dépense publique consacrée à l'art, à la culture et à la création à 1 % du produit intérieur brut (PIB) par an", False, 'site_officiel', '2026-11-06'),
    'om3': (-1, L6 + "1", "Organiser une conférence sur l'avenir institutionnel des territoires insulaires et éloignés", True, 'site_officiel', '2026-11-06'),
    'om8': (0.5, SECU + "4", "Garantir le droit du sol intégral à tous les enfants nés en France, le rétablir sur l'ensemble du territoire national", True, 'site_officiel', '2026-11-06'),
    'num1': (-1, "https://melenchon2027.fr/plans-thematiques/enfance/", "Le numérique est un espace où les enfants sont exposés à des risques, mais la solution ne peut en aucun cas être de les exclure", False, 'site_officiel', '2026-11-19'),
    'jus8': (0.5, L6 + "2", "Planifier des moyens pour la justice et recruter davantage de fonctionnaires : magistrats, greffiers, agents de la protection judiciaire de la jeunesse", False, 'site_officiel', '2026-11-06'),
    'eu8': (0.5, "https://lafranceinsoumise.fr/2026/11/09/mise-au-point-sur-la-position-de-la-france-insoumise-et-son-candidat-sur-la-guerre-en-ukraine/",
            "Les seules exceptions, assumées, renvoient aux votes impliquant la livraison de missiles longue portée", False, 'site_officiel', '2026-11-09'),
    'ins7': (0.5, L6 + "1", "Faire appliquer la loi rendant inéligible toute personne condamnée pour corruption", False, 'site_officiel', '2026-11-06'),
    # « À confirmer » levés (source officielle directe)
    'ecl8': (-1, L + "pour-une-bifurcation-ecologique-et-sociale/chapitre3", "Annuler la libéralisation du marché de l'électricité et du gaz", False, 'site_officiel', '2026-11-06'),
    'edu2': (0.5, ECO1 + "2", "Revaloriser la valeur du point d'indice des fonctionnaires de 10 %", False, 'site_officiel', '2026-11-06'),
    'eu4': (1, L + "un-monde-ordonne/chapitre2", OTAN, False, 'site_officiel', '2026-11-06'),
    'eu5': (-1, L + "un-monde-ordonne/chapitre2", OTAN, False, 'site_officiel', '2026-11-06'),
    'log1': (1, L6 + "3", LOY, False, 'site_officiel', '2026-11-06'),
    'log2': (-1, L6 + "3", LOY, False, 'site_officiel', '2026-11-06'),
    'trav8': (-1, SECU + "1", "en majorant les heures supplémentaires, cotisations incluses, à 25 % pour les quatre premières", False, 'site_officiel', '2026-11-06'),
    'eu7': (0.5, FUT2 + "2", "Nous proposons à la place un service citoyen obligatoire avant l'âge de 25 ans, rémunéré au SMIC revalorisé pendant neuf mois", True, 'site_officiel', '2026-11-06'),
})

# --- Mesure san10 (100 % Sécu) ajoutée au catalogue le 25/12/2026 ---
P['san10'] = (1, "https://melenchon2027.fr/programme/livre/mettre-en-securite-sociale/chapitre1", "Instaurer le « 100 % Sécu » en remboursant à 100 % les soins de santé prescrits et en intégrant les assurances maladie complémentaires dans la Sécurité sociale", False)
# Contrepoint san11 (partage Sécurité sociale / complémentaires), ajouté le 25/12/2026
P['san11'] = (-1, P['san10'][1], P['san10'][2], True)  # miroir de san10

# --- Mesures san7/san8 et sec4/sec5 reformulées le 25/12/2026 (lois promulguées) ---
# « Refuser la loi » date d'avant la promulgation : abrogation déduite, à revérifier dans le programme.
P['sec5'] = P['sec5'][:3] + (True,) + P['sec5'][4:]
