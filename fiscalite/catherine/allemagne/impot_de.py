"""Impôt sur le salaire en Allemagne (Ouest), 1950-2025 : Einkommensteuer / Lohnsteuer + Solidaritätszuschlag
d'un salarié célibataire sans enfant (Steuerklasse I), affilié à toutes les assurances sociales, sans Kirchensteuer.

    impot(annee, brut_annuel_eur, cotisations_salariales_eur) -> {"est": ..., "soli": ...}   (euros courants)

Avant 2002, les montants en euros sont convertis en DM (1,95583), l'impôt est calculé en DM puis reconverti.
Le résultat vise l'ordre de grandeur (±5 % de l'impôt), pas la Lohnsteuer au centime.

Sources (abréviations reprises dans le code ; [H] = hypothèse ou paramètre non vérifié sur un texte) :
  [TH]   BMF, « Tarifhistorie » du Steuerrechner, version du 14.10.2025 (bmf-steuerrechner.de,
         /jakarta.faces.resource/2025_10_14_Tarifhistorie_Steuerrechner.pdf.xhtml) : formules du § 32a EStG
         1958-2026 et règles d'arrondi. Recoupé avec Wikipédia (de) « Tarifgeschichte der Einkommensteuer in
         Deutschland » (1958-1964 identique, Grundfreibeträge et taux identiques pour toutes les périodes).
  [WTG]  Wikipédia (de) « Tarifgeschichte der Einkommensteuer in Deutschland » : barème par tranches « Formel im Jahr
         1952 » (EStG 1951, BGBl. 1952 I S. 33) ; tableau des Grundfreibeträge (1953-54 : 800 DM, 9 %).
  [BT481] Bundestag, Drucksache 2/481 (1954), projet de réforme fiscale 1955 : formule du barème 1955 (classe I),
         barème « actuellement en vigueur » (1953) jusqu'à 2 700 DM, forfaits 312 DM (frais) et 624 DM (dépenses
         spéciales), plafond des dépenses spéciales 1 000 DM (« Kleine Steuerreform » 1953). Formule recoupée par
         KWP (Konrad-Adenauer-Stiftung/ETH, « Einkommensteuertarife in der BRD », d'après Ehmcke 1970) et par
         [WTG] (900 DM, début de la zone finale 605 000 DM à 63,45 %, ce que la formule reproduit).
  [GR]   Grüning (Univ. Duisburg-Essen), « Entwicklung des ESt-Tarifs » : Tariffreibetrag 510 DM 1978-1980 ;
         Solidaritätszuschlag 1991-1992 = 7,5 % sur un semestre, soit 3,75 % par année civile.
  [BVG]  BVerfGE 96, 1 (1997) : Weihnachtsfreibetrag 100 DM (loi du 27.6.1951), 400 DM (loi du 4.11.1977),
         600 DM (loi du 16.8.1980) ; Arbeitnehmerfreibetrag 240 DM (loi du 16.11.1964), 480 DM (loi du 5.8.1974) ;
         tous deux supprimés en 1990 ; Werbungskosten-Pauschbetrag 564 DM de 1958 à 1989, 2 000 DM en 1990.
  [SV60] « Steuervorteile für Angestellte und Arbeiter », 2e éd., Springer 1960 : forfaits intégrés au barème de
         retenue 564 DM (frais) et 636 DM (dépenses spéciales) ; plafond des dépenses spéciales 1 100 DM, plus la
         moitié de l'excédent dans la limite de 550 DM.
  [LBP]  Littmann/Bitz/Pust, commentaire du § 10c EStG (Haufe) : Sonderausgaben-Pauschbetrag 936 DM pour les
         salariés en 1965-1974 ; 108 DM ramenés à 36 EUR en 2002 ; ZinsabschlagG : Vorwegabzug 6 000 DM moins 16 %
         du salaire, Grundhöchstbetrag 2 610 DM, moitié de l'excédent jusqu'à 1 305 DM.
  [BUL]  Bulletin der Bundesregierung 46-88 (13.4.1988, réforme 1990) : droit 1988 : Vorsorgepauschale 18 % du
         salaire dans la limite du Grundhöchstbetrag 2 340 DM + moitié 1 170 DM, Sonderausgaben-Pauschbetrag
         270 DM ; 1990 : Vorwegabzug 4 000 DM moins 12 % du salaire.
  [WWK]  Wikipédia (de) « Werbungskostenpauschbetrag » (= § 9a EStG) : 2002-03 1 044 EUR, 2004-10 920 EUR,
         2011-21 1 000 EUR, 2022 1 200 EUR, depuis 2023 1 230 EUR.
  [WVP]  Wikipédia (de) « Vorsorgepauschale » : facteur de la part retraite (20 % en 2005, +4 points par an, 100 %
         dès 2023), 11 % du salaire plafonnés à 1 500 EUR (2005-2009), 12 % plafonnés à 1 900 EUR (depuis 2010),
         ancien droit 3 068 / 1 334 / 667 EUR, Vorwegabzug réduit de 2011 (2 700) à 2019 (300), comparaison
         avec l'ancien droit jusqu'en 2019 ; règle de 2004 recoupée par Juraforum « Höchstbetragsberechnung ».
  [WSZ]  Wikipédia (de) « Solidaritätszuschlag » (= SolzG 1991 et 1995) : taux, Freigrenze et taux de la zone
         de transition (20 % puis 11,9 %).
  [WBS]  Wikipédia (de) « Beitragssatz » (taux retraite) et « Arbeitslosenversicherung » (taux chômage) ;
  [WBB]  Wikipédia (de) « Beitragsbemessungsgrenze » (plafond retraite Ouest) : servent seulement, après 2004, à
         estimer la part retraite et chômage quand seul le total des cotisations est fourni.

Simplifications (toutes [H]) :
  - Salaire seul revenu, pas de frais réels ni autres dépenses spéciales que les cotisations ; pas de Kirchensteuer,
    ni Notopfer Berlin (1949-1956), ni Ergänzungsabgabe (1968-1974) ni Stabilitätszuschlag (1973-1974).
  - Weihnachtsfreibetrag (1951-1989) accordé en entier (prime de Noël supposée au moins égale) ; les années de
    départ 1951, 1977 et 1980 sont celles des lois, l'année d'effet n'est pas vérifiée.
  - Avant 1975 (mode par défaut « retenue ») : seul le forfait de dépenses spéciales est déduit, comme dans les
    barèmes de retenue ; `veranlagung=True` déduit plutôt les cotisations dans la limite des plafonds
    (1 000 DM avant 1958 [BT481], 1 100 DM ensuite [SV60], valeur de 1960 prolongée jusqu'en 1974 [H]).
  - 1975-2004 : cotisations salariales réelles déduites dans la limite des plafonds (Vorwegabzug, Grundhöchstbetrag,
    moitié de l'excédent), au lieu de la Vorsorgepauschale à 16 %/18 %/20 % du brut (écart faible tant que les
    cotisations font 16 à 21 % du brut). 1975-1989 : Grundhöchstbetrag de 1988 (2 340 DM) appliqué à toute la
    période et Vorwegabzug ignoré [H] (non trouvés pour 1975-1987).
  - Depuis 2005 : part retraite x facteur [WVP] + autres cotisations, plafonnées à 1 500 EUR (2005-2009) ; depuis
    2010 la part maladie-dépendance de base est déduite en entier : on la prend égale aux cotisations hors retraite
    et chômage moins 4 % de la part maladie (indemnités journalières), la part maladie étant supposée faire 85 % de
    maladie + dépendance [H].
  - 1953 : barème de 1951 pour cinq mois, nouveau barème pour sept mois (en vigueur au 1.6.1953 [WTG]) ; nouveau
    barème connu seulement jusqu'à 2 700 DM [BT481], prolongé au-delà par le barème de 1951 multiplié par 0,8325,
    rapport des deux barèmes à 2 700 DM [H] (le rapport 1953/1951 est de 0,83 à 0,84 entre 4 000 et 40 000 DM
    pour la classe III/1 dans [BT481]).
  - Barème de 1950 : celui de 1951-1952 [WTG] supposé déjà en vigueur en 1950 [H].
  - Arrondis : zvE arrondi comme dans [TH] (30/60 DM jusqu'en 1980, 54 DM 1981-2001, 36 EUR 2002-2003, 1 EUR
    ensuite) ; impôt arrondi à l'unité inférieure ; troncature à 3 décimales des étapes de Horner (1975-2003)
    ignorée. Pas d'arrondi avant 1958.
"""
import math

