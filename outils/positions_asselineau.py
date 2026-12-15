"""Positions de François Asselineau — BROUILLON à relire.

Source : relevé d'Hermès du 14/11/2026 (docs/hermes/rapports/2026-11-14_positions-asselineau.md).
Chaque citation a été retrouvée mot pour mot dans la source le 14/11/2026 (vérification automatique,
césures et typographie normalisées). « À confirmer » = position déduite d'un principe général
ou d'un passage portant sur une mesure voisine.
Valeurs : 1 soutient · 0.5 soutient en partie · -1 s'oppose ; mesure absente = 0 (non trouvé).
"""
DATE_SOURCE = "2026-11-14"

S0 = 'https://upr.fr/communiques-de-presse/accords-de-libre-echange-ue-mercosur-et-ceta-lupr-denonce-une-attaque-de-grande-ampleur-contre-la-democratie-et-contre-lecologie'
S1 = 'https://upr.fr/drp/reunion-publique-en-charente-retrouvons-notre-liberte-et-lindependance-de-la-france'
S2 = 'https://upr.fr/essentiels/lincroyable-histoire-de-larenh-liee-au-demantelement-du-service-public-dedf'
S3 = 'https://upr.fr/faq'
S4 = 'https://upr.fr/le-frexit'
S5 = 'https://upr.fr/nos-fondamentaux'
S6 = 'https://upr.fr/universites/discours-de-rentree-2026-de-francois-asselineau-la-liberation-nationale'

P = {
    'agri3': (0.5, S4, "protéger les productions qui le nécessitent, d'assurer des prix rémunérateurs", False),
    'agri4': (1, S0, 'Ces accords de libre-échange européens sont une attaque de grande ampleur contre la démocratie', False),
    'agri5': (-1, S0, 'Ces accords de libre-échange européens sont une attaque de grande ampleur contre la démocratie', False),
    'cult2': (-1, S4, "renationaliser certains (gestion des sociétés d'autoroutes et d'adduction d'eau, Orange, TF1)", True),
    'cult3': (0.5, S4, 'mettre un terme à la privatisation rampante de nos services publics (EDF, GDF, SNCF, La Poste)', True),
    'ecl7': (1, S2, "si les demandes de l'Union européenne étaient acceptées par la France, il s'agirait ni plus ni moins d'un démantèlement pur et simple d'EDF", False),
    'ecl8': (-1, S2, 'EDF ne peut que perdre et les sociétés concurrentes ne peuvent que gagner', True),
    'eu1': (-1, S1, "D'où sa proposition de sortir de l'Union européenne, de l'euro et de l'OTAN", False),
    'eu2': (0.5, S3, "Le mouvement privilégie donc une sortie juridique et politique assumée plutôt qu'une promesse de transformation interne de l'Union", True),
    'eu3': (-1, S6, "Il refuse l'idée d'un référendum préalable sur le sujet, estimant que son élection vaudra mandat", False),
    'eu4': (1, S6, "notification immédiate au Département d'État américain via l'article 13 pour faire sortir la France de l'alliance sous un an", False),
    'eu5': (-1, S6, "notification immédiate au Département d'État américain via l'article 13 pour faire sortir la France de l'alliance sous un an", False),
    'eu8': (-1, S6, "arrêt immédiat de tout versement d'aides financières et militaires à l'Ukraine dès sa prise de fonction", False),
    'eu9': (1, S6, "arrêt immédiat de tout versement d'aides financières et militaires à l'Ukraine dès sa prise de fonction", False),
    'imm1': (1, S5, 'Grands référendums : immigration, dette, nucléaire', False),
    'ins1': (1, S6, "instauration du Référendum d'Initiative Citoyenne (RIC)", False),
    'ins4': (0.5, S4, 'reconnaître pleinement et entièrement le vote blanc', False),
    'log6': (1, S4, "renationaliser certains (gestion des sociétés d'autoroutes et d'adduction d'eau, Orange, TF1)", False),
    'log7': (-1, S4, "renationaliser certains (gestion des sociétés d'autoroutes et d'adduction d'eau, Orange, TF1)", False),
    'retr5': (-1, S4, 'protéger constitutionnellement les services publics et la retraite par répartition', True),
    'retr6': (1, S4, 'protéger constitutionnellement les services publics et la retraite par répartition', False),
    'retr7': (0.5, S4, 'assurer un minimum vieillesse équivalant à 950 € par mois', False),
    'trav1': (0.5, S4, 'augmenter substantiellement le SMIC tout en abaissant les charges patronales pour les TPE et les PME', False),
}

