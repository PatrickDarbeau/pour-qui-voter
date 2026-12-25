"""Positions de Dominique de Villepin (lot 7, étape 5) — BROUILLON à relire.

Source : programme « Réussir à nouveau » de La France humaniste (258 propositions en 25 chapitres,
publié le 20/11/2026), https://lafrancehumaniste.fr/programme/reussir-a-nouveau/ ; premier relevé d'Hermès
du 28/11/2026, vérifié mot pour mot le 29/11/2026 (note n°15).
Valeurs : 1 soutient · 0.5 soutient en partie · -1 s'oppose ; mesure absente = 0 (non trouvé).
"""
B = "https://lafrancehumaniste.fr/programme/reussir-a-nouveau/chapitre-"
C1, C2, C3, C5, C6, C8, C9, C10, C11, C12, C13, C15, C16, C20, C22, C23, C24, C25 = (
    B + f"{n}.html" for n in (1, 2, 3, 5, 6, 8, 9, 10, 11, 12, 13, 15, 16, 20, 22, 23, 24, 25))
S, D = "site_officiel", "2026-11-20"
AGE = "Chacun part à l'âge qu'il souhaite en fonction d'une formule de calcul universelle"
CAPI = "un étage de solidarité nationale sous forme d'une retraite par capitalisation publique à rendement fixe dans le cadre du Fonds France"
RAC = "Plafonner le montant du reste à charge annuel des assurés selon leur niveau de revenu"
CARB = "Le prix du carburant sera plafonné à 2,50 euros par litre, par une réduction des accises en cas de dépassement"
BUY = "Défendre un « Buy European Act » pour permettre l'orientation de la commande publique en fonction de critères de souveraineté et de durabilité"
PREF = "ni des préférences nationales qui changeraient le régime mais n'en ont pas, en réalité les moyens légaux"
BLANC = "assorti d'une reconnaissance et d'une comptabilisation du vote blanc qui à hauteur de 50 % oblige à organiser une nouvelle élection"
UKR = "une pérennisation de l'effort de soutien financier et de défense à l'Ukraine"