DM = 1.95583


# ------------------------------------------------------------------------------------------------------------
# 1. Barèmes (Grundtabelle), montants dans la monnaie de l'époque
# ------------------------------------------------------------------------------------------------------------
def _par_tranches(z, seuil, tranches):
    """Barème à taux marginaux : tranches = [(début, taux), ...] au-dessus de `seuil`."""
    impot = 0.0
    bornes = [b for b, _ in tranches] + [math.inf]
    for (debut, taux), fin in zip(tranches, bornes[1:]):
        if z > debut:
            impot += (min(z, fin) - debut) * taux
    return impot


# 1951-1952 (et 1950 [H]) : [WTG], « Formel im Jahr 1952 », classe I
_T1951 = [(750, .10), (1200, .15), (2400, .20), (3600, .25), (4800, .30), (6000, .35), (7200, .40), (9000, .45),
          (20000, .50), (30000, .55), (40000, .60), (60000, .70), (80000, .75), (100000, .80), (150000, .85),
          (200000, .90), (250000, .95)]
# 1953-1954 (à partir du 1.6.1953) : [BT481], classe I, connu jusqu'à 2 700 DM
_T1953 = [(800, .09), (1200, .125), (2150, .15)]


def _bareme_1951(z):
    return min(_par_tranches(z, 750, _T1951), 0.80 * z)        # taux moyen plafonné à 80 % (1951-1952) [GR]


