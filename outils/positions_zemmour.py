"""Positions d'Éric Zemmour (lot 7, étape 5) — BROUILLON à relire.

Source : site de campagne https://www.ericzemmour.fr, page « Nos priorités pour les Français » (5 priorités),
archivée les 12 et 13/11/2026. Pas de programme détaillé publié : le site du parti renvoie vers une plateforme
participative (« Le programme pour la France ») qui recueille des contributions, sans engagement du candidat.
Couverture volontairement limitée à ce qui est écrit dans les priorités.
Valeurs : 1 soutient · 0.5 soutient en partie · -1 s'oppose ; mesure absente = 0 (non trouvé).
"""
PR = "https://www.ericzemmour.fr/priorites"

P = {
    # #1 L'immigration négative, maintenant !
    "imm4": (-1, PR, "Arrêter l'immigration légale et illégale en reprenant le contrôle de nos frontières", False),
    "imm5": (1, PR, "Remigrer les étrangers en situation irrégulière, délinquants et chômeurs de longue durée", True),
    "imm6": (1, PR, "Arrêter l'immigration légale et illégale", True),
    "imm9": (1, PR, "Remigrer les étrangers en situation irrégulière, délinquants et chômeurs de longue durée", True),
    # #2 Préférence nationale
    "imm7": (1, PR, "Réserver les aides sociales non-contributives, les allocations familiales et le logement social aux Français", False),
    "imm8": (-1, PR, "Réserver les aides sociales non-contributives, les allocations familiales et le logement social aux Français", False),
    "san5": (1, PR, "Supprimer l'AME qui soigne les clandestins avec votre argent", True),
    "san6": (-1, PR, "Supprimer l'AME", False),
    # #3 Fin du laxisme
    "jus1": (1, PR, "Peines plancher et loi anti-casseurs", False),
    "jus2": (-1, PR, "Fin des aménagements de peine", True),
    "jus5": (1, PR, "Construction de 100 000 places de prison en 24 mois", False),
    "jus7": (-1, PR, "Fin des aménagements de peine et de l'excuse de minorité", False),
    # #4 Dépenser moins pour taxer moins
    "eco1": (-1, PR, "La fin des droits de succession et de l'impôt sur la fortune", False),
    "eco2": (-1, PR, "La fin des droits de succession et de l'impôt sur la fortune", True),
    "soli3": (0.5, PR, "40 centimes de baisse de taxes sur les carburants", True),
}


# --- Actualisation du 15/11/2026 -------------------------------------------------------------------------
# Relevé d'Hermès : docs/hermes/rapports/2026-11-15_positions-zemmour.md (mode « complément »).
# Citations vérifiées mot pour mot dans la source par Claude le 26/11/2026 ; date de la source : 2026-11-15.
# Tuple : (valeur, URL, citation, à confirmer, type de source, date). Remplace l'entrée précédente s'il y en a une.
P.update({
    # Positions nouvelles
    'eco11': (-1, 'https://www.ericzemmour.fr/priorites', "la fin des droits de succession et de l'impôt sur la fortune", True, 'site_officiel', '2026-11-15'),
    'eco12': (1, 'https://www.ericzemmour.fr/priorites', "la fin des droits de succession et de l'impôt sur la fortune", True, 'site_officiel', '2026-11-15'),
    'ecl11': (1, 'https://x.com/ZemmourEric/status/2110433104515281205', "en abrogeant l'interdiction de vendre des voitures thermiques neuves dès 2035", False, 'reseau_social', '2026-11-15'),
    'ecl12': (-1, 'https://x.com/ZemmourEric/status/2110433104515281205', "en abrogeant l'interdiction de vendre des voitures thermiques neuves dès 2035", True, 'reseau_social', '2026-11-15'),
})