# --- Premier relevé du 28/11/2026 (programme « Réussir à nouveau ») ---
P = {
    # Économie et fiscalité
    "eco1": (1, C1, "En rétablissant l'Impôt sur la Fortune, suivant un barème proche de celui de 2016", False, S, D),
    "eco2": (-1, C5, "un impôt unique sur le patrimoine intégrant un rétablissement des barèmes de l'Impôt sur la Fortune", False, S, D),
    "eco5": (1, C23, "Supprimer les impôts de production dans le cadre de la simplification fiscale", False, S, D),
    "eco7": (0.5, C23, "intégrant l'ensemble des aides à l'entreprise et les conditionnant à des engagements sociaux, économiques et environnementaux", False, S, D),
    "eco9": (1, C1, "En dessinant une trajectoire réaliste pour passer sous les 3 % de déficits en 2031 (à 2,9 %)", False, S, D),
    "eco10": (-1, C1, "En fixant par loi organique une règle pluriannuelle pour les déficits", True, S, D),  # déduite
    "eco11": (0.5, C1, "un impôt unique sur le patrimoine qui visera à assurer la contribution des 1 % les plus riches", True, S, D),  # ISF, pas un impôt minimal
    "eco13": (0.5, C10, BUY, True, S, D),   # préférence européenne, pas française
    "eco14": (1, C10, BUY, True, S, D),     # ouverte aux entreprises européennes (comme Tondelier)
    # Travail
    "trav6": (0.5, C6, "en réindexant le point d'indice sur l'inflation", True, S, D),  # fonction publique seulement
    "trav7": (0.5, C16, "en réservant 30 % des sièges dans les conseils d'administration des entreprises de plus de 1 000 salariés", False, S, D),
    # Retraites : troisième option (aucun âge légal)
    "retr1": (-1, C16, AGE, False, S, D),
    "retr2": (-1, C16, AGE, False, S, D),
    "retr3": (-1, C16, AGE, False, S, D),
    "retr4": (-1, C16, AGE, False, S, D),
    "retr5": (1, C16, CAPI, False, S, D),
    "retr6": (-1, C16, CAPI, False, S, D),
    "retr8": (0.5, C16, "La pénibilité, les écarts d'espérance de vie suivant les voies professionnelles sont pris en compte de façon transparente par des points additionnels", True, S, D),
    "retr9": (0.5, C16, "un étage de solidarité professionnelle, majoritaire, par points, fidèle au principe de la retraite par répartition et géré par les partenaires sociaux", False, S, D),
    # Santé
    "san4": (0.5, C13, RAC, True, S, D),   # déduite
    "san8": (0.5, C15, "Généraliser la possibilité d'une prise en charge palliative de qualité pour toutes les personnes en fin de vie", False, S, D),
    "san9": (0.5, C13, RAC, True, S, D),   # déduite
    # Solidarités
    "soli1": (1, C1, CARB, False, S, D),
    "soli2": (-1, C1, CARB, False, S, D),
    # Éducation
    "edu1": (0.5, C20, "garantissant des classes à plus faibles effectifs là où la priorité sociale est la plus grande", True, S, D),
    "edu2": (0.5, C20, "Revaloriser les métiers pédagogiques d'au moins 10 %", False, S, D),
    "edu4": (-1, C20, "la plateforme Parcoursup sera recalibrée en instrument d'aide à la décision à disposition des conseillers d'orientation", False, S, D),
    "edu8": (0.5, C20, "Le privé, largement financé sur fonds publics, doit prendre toute sa part de la mixité sociale", False, S, D),
    "num8": (1, C20, "l'interdiction effective des téléphones portables dans l'enceinte des établissements", False, S, D),
    # Culture et médias
    "cult3": (1, C3, "Allouer une fraction constante de 4 % de l'impôt sur le revenu au financement de l'audiovisuel public", False, S, D),
    "cult4": (0.5, C3, "Contrôler les entreprises multimédia par la refonte des seuils de concentration sectoriels", False, S, D),
    "cult9": (0.5, C24, "Créer un statut des artistes assurant aux créateurs un revenu garanti de 1 000 euros par mois", False, S, D),
    # Écologie et énergie
    "ecl1": (-1, C1, "Il faudra poursuivre le programme des six EPR2", False, S, D),
    "ecl2": (1, C1, "Il faudra poursuivre le programme des six EPR2", False, S, D),
    "ecl5": (0.5, C12, "des prix proches du coût de production du parc électrique français, nucléaire et renouvelable, au lieu de dépendre des prix du marché européen", False, S, D),
    # Agriculture
    "agri1": (0.5, C22, "Réduire de moitié l'usage des phytosanitaires d'ici 2030", True, S, D),  # glyphosate non nommé
    "agri3": (0.5, C12, "contrats de long terme fixant volumes et prix en tenant compte des coûts de production", True, S, D),
    # Logement, transports, territoires
    "log3": (0.5, C12, "lançant des chantiers nationaux de production de 100 000 logements sociaux par an", False, S, D),
    "log6": (0.5, C23, "Nationaliser les autoroutes. Reprendre en régie directe les autoroutes à la fin des concessions entre 2031 et 2036", False, S, D),
    "log8": (1, C25, "assurer une infrastructure de services publics et citoyens essentiels dans un rayon de vingt minutes", False, S, D),
    "om2": (1, C9, "Des évolutions sont possibles allant jusqu'à l'autonomie lorsque les populations le souhaitent librement, démocratiquement et en toute transparence", False, S, D),
    # Sécurité et justice
    "sec7": (0.5, C3, "Créer une véritable politique de la sécurité de proximité en renforçant les polices municipales", False, S, D),
    "jus2": (1, C3, "en développant le bracelet électronique comme complément à l'incarcération", False, S, D),
    "jus8": (0.5, C3, "Décupler des capacités de traitement des tribunaux par l'accélération du programme de recrutement de magistrats", False, S, D),
    # Immigration
    "imm7": (-1, C2, PREF, False, S, D),
    "imm8": (1, C2, PREF, True, S, D),     # déduite du rejet des préférences nationales
    "imm9": (0.5, C6, "visant à augmenter fortement la réadmission de personnes sous OQTF par les pays d'origine", False, S, D),
    # Europe et international
    "eu5": (0.5, C10, "Réformer l'Organisation du Traité de l'Atlantique Nord pour y inscrire un pilier de défense européen, membre immédiat de l'Alliance", False, S, D),
    "eu6": (1, C6, "préparer la LPM 2031-2036 visant les 3,5 % du PIB consacrés à la défense", False, S, D),
    "eu8": (1, C11, UKR, False, S, D),
    "eu9": (-1, C11, UKR, False, S, D),
    # Institutions
    "ins1": (1, C8, "Créer le dispositif du référendum citoyen en permettant sur pétition d'une proportion significative d'électeurs", False, S, D),
    "ins3": (0.5, C8, BLANC, False, S, D),
    "ins4": (-1, C8, BLANC, True, S, D),   # le vote blanc a un effet (comme Mélenchon, Tondelier)
    "ins11": (1, C6, "Créer un pouvoir autonome de sanction administrative de la HATVP pour certaines mobilités irrégulières", False, S, D),
    "ins15": (-1, C2, "pas d'inventer des ordonnances imaginaires, des VIe République qui ne peuvent pas advenir dans le cadre actuel de nos institutions, sans un coup de force", False, S, D),
    "ins16": (1, C2, "Les institutions de la Constitution de 1958 donnent justement les moyens au Président de la République", False, S, D),
}
# Écartées (note n°15) : trav1 (le programme critique les hausses du SMIC et passe par la CSG),
# retr7 (minimum de pension sans niveau), soli6 (bourse remboursable sur projet, pas un RSA).