def _bareme_1953(z):
    if z <= 2700:
        return _par_tranches(z, 800, _T1953)
    return _bareme_1951(z) * _par_tranches(2700, 800, _T1953) / _bareme_1951(2700)   # [H], voir en-tête


def _bareme_1955(z):
    """1955-1957 : y = 0,196 (x + 60) log10((x + 60) / 960) [BT481] ; 63,45 % au-delà de 605 000 DM, taux moyen
    plafonné à 55 % [WTG]."""
    if z <= 900:
        return 0.0
    f = lambda x: 0.196 * (x + 60) * math.log10((x + 60) / 960)          # noqa: E731
    return min(f(z) if z <= 605000 else f(605000) + 0.6345 * (z - 605000), 0.55 * z)


def _poly(c, x):
    """Horner : c = coefficients du degré le plus haut au terme constant."""
    r = 0.0
    for a in c:
        r = r * x + a
    return r


# Formules [TH] : liste de zones (début de zone en zvE arrondi, origine, échelle, coefficients) ;
# impôt = poly((zvE - origine) / échelle). Zone proportionnelle : coefficients (taux, -constante) avec origine 0.
def _z(debut, origine, echelle, *coef):
    return (debut, origine, echelle, coef)


_FORMULES = {
    1958: [_z(1681, 1680, 1, .2, 0), _z(8010, 8000, 1000, 2.9, 272, 1264),
           _z(24000, 24000, 1000, -.006, 1.572, 382, 6358), _z(110040, 0, 1, .53, -11281)],
    1965: [_z(1681, 1680, 1, .19, 0), _z(8010, 8000, 1000, -.086, 7.764, 190, 1201),
           _z(30000, 30000, 1000, -.012, 1.82, 407, 8223), _z(78000, 24000, 1000, -.006, 1.572, 382, 6358),
           _z(110040, 0, 1, .53, -11281)],
    1975: [_z(3030, 0, 1, .22, -660), _z(16020, 16000, 1e4, -49.2, 505.3, 3077, 2858),
           _z(48000, 48000, 1e4, .1, -6.07, 109.95, 4800, 16266), _z(130020, 0, 1, .56, -12676)],
    1978: [_z(3330, 0, 1, .22, -726), _z(16020, 16000, 1e4, -49.2, 505.3, 3077, 2792),
           _z(48000, 48000, 1e4, .1, -6.07, 109.95, 4800, 16200), _z(130020, 0, 1, .56, -12742)],
    1979: [_z(3691, 0, 1, .22, -812), _z(16001, 16000, 1e4, 10.86, -154.42, 925, 2200, 2708),
           _z(48000, 48000, 1e4, .1, -6.07, 109.95, 4800, 15298), _z(130000, 0, 1, .56, -13644)],
    1981: [_z(4213, 0, 1, .22, -926), _z(18001, 18000, 1e4, 3.05, -73.76, 695, 2200, 3034),
           _z(60000, 60000, 1e4, .09, -5.45, 88.13, 5040, 20018), _z(130000, 0, 1, .56, -14837)],
    1986: [_z(4537, 0, 1, .22, -998), _z(18036, 18000, 1e4, 2.10, -56.02, 600, 2200, 2962),
           _z(80028, 80000, 1e4, 42, 5180, 29417), _z(130032, 0, 1, .56, -16433)],
    1988: [_z(4753, 0, 1, .22, -1045), _z(18036, 17982, 1e4, .34, -21.58, 392, 2200, 2911),
           _z(80028, 79974, 1e4, 70, 4900, 26974), _z(130032, 0, 1, .56, -19561)],
    1990: [_z(5617, 0, 1, .19, -1067), _z(8154, 8100, 1e4, 151.94, 1900, 472), _z(120042, 0, 1, .53, -22842)],
    1996: [_z(12096, 12042, 1e4, 86.63, 2590, 0), _z(55728, 55674, 1e4, 151.91, 3346, 12949),
           _z(120042, 0, 1, .53, -22842)],
    1998: [_z(12366, 12312, 1e4, 91.19, 2590, 0), _z(58644, 58590, 1e4, 151.96, 3434, 13938),
           _z(120042, 0, 1, .53, -22843)],
    1999: [_z(13068, 13014, 1e4, 350.35, 2390, 0), _z(17064, 17010, 1e4, 101.31, 2670, 1011),
           _z(66366, 66312, 1e4, 151.93, 3669, 16637), _z(120042, 0, 1, .53, -22886)],
    2000: [_z(13500, 13446, 1e4, 262.76, 2290, 0), _z(17496, 17442, 1e4, 133.74, 2500, 957),
           _z(114696, 0, 1, .51, -20575)],
    2001: [_z(14094, 14040, 1e4, 387.89, 1990, 0), _z(18090, 18036, 1e4, 142.49, 2300, 857),
           _z(107568, 0, 1, .485, -19299)],
    2002: [_z(7236, 7200, 1e4, 768.85, 1990, 0), _z(9252, 9216, 1e4, 278.65, 2300, 432),          # euros
           _z(55008, 0, 1, .485, -9872)],
}