# --- Relevé du 21/11/2026 (complément, exécuté le 28/11) ---
TFI = 'https://www.tf1info.fr/politique/elections/presidentielle/en-direct-presidentielle-2027-eric-zemmour-invite-du-jt-de-20h-ce-mardi-2475074.html'
BFM = 'https://www.bfmtv.com/politique/elections/presidentielle/presidentielle-immigration-voile-marine-le-pen-ce-qu-il-faut-retenir-de-l-interview-d-eric-zemmour-sur-bfmtv_AV-202609170966.html'
MTG = 'https://www.franceinfo.fr/elections/je-serai-le-candidat-de-la-liberte-de-pensee-de-parler-de-dire-ce-que-vous-voyez-clame-eric-zemmour-lors-de-son-premier-meeting-de-campagne-presidentielle_8294024.html'
REDR = 'un grand plan de redressement des finances publiques et de baisse des dépenses publiques et des impôts'
P.update({
    # Positions nouvelles
    'eco9': (0.5, TFI, REDR, True, 'presse', '2026-11-10'),
    'eco10': (-1, TFI, REDR, True, 'presse', '2026-11-10'),
    'imm1': (1, TFI, 'un référendum sur la politique migratoire', True, 'presse', '2026-11-10'),
    'retr1': (-1, BFM, 'Oui, il faut travailler plus', True, 'interview', '2026-09-17'),
    'retr2': (0.5, BFM, '64 voire 65 ans', True, 'interview', '2026-09-17'),
    'retr3': (-1, BFM, 'Oui, il faut travailler plus', True, 'interview', '2026-09-17'),
    'retr5': (1, BFM, 'On va progressivement mettre de la capitalisation et on va progressivement sortir de la répartition', True, 'interview', '2026-09-17'),
    'retr6': (-1, BFM, 'Le système par répartition est mort et condamné', True, 'interview', '2026-09-17'),
    'eu6': (0.5, BFM, 'Nous avons une armée excellente mais elle est échantillonnaire, il faut absolument la renforcer', True, 'interview', '2026-09-17'),
    'eu8': (-1, BFM, "Elle n'est pas dans ma liste maintenant", True, 'interview', '2026-09-17'),
    'eu9': (0.5, BFM, 'il faut se poser la question globalement et arriver à favoriser la paix', True, 'interview', '2026-09-17'),
    'num3': (1, MTG, "L'anonymat sur internet, c'est le secret de l'isoloir", True, 'presse', '2026-11-21'),
    'num2': (-1, MTG, "L'anonymat sur internet, c'est le secret de l'isoloir", True, 'presse', '2026-11-21'),
})

# --- Complément du 12/12/2026 (vérifié le 15/12/2026, citations retrouvées mot pour mot) ---
# Toutes de presse (« à confirmer », R5). san1 de nouveau écartée (postes de soignants « sanctuarisés » : ce n'est
# pas une opposition au recrutement, note n°10). cult2/cult3 sourcées par 20 Minutes (Ouest-France refuse le téléchargement).
E1 = ("https://www.europe1.fr/politique/en-direct-primaire-pouvoir-dachat-fiscalite-ecole-ce-quil-faut-retenir-"
      "de-lemission-objectif-elysee-2027-avec-eric-zemmour-1245655")
M20 = "https://www.20minutes.fr/politique/4268554-20261208-presidentielle-2027-huit-candidats-expliquent-rapports-presse-lors-grand-oral"
DEP = ("https://www.ladepeche.fr/2026/12/09/presidentielle-2027-du-tout-nucleaire-au-100-renouvelable-"
       "ce-que-les-candidats-proposent-sur-lenergie-13692459.php")
CHOM = "Au lieu de 18 mois d'indemnisation, on réduit à un an"
PRIV = "Eric Zemmour a défendu la privatisation totale de l'audiovisuel public"
NUC = "Il veut favoriser le nucléaire \"à tout prix\" et stopper toute nouvelle implantation d'éoliennes"
SRU = "la suppression de la loi SRU"
LD = "une «présomption de légitime défense aux policiers»"
P.update({
    'eco5': (1, E1, "il supprimerait «les impôts de production pour les entreprises»", True, 'presse', '2026-11-26'),
    'trav4': (1, E1, CHOM, True, 'presse', '2026-11-26'),
    'trav5': (-1, E1, CHOM, True, 'presse', '2026-11-26'),
    'cult2': (1, M20, PRIV, True, 'presse', '2026-12-08'),
    'cult3': (-1, M20, PRIV, True, 'presse', '2026-12-08'),
    'ecl1': (-1, DEP, NUC, True, 'presse', '2026-12-09'),
    'ecl2': (0.5, DEP, NUC, True, 'presse', '2026-12-09'),
    'ecl9': (1, DEP, NUC, True, 'presse', '2026-12-09'),
    'log4': (1, E1, SRU, True, 'presse', '2026-11-26'),
    'log5': (-1, E1, SRU, True, 'presse', '2026-11-26'),
    'sec4': (1, E1, LD, True, 'presse', '2026-11-26'),
    'sec5': (-1, E1, LD, True, 'presse', '2026-11-26'),
})

# --- Mesures san7/san8 et sec4/sec5 reformulées le 25/12/2026 (lois promulguées) ---
FDV = "https://www.franceinfo.fr/societe/euthanasie/presidentielle-2027-les-candidats-hostiles-a-la-loi-sur-la-fin-de-vie-vont-ils-promettre-de-l-abroger_8108582.html"
ABR = "J'abrogerai cette loi qui met fin à tous les garde-fous pour investir dans le soin et le progrès médical"
P['san7'] = (-1, FDV, ABR, True, 'presse', '2026-07-17')
P['san8'] = (1, FDV, ABR, True, 'presse', '2026-07-17')