# --- Relevé du 12/12/2026 (vérifié le 15/12/2026, citations retrouvées mot pour mot) ---
# Maintenues malgré la nouvelle proposition d'Hermès (note n°15, aucun élément nouveau) : trav1, retr7, soli6
# écartées ; eco14 = 1 ; ins4 = −1. Écartées : ecl11/ecl12 (« objectifs pour 2035 » du manifeste de mars 2026,
# rien ne dit qu'il s'agit des voitures neuves).
FH = "https://lafrancehumaniste.fr/"
AGRI = FH + "articles/souverainete-agricole-et-alimentaire.html"
P.update({
    'ecl10': (0.5, FH + "programme/economie.html", "6 EPR2, éolien en mer industrialisé, électrification massive des usages", False, S, '2026-12-14'),
    'agri2': (-1, FH + "articles/sur-la-loi-duplomb.html", "Une loi dangereuse pour notre environnement, dangereuse pour la santé des Français", True, S, '2025-07-20'),
    'agri4': (0.5, AGRI, "Le Mercosur, traité fantôme ressurgi du passé, est aujourd'hui le symbole d'une Europe décalée", False, S, '2026-02-25'),
    'agri6': (0.5, AGRI, "organiser des débouchés de souveraineté, cantines, hôpitaux, administrations, pour des produits agricoles français", False, S, '2026-02-25'),
    'imm3': (1, C6, "L'hospitalité, c'est l'identité profonde et universelle de notre nation, fondée sur le droit du sol", True, S, D),
})

# --- Relevé du 19/12/2026 (vérifié le 25/12/2026, citations retrouvées mot pour mot) ---
# Écartées : soli3 (maintien du taux réduit, pas une baisse), eu1 (aucune compétence confiée à l'Union ; le même
# discours accepte « un peu » moins d'unité). ecl10 reste à 0,5 : la chronique qui nomme l'éolien terrestre et le
# solaire date d'août 2025 ; le programme, plus récent, ne nomme que l'éolien en mer. De nouveau écartées sans élément
# nouveau : trav1, retr7, soli6, ecl11, ecl12 ; eco14 = 1 et ins4 = −1 maintenues (notes n°15 et n°16).
# eco11/eco12 (−1/−1) : troisième option, l'ISF rétabli, comme Le Pen (R4).
PSOC = FH + "articles/protection-sociale.html"
CULT = FH + "articles/la-republique-culturelle.html"
SORB = FH + "articles/le-moment-francais-sorbonne.html"
P.update({
    'eco11': (-1, "https://www.sudouest.fr/elections/presidentielle/presidentielle-dominique-de-villepin-a-la-taxe-zucman-je-prefere-retablir-l-impot-sur-la-fortune-31741005.php", "je privilégie non pas la taxe Zucman, mais de rétablir l'impôt sur la fortune", True, 'interview', '2026-12-01'),
    'eco12': (-1, C1, "un impôt unique sur le patrimoine qui visera à assurer la contribution des 1 % les plus riches", True, S, D),
    'cult6': (0.5, CULT, "la réaffectation des crédits Pass Culturel individuel", True, S, '2026-07-23'),
    'cult7': (-1, CULT, "le Pass Culture avec son chèque pour solde de tout compte culturel est le symbole", True, S, '2026-07-23'),
    'log4': (-1, PSOC, "Le quota de logements sociaux doit être relevé dans les zones où les tensions sont les plus fortes", False, S, '2025-12-04'),
    'log5': (1, PSOC, "les sanctions doivent devenir réellement dissuasives : non plus des amendes symboliques, mais la possibilité de préemption automatique", False, S, '2025-12-04'),
    'num9': (0.5, SORB, "un cloud souverain et de confiance pour maitriser nos données, face aux trois géants américains", True, S, '2026-03-27'),
    'eu11': (1, SORB, "grâce à un euro numérique fort, à une place financière de Paris consolidée", True, S, '2026-03-27'),
    'ins14': (1, FH + "articles/la-grande-adaptation-du-territoire.html", "Il ne s'agit pas de concurrencer le Sénat, qui continuera de représenter le pouvoir législatif des territoires", True, S, '2025-08-21'),
})

# --- Mesure san10 (100 % Sécu) ajoutée au catalogue le 25/12/2026 ---
# −1 : juge la « Grande Sécurité sociale » envisageable, mais préfère garder deux acteurs aux rôles clarifiés.
P['san10'] = (-1, PSOC, "Créer une « Grande Sécurité sociale » est une option envisageable. Mais clarifier les rôles est sans doute plus pertinent", True, S, '2025-12-04')
# Contrepoint san11 (partage Sécurité sociale / complémentaires), ajouté le 25/12/2026
# 0,5 : deux acteurs conservés, mais avec des rôles redéfinis.
P['san11'] = (0.5, PSOC, "Mais clarifier les rôles est sans doute plus pertinent : à l'assurance maladie, la prise en charge simple et automatique des soins essentiels", True, S, '2025-12-04')

# --- Mesures san7/san8 et sec4/sec5 reformulées le 25/12/2026 (lois promulguées) ---
# san8 retirée : la citation porte sur les soins palliatifs, pas sur l'abrogation de la loi.
P.pop('san8')