# 2004-2025 (euros) [TH] : (Grundfreibetrag, a1, b1, fin zone 2, a2, b2, c2, début zone 42 %, constante 42 %,
#                          début zone 45 % ou None, constante 45 %)
_EUR = {
    2004: (7664, 793.1, 1600, 12739, 265.78, 2405, 1016, 52152, 8845, None, None),   # zone finale 45 %
    2005: (7664, 883.74, 1500, 12739, 228.74, 2397, 989, 52152, 7914, None, None),
    2007: (7664, 883.74, 1500, 12739, 228.74, 2397, 989, 52152, 7914, 250001, 15414),
    2009: (7834, 936.68, 1400, 13139, 228.74, 2397, 1007, 52552, 8064, 250401, 15576),
    2010: (8004, 912.17, 1400, 13469, 228.74, 2397, 1038, 52882, 8172, 250731, 15694),
    2013: (8130, 933.70, 1400, 13469, 228.74, 2397, 1014, 52882, 8196, 250731, 15718),
    2014: (8354, 974.58, 1400, 13469, 228.74, 2397, 971, 52882, 8239, 250731, 15761),
    2015: (8472, 997.6, 1400, 13469, 228.74, 2397, 948.68, 52882, 8261.29, 250731, 15783.19),
    2016: (8652, 993.62, 1400, 13669, 225.4, 2397, 952.48, 53666, 8394.14, 254447, 16027.52),
    2017: (8820, 1007.27, 1400, 13769, 223.76, 2397, 939.57, 54058, 8475.44, 256304, 16164.53),
    2018: (9000, 997.8, 1400, 13996, 220.13, 2397, 948.49, 54950, 8621.75, 260533, 16437.7),
    2019: (9168, 980.14, 1400, 14254, 216.16, 2397, 965.58, 55961, 8780.9, 265327, 16740.68),
    2020: (9408, 972.87, 1400, 14532, 212.02, 2397, 972.79, 57052, 8963.74, 270501, 17078.74),
    2021: (9744, 995.21, 1400, 14753, 208.85, 2397, 950.96, 57919, 9136.63, 274613, 17374.99),
    2022: (10347, 1088.67, 1400, 14926, 206.43, 2397, 869.32, 58597, 9336.45, 277826, 17671.20),
    2023: (10908, 979.18, 1400, 15999, 192.59, 2397, 966.53, 62810, 9972.98, 277826, 18307.73),
    2024: (11784, 954.80, 1400, 17005, 181.19, 2397, 991.21, 66761, 10636.31, 277826, 18971.06),
    2025: (12096, 932.30, 1400, 17443, 176.64, 2397, 1015.13, 68481, 10911.92, 277826, 19246.67),
}


def _periode(annee, table):
    return max(k for k in table if k <= annee)


def _arrondi_zve(annee, z):
    """Règles d'arrondi du zvE [TH]."""
    if annee < 1958:
        return z
    if annee <= 1980:
        pas = 30 if z <= 48000 else 60
        return math.floor(z / pas) * pas
    if annee <= 2001:
        return math.floor(z / 54) * 54 + (27 if annee == 2001 else 0)
    if annee <= 2003:
        return math.floor(z / 36) * 36 + 18
    return math.floor(z)


