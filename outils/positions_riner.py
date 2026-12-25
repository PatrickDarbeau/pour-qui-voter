"""Positions de Teddy Riner — BROUILLON à relire.

Source : relevé hebdomadaire d'Hermès du 14/11/2026 (docs/hermes/rapports/2026-11-14_positions-riner.md).
Aucun site de campagne ni programme publié au 14/11/2026 : seule source, l'entretien au Parisien du 09/11/2026,
cité textuellement par BFMTV (article en accès libre). Les quatre citations ont été retrouvées mot pour mot
dans l'article de BFMTV le 14/11/2026. Source de presse : toutes les positions sont « à confirmer ».
Valeurs : 1 soutient · 0.5 soutient en partie · -1 s'oppose ; mesure absente = 0 (non trouvé).
"""
DATE_SOURCE = "2026-11-14"
BFM = ("https://www.bfmtv.com/politique/elections/presidentielle/"
       "presidentielle-2027-retraites-35h-pouvoir-d-achat-les-premieres-pistes-du-programme-de-teddy-riner_AV-202611090492.html")

P = {
    "eco10": (-1, BFM, "nous ne sommes pas condamnés à subir la dette. On doit savoir dépenser moins et réinjecter mieux", True, "presse"),
    "trav3": (0.5, BFM, "En sortant du carcan figé des 35 heures, mais sans le remettre en question", True, "presse"),
    "retr5": (0.5, BFM, "tout en gardant notre système solidaire par répartition […] Et je n'exclus pas une part de capitalisation", True, "presse"),
    "retr8": (0.5, BFM, "Tout en prenant en compte un critère important pour moi, celui de la pénibilité de certains métiers", True, "presse"),
}

# --- Relevé du 28/11/2026 (citations vérifiées par lecture de la page, téléchargement automatique refusé) ---
F24 = 'https://www.france24.com/fr/france/20261125-notre-guerre-teddy-riner-exhorte-arr%C3%AAter-donner-argent-ukraine-%C3%A9lection-fran%C3%A7aise-pr%C3%A9sidentielle'
P.update({
    'eu8': (-1, F24, "La France, financièrement, n'a plus les moyens, alors arrêtons de donner de l'argent que nous n'avons pas", True, 'presse', '2026-11-25'),
    'eu9': (0.5, F24, "s'il faut, je vais m'asseoir avec la Russie et Zelensky demain", True, 'presse', '2026-11-25'),
})

# --- Relevés des 05/12 et 12/12/2026 (vérifiés le 15/12/2026, citations retrouvées mot pour mot) ---
# eco5 écartée : la citation porte sur les normes et les « difficultés administratives », pas sur les impôts de production.
R27 = "https://www.riner2027.fr/"
ML = ("https://www.midilibre.fr/2026/11/27/presidentielle-2027-dire-que-les-prisons-sont-des-hotels-cinq-etoiles-"
      "ce-nest-pas-vrai-teddy-riner-a-visite-la-prison-de-beziers-13674368.php")
P.update({
    'eco9': (0.5, R27, "Stabiliser puis réduire la dette en dépensant moins et en investissant mieux", True, 'site_officiel', '2026-11-30'),
    'san1': (0.5, R27, "réinvestir dans les hôpitaux et donner aux soignants les moyens suffisants", True, 'site_officiel', '2026-11-30'),
    'jus5': (0.5, ML, "Il faut respecter les détenus en mettant plus de places de prison", True, 'presse', '2026-11-27'),
    'jus8': (0.5, R27, "affirmer l'autorité et donner à la justice les moyens de son efficacité", True, 'site_officiel', '2026-11-30'),
    'eu6': (0.5, R27, "pour investir dans sa défense, son industrie, sa cybersécurité et son agriculture", True, 'site_officiel', '2026-11-30'),
})

# --- Relevé du 19/12/2026 (vérifié le 25/12/2026) ---
# La citation nomme désormais les impôts de production ; propos rapportés par la presse, donc « à confirmer » (R5).
P.update({
    'eco5': (1, "https://www.cnews.fr/france/2026-12-17/presidentielle-2027-toulouse-teddy-riner-mise-sur-le-made-france-pour-relancer-sa", "Il va y avoir la simplification des normes mais aussi moins d'impôts de production", True, 'presse', '2026-12-17'),
})