# --- Relevé du 21/11/2026 ---
P.update({
    # Positions nouvelles
    'eco13': (0.5, 'https://upr.fr/analyses/aide-memoire-notre-industrie-est-condamnee-dans-lue', 'Faire croire que la France pourrait attribuer des subventions aux seules industries françaises, ou leur réserver les marchés publics par « préférence nationale »', True, 'site_officiel', '2026-11-21'),
    'eco14': (-1, 'https://upr.fr/analyses/aide-memoire-notre-industrie-est-condamnee-dans-lue', 'Faire croire que la France pourrait attribuer des subventions aux seules industries françaises, ou leur réserver les marchés publics par « préférence nationale »', True, 'site_officiel', '2026-11-21'),
    'om1': (0.5, 'https://upr.fr/entretiens/quel-avenir-pour-nos-outre-mer-entretien-avec-babette-de-rozieres', "réduire le coût de la vie, en évoquant le dossier de l'octroi de mer, et rapprocher le niveau de vie des Français d'outre-mer de celui des habitants de l'Hexagone", True, 'interview', '2026-11-21'),
    'om6': (0.5, 'https://upr.fr/entretiens/quel-avenir-pour-nos-outre-mer-entretien-avec-babette-de-rozieres', "une part de cette somme suffirait à répondre à de vraies urgences, par exemple l'accès à l'eau en Guadeloupe", True, 'interview', '2026-11-21'),
    'eu10': (1, 'https://upr.fr/', "Libérons-nous de l'UE, de l'€, de l'OTAN", False, 'site_officiel', '2026-11-21'),
    'eu11': (-1, 'https://upr.fr/', 'Triple libération : UE, €, OTAN', False, 'site_officiel', '2026-12-12'),
    'ins13': (-1, 'https://upr.fr/medias/francois-asselineau-invite-de-richard-de-seze-sur-radio-courtoisie-28-09-2026', 'ramener le nombre de sénateurs de 348 à 100, sur le modèle des États-Unis', True, 'interview', '2026-11-21'),
    'ins14': (0.5, 'https://upr.fr/medias/francois-asselineau-invite-de-richard-de-seze-sur-radio-courtoisie-28-09-2026', 'ramener le nombre de sénateurs de 348 à 100, sur le modèle des États-Unis', True, 'interview', '2026-11-21'),
})

# --- Relevés des 05/12 et 12/12/2026 (vérifiés le 15/12/2026, citations retrouvées mot pour mot) ---
VDL = "https://upr.fr/analyses/ursula-von-der-leyen-linvite-surprise-du-medef-a-son-debat-pour-2027"
MARCHE = "a fait adopter le marché européen de l'énergie qui sabote totalement nos intérêts nationaux les plus fondamentaux"
THERM = "l'interdiction des voitures thermiques à partir de 2035, ce qui revient à détruire la plus grande partie de l'industrie automobile ouest-européenne"
P.update({
    'ecl5': (0.5, VDL, MARCHE, True, 'site_officiel', '2026-08-27'),
    'ecl6': (-1, VDL, MARCHE, True, 'site_officiel', '2026-08-27'),
    'ecl11': (0.5, VDL, THERM, True, 'site_officiel', '2026-08-27'),
    'ecl12': (-1, VDL, THERM, True, 'site_officiel', '2026-08-27'),
})