def bareme(annee, zve):
    """Impôt tarifaire (Grundtabelle) en DM jusqu'en 2001, en euros ensuite, pour un zvE dans la même monnaie."""
    if zve <= 0:
        return 0.0
    if annee <= 1952:
        return _bareme_1951(zve)
    if annee == 1953:
        return 5 / 12 * _bareme_1951(zve) + 7 / 12 * _bareme_1953(zve)
    if annee == 1954:
        return _bareme_1953(zve)
    if annee <= 1957:
        return _bareme_1955(zve)
    z = _arrondi_zve(annee, zve)
    if annee >= 2004:
        g, a1, b1, z1, a2, b2, c2, z2, d, z3, e = _EUR[_periode(annee, _EUR)]
        if z <= g:
            t = 0.0
        elif z <= z1:
            y = (z - g) / 1e4
            t = (a1 * y + b1) * y
        elif z < z2:
            y = (z - z1) / 1e4
            t = (a2 * y + b2) * y + c2
        elif z3 is None or z < z3:
            t = (0.45 if annee == 2004 else 0.42) * z - d
        else:
            t = 0.45 * z - e
        return float(math.floor(t))
    zones = _FORMULES[_periode(annee, _FORMULES)]
    t = 0.0
    for debut, origine, echelle, coef in zones:
        if z >= debut:
            t = _poly(coef, (z - origine) / echelle)
    return float(math.floor(max(t, 0.0)))


# ------------------------------------------------------------------------------------------------------------
# 2. Du brut au revenu imposable (zu versteuerndes Einkommen)
# ------------------------------------------------------------------------------------------------------------
def _par_annee(annee, table):
    for (debut, fin), v in table.items():
        if debut <= annee <= fin:
            return v
    return 0


# Werbungskosten- puis Arbeitnehmer-Pauschbetrag (DM jusqu'en 2001, puis EUR)
WK = {(1950, 1957): 312,      # [BT481] (en vigueur en 1954 ; 1950-1953 [H])
      (1958, 1989): 564,      # [BVG], [SV60]
      (1990, 2001): 2000,     # [BVG], [WWK]
      (2002, 2003): 1044, (2004, 2010): 920, (2011, 2021): 1000, (2022, 2022): 1200, (2023, 2025): 1230}  # [WWK]
ARBEITNEHMERFREIBETRAG = {(1965, 1974): 240, (1975, 1989): 480}                      # [BVG]
WEIHNACHTSFREIBETRAG = {(1951, 1976): 100, (1977, 1979): 400, (1980, 1989): 600}     # [BVG], années [H]
TARIFFREIBETRAG = {(1978, 1980): 510}                                                # [GR]
# Sonderausgaben-Pauschbetrag (salarié célibataire)
SA_PAUSCH = {(1950, 1957): 624,       # [BT481] (1950-1953 [H])
             (1958, 1964): 636,       # [SV60]
             (1965, 1974): 936,       # [LBP]
             (1975, 1989): 270,       # [BUL] (valeur 1988 ; 1975-1987 [H]) ; s'ajoute à la Vorsorgepauschale
             (1990, 2001): 108,       # [LBP] (début 1990 [H])
             (2002, 2025): 36}        # [LBP], § 10c EStG
# Plafonds des cotisations (ancien droit) : (Vorwegabzug, taux de réduction du Vorwegabzug, Grundhöchstbetrag)
# ; la moitié de l'excédent est déductible jusqu'à la moitié du Grundhöchstbetrag.
PLAFONDS = {(1950, 1957): (0, 0, 1000),          # [BT481] ; seulement si veranlagung=True avant 1975
            (1958, 1974): (0, 0, 1100),          # [SV60] (1960) ; autres années [H]
            (1975, 1989): (0, 0, 2340),          # [BUL] (1988) ; 1975-1987 et Vorwegabzug ignoré [H]
            (1990, 1992): (4000, .12, 2340),     # [BUL] (Vorwegabzug) ; Grundhöchstbetrag 2 340 maintenu [H]
            (1993, 2001): (6000, .16, 2610),     # [LBP] (ZinsabschlagG, en vigueur 1993 [H]) ; 2000 recoupé OCDE
            (2002, 2004): (3068, .16, 1334)}     # [WVP], Juraforum
VORWEGABZUG_APRES_2004 = {(2005, 2010): 3068, (2011, 2011): 2700, (2012, 2012): 2400, (2013, 2013): 2100,
                          (2014, 2014): 1800, (2015, 2015): 1500, (2016, 2016): 1200, (2017, 2017): 900,
                          (2018, 2018): 600, (2019, 2019): 300}                         # [WVP]
# Après 2004, pour estimer les parts retraite et chômage quand seul le total est fourni :
TAUX_RV = {(2005, 2006): 19.5, (2007, 2011): 19.9, (2012, 2012): 19.6, (2013, 2014): 18.9, (2015, 2017): 18.7,
           (2018, 2025): 18.6}                                                          # [WBS], taux total
TAUX_AV = {(2005, 2006): 6.5, (2007, 2007): 4.2, (2008, 2008): 3.3, (2009, 2010): 2.8, (2011, 2018): 3.0,
           (2019, 2019): 2.5, (2020, 2022): 2.4, (2023, 2025): 2.6}                    # [WBS], taux total
BBG_RV = {2005: 62400, 2006: 63000, 2007: 63000, 2008: 63600, 2009: 64800, 2010: 66000, 2011: 66000,
          2012: 67200, 2013: 69600, 2014: 71400, 2015: 72600, 2016: 74400, 2017: 76200, 2018: 78000,
          2019: 80400, 2020: 82800, 2021: 85200, 2022: 84600, 2023: 87600, 2024: 90600, 2025: 96600}  # [WBB] Ouest


def _plafonne(cot, brut, vorweg, reduc, grund):
    """Déduction des cotisations selon l'ancien § 10 Abs. 3 EStG : Vorwegabzug, puis Grundhöchstbetrag,
    puis moitié du reste dans la limite de la moitié du Grundhöchstbetrag."""
    v1 = min(cot, max(0.0, vorweg - reduc * brut))
    reste = cot - v1
    v2 = min(reste, grund)
    v3 = min((reste - v2) / 2, grund / 2)
    return v1 + v2 + v3


def deduction_cotisations(annee, brut, cot, cot_retraite=None, cot_chomage=None, veranlagung=False):
    """Dépenses spéciales déduites (forfait compris), dans la monnaie de l'année."""
    if annee < 1975:
        pausch = _par_annee(annee, SA_PAUSCH)
        if not veranlagung:
            return pausch
        return max(pausch, _plafonne(cot, brut, *_par_annee(annee, PLAFONDS)))
    if annee < 2005:
        return _par_annee(annee, SA_PAUSCH) + _plafonne(cot, brut, *_par_annee(annee, PLAFONDS))
    # Depuis 2005 (Alterseinkünftegesetz)
    plafond_rv = BBG_RV[annee]
    if cot_retraite is None:
        cot_retraite = _par_annee(annee, TAUX_RV) / 200 * min(brut, plafond_rv)
    if cot_chomage is None:
        cot_chomage = _par_annee(annee, TAUX_AV) / 200 * min(brut, plafond_rv)
    if cot_retraite + cot_chomage > cot:              # total fourni trop faible : on réduit au prorata
        k = cot / (cot_retraite + cot_chomage)
        cot_retraite, cot_chomage = cot_retraite * k, cot_chomage * k
    autres = cot - cot_retraite - cot_chomage           # maladie + dépendance
    facteur = min(1.0, 0.20 + 0.04 * (annee - 2005)) if annee < 2023 else 1.0      # [WVP]
    retraite = facteur * cot_retraite
    if annee < 2010:
        nouveau = retraite + min(autres + cot_chomage, 1500)                          # [WVP]
    else:
        base_maladie = autres * (1 - 0.04 * 0.85)                                       # [H], voir en-tête
        nouveau = retraite + max(min(autres + cot_chomage, 1900), base_maladie)        # [WVP]
    if annee <= 2019:                                   # comparaison avec l'ancien droit [WVP]
        ancien = _plafonne(cot, brut, _par_annee(annee, VORWEGABZUG_APRES_2004), .16, 1334)
        nouveau = max(nouveau, ancien)
    return _par_annee(annee, SA_PAUSCH) + nouveau


def revenu_imposable(annee, brut, cot, cot_retraite=None, cot_chomage=None, veranlagung=False,
                     weihnachtsfreibetrag=True):
    """zvE dans la monnaie de l'année (brut et cotisations déjà dans cette monnaie)."""
    z = brut - min(brut, _par_annee(annee, WK))
    z -= _par_annee(annee, ARBEITNEHMERFREIBETRAG)
    if weihnachtsfreibetrag:
        z -= _par_annee(annee, WEIHNACHTSFREIBETRAG)
    z -= deduction_cotisations(annee, brut, cot, cot_retraite, cot_chomage, veranlagung)
    z -= _par_annee(annee, TARIFFREIBETRAG)
    return max(z, 0.0)


# ------------------------------------------------------------------------------------------------------------
# 3. Solidaritätszuschlag [WSZ], [GR]
# ------------------------------------------------------------------------------------------------------------
SOLI = {(1991, 1992): (3.75, 0, None),      # 7,5 % pendant six mois de chaque année : moyenne annuelle 3,75 %
        (1995, 1997): (7.5, 1332, 20.0),    # DM
        (1998, 2001): (5.5, 1836, 20.0),    # DM
        (2002, 2020): (5.5, 972, 20.0),     # EUR
        (2021, 2022): (5.5, 16956, 11.9), (2023, 2023): (5.5, 17543, 11.9), (2024, 2024): (5.5, 18130, 11.9),
        (2025, 2025): (5.5, 19950, 11.9)}


def solidaritaetszuschlag(annee, est):
    p = _par_annee(annee, SOLI)
    if not p:
        return 0.0
    taux, freigrenze, transition = p
    if est <= freigrenze:
        return 0.0
    s = taux / 100 * est
    if transition is not None:
        s = min(s, transition / 100 * (est - freigrenze))
    return math.floor(s * 100) / 100


# ------------------------------------------------------------------------------------------------------------
# 4. Fonction principale
# ------------------------------------------------------------------------------------------------------------
def impot(annee, brut_annuel_eur, cotisations_salariales_eur, cot_retraite_eur=None, cot_chomage_eur=None,
          veranlagung=False, weihnachtsfreibetrag=True, detail=False):
    """Impôt annuel en euros : {"est": Einkommensteuer/Lohnsteuer, "soli": Solidaritätszuschlag}.

    cotisations_salariales_eur : total des cotisations sociales salariales de l'année (euros).
    cot_retraite_eur, cot_chomage_eur : parts retraite et chômage (facultatif, utile depuis 2005 ; à défaut,
        estimées par taux légal x min(brut, plafond retraite)).
    veranlagung : avant 1975, déduire les cotisations réelles dans la limite des plafonds au lieu du seul forfait.
    weihnachtsfreibetrag : appliquer l'abattement de Noël (1951-1989).
    detail : ajoute zvE et déduction des cotisations (dans la monnaie de l'année).
    """
    if not 1950 <= annee <= 2025:
        raise ValueError("années couvertes : 1950-2025")
    k = DM if annee < 2002 else 1.0
    conv = lambda x: None if x is None else x * k        # noqa: E731
    brut, cot = brut_annuel_eur * k, cotisations_salariales_eur * k
    zve = revenu_imposable(annee, brut, cot, conv(cot_retraite_eur), conv(cot_chomage_eur), veranlagung,
                           weihnachtsfreibetrag)
    est = bareme(annee, zve)
    soli = solidaritaetszuschlag(annee, est)
    out = {"est": round(est / k, 2), "soli": round(soli / k, 2)}
    if detail:
        out.update({"zve": zve, "monnaie": "DM" if k != 1.0 else "EUR",
                    "deduction_cotisations": deduction_cotisations(annee, brut, cot, conv(cot_retraite_eur),
                                                                   conv(cot_chomage_eur), veranlagung)})
    return out


# ------------------------------------------------------------------------------------------------------------
# 5. Validation : python3 impot_de.py
# ------------------------------------------------------------------------------------------------------------
# Calculateur officiel BMF (bmf-steuerrechner.de, Lohnsteuer, classe I, sans Kirchensteuer, interrogé le 15.12.2026) :
# (formulaire, brut) -> (Lohnsteuer, Soli). Assurance-dépendance avec majoration « sans enfant » et Zusatzbeitrag
# moyen saisis à partir de 2010 (2010 : formulaire sans Zusatzbeitrag). 2015 : version « Dezember » (barème
# rétroactif) ; 2023 : version « bis Juni ».
BMF_RECHNER = {
    (2002, 40000): (8955, 492.52), (2002, 60000): (17740, 975.70),
    (2005, 40000): (8068, 443.74), (2005, 60000): (15763, 866.96),
    (2010, 40000): (6897, 379.33), (2010, 60000): (13955, 767.52),
    (2015, 40000): (6521, 358.65), (2015, 60000): (13181, 724.95),
    (2019, 40000): (6041, 332.25), (2019, 60000): (12177, 669.73),
    (2021, 40000): (5727, 0), (2021, 60000): (11534, 0),
    (2023, 40000): (5038, 0), (2023, 60000): (10378, 0),
    (2025, 40000): (4518, 0), (2025, 60000): (9561, 0),
}
# Cotisations salariales correspondant aux hypothèses saisies (taux salarié en % : retraite, chômage,
# maladie y compris Zusatzbeitrag, dépendance y compris majoration sans enfant ; plafonds retraite et maladie).
# Taux maladie et dépendance de mémoire [H] : ils n'entrent que dans le contrôle, pas dans le module.
_SV_TEST = {2002: (9.55, 3.25, 7.0, 0.85, 54000, 40500), 2005: (9.75, 3.25, 7.55, 1.1, 62400, 42300),
            2010: (9.95, 1.4, 7.9, 1.225, 66000, 45000), 2015: (9.35, 1.5, 8.2, 1.425, 72600, 49500),
            2019: (9.3, 1.25, 7.75, 1.775, 80400, 54450), 2021: (9.3, 1.2, 7.95, 1.775, 85200, 58050),
            2023: (9.3, 1.3, 8.1, 1.875, 87600, 59850), 2025: (9.3, 1.3, 8.55, 2.4, 96600, 66150)}


def _cot_test(annee, brut):
    rv, av, kv, pv, bbg_rv, bbg_kv = _SV_TEST[annee]
    r, a = rv / 100 * min(brut, bbg_rv), av / 100 * min(brut, bbg_rv)
    return r + a + (kv + pv) / 100 * min(brut, bbg_kv), r, a


def validation(ocde_csv=None):
    lignes = []
    for (a, b), (ls, so) in sorted(BMF_RECHNER.items()):
        cot, r, c = _cot_test(a, b)
        t = impot(a, b, cot, r, c)
        lignes.append(("BMF-Rechner", a, b, ls + so, t["est"] + t["soli"]))
    # BMF, Datensammlung zur Steuerpolitik (ledig, Durchschnittsverdiener ; impôt et cotisations en % du brut) :
    # 1960-1990 d'après Haufe (Hilbert/Wolf, ABC-Führer LSt, d'après Datensammlung 2022), 1992-2022 d'après bpb.
    bmf = {1960: (3144, 10.2, 12.2), 1970: (7076, 15.0, 13.2), 1980: (15180, 16.9, 16.2), 1990: (21479, 16.8, 17.7),
           1992: (21883, 17.6, 18.4), 1995: (24031, 19.1, 19.6), 1998: (24704, 18.7, 21.1),
           2000: (25479, 17.9, 20.6), 2003: (26214, 16.8, 21.0), 2007: (27196, 15.4, 20.3),
           2012: None, 2016: (33326, 14.5, 20.7), 2020: (36213, 14.3, 20.1), 2022: (38728, 13.6, 20.3)}
    for a, v in bmf.items():
        if v:
            b, p_imp, p_cot = v
            t = impot(a, b, b * p_cot / 100)
            lignes.append(("BMF-Datensammlung", a, b, b * p_imp / 100, t["est"] + t["soli"]))
    # Barèmes de retenue publiés (sans abattement de Noël, qui ne s'imputait que sur la paie de décembre) :
    # 1955 : Jahreslohnsteuertabelle du projet [BT481], salaire 2 287-2 336,99 DM -> 49 DM ;
    # 1960 : tableau de [SV60], salaire 11 310-11 339,99 DM -> 1 850 DM.
    for a, b_dm, ls_dm in ((1955, 2312, 49), (1960, 11325, 1850)):
        t = impot(a, b_dm / DM, 0, weihnachtsfreibetrag=False)
        lignes.append(("Lohnsteuertabelle", a, round(b_dm / DM), ls_dm / DM, t["est"]))
    # 1990 : [BUL], salarié moyen, 3 500 DM par mois + 13e mois -> « environ 620 DM » par mois, 8 060 DM par an ;
    # cotisations prises à 17,7 % (taux de la Datensammlung 1990).
    t = impot(1990, 45500 / DM, 45500 * .177 / DM)
    lignes.append(("Bulletin 1988", 1990, round(45500 / DM), 13 * 620 / DM, t["est"]))
    # OCDE, Taxing Wages (célibataire, 67 / 100 / 167 % du salaire moyen ; impôt central = ESt + Soli ;
    # cotisations salariales de l'OCDE en entrée). Calcul d'imposition annuelle (Veranlagung).
    if ocde_csv:
        import csv
        d = {}
        for r in csv.DictReader(open(ocde_csv, encoding="utf-8")):
            if r["REF_AREA"] == "DEU":
                d[(r["MEASURE"], r["INCOME_PRINCIPAL"], int(r["TIME_PERIOD"]))] = float(r["OBS_VALUE"])
        for a in (2000, 2001, 2002, 2005, 2008, 2010, 2013, 2015, 2019, 2023, 2025):
            for niv in ("AW67", "AW100", "AW167"):
                # montants en euros, y compris avant 2002 (DM convertis par l'OCDE : abattements 2000 = 6 023 DM)
                b, cot, ref = d[("GEBT", niv, a)], d[("EECSSC", niv, a)], d[("CGITFP", niv, a)]
                t = impot(a, b, cot)
                lignes.append(("OCDE " + niv, a, round(b), ref, t["est"] + t["soli"]))
    return lignes


if __name__ == "__main__":
    import sys
    from pathlib import Path
    f = Path(__file__).resolve().parent / "donnees" / "ocde_taxing_wages_celibataire.csv"
    print(f"{'source':20s} {'année':>5s} {'brut EUR':>9s} {'réf. EUR':>9s} {'calculé':>9s} {'écart':>7s}")
    for src, a, b, ref, calc in validation(f if f.exists() else None):
        ecart = (calc / ref - 1) * 100 if ref else float("nan")
        print(f"{src:20s} {a:5d} {b:9.0f} {ref:9.0f} {calc:9.0f} {ecart:6.1f}%")
    sys.exit(0)
