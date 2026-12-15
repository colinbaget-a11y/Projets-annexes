"""Paramètres allemands (Allemagne de l'Ouest jusqu'en 1990, Allemagne ensuite ; barèmes « Ouest » après 1990).

Taux en % du brut (part salarié + part employeur), plafonds mensuels (BBG) en DM jusqu'en 2001, en euros ensuite.
Sources :
  [DRV]  Deutsche Rentenversicherung, « Rentenversicherung in Zeitreihen 2026 », p. 259-262 et 265
         (copie texte : donnees/drv_zeitreihen_2026_*.txt) : taux annuels 1990-2026, points quinquennaux 1957-1985,
         taux de retraite annuels 1949-1956, plafonds quinquennaux 1957-2000 puis annuels.
  [WP]   Wikipédia allemande, « Beitragssatz » et « Beitragsbemessungsgrenze » (tables annuelles ; les valeurs
         recoupent [DRV] à chaque point quinquennal, sauf le plafond maladie avant 1970, voir KV_BBG).
  [M]    Valeur de mémoire, cohérente avec les points [DRV] qui l'encadrent, non vérifiée sur un texte.
  [I]    Interpolation linéaire entre deux valeurs sourcées.
Moyenne annuelle pondérée par les mois quand un taux change en cours d'année.
"""

DM = 1.95583


def _moy(*morceaux):
    """morceaux = (taux, nombre de mois)."""
    return sum(t * m for t, m in morceaux) / 12


def _interp(points):
    """points {année: valeur} -> valeurs annuelles interpolées linéairement."""
    a = sorted(points)
    out = {}
    for y0, y1 in zip(a, a[1:]):
        for y in range(y0, y1 + 1):
            out[y] = points[y0] + (points[y1] - points[y0]) * (y - y0) / (y1 - y0)
    return out


# --- Assurance vieillesse (allgemeine Rentenversicherung), taux total, moitié-moitié --------------------------
RV = {y: 10.0 for y in range(1950, 1956)}                      # [DRV] 1949-1955 : 10 %
RV[1956] = 11.0                                               # [DRV]
RV[1957] = _moy((11.0, 2), (14.0, 10))                        # [DRV]/[WP] 14 % à partir de mars 1957
RV.update({y: 14.0 for y in range(1958, 1968)})               # [DRV]/[WP]
RV.update({1968: 15.0, 1969: 16.0})                           # [WP]
RV.update({y: 17.0 for y in range(1970, 1973)})               # [DRV]/[WP]
RV.update({y: 18.0 for y in range(1973, 1981)})               # [DRV]/[WP]
RV.update({1981: 18.5, 1982: 18.0, 1983: _moy((18.0, 8), (18.5, 4)), 1984: 18.5,
           1985: _moy((18.7, 5), (19.2, 7)), 1986: 19.2})      # [DRV]/[WP]
RV.update({y: 18.7 for y in range(1987, 1991)})               # [DRV]/[WP]
RV.update({1991: _moy((18.7, 3), (17.7, 9)), 1992: 17.7, 1993: 17.5, 1994: 19.2, 1995: 18.6, 1996: 19.2,
           1997: 20.3, 1998: 20.3, 1999: _moy((20.3, 3), (19.5, 9)), 2000: 19.3, 2001: 19.1, 2002: 19.1})  # [DRV]
RV.update({y: 19.5 for y in range(2003, 2007)})
RV.update({y: 19.9 for y in range(2007, 2012)})
RV.update({2012: 19.6, 2013: 18.9, 2014: 18.9, 2015: 18.7, 2016: 18.7, 2017: 18.7})
RV.update({y: 18.6 for y in range(2018, 2027)})               # [DRV]

# --- Assurance maladie (GKV), taux moyen total y compris cotisation spéciale (2005-2014) et Zusatzbeitrag moyen -----
_kv_points = {1950: 6.0,     # [H] Statistisches Monatsheft Niedersachsen (taux moyen des membres obligatoires), lu en extrait
              1957: 7.8, 1960: 8.4, 1965: 9.8,                 # [DRV], moyennes annuelles
              1969: 9.8,     # [H] 1966-1969 non trouvés : maintenu au niveau de 1965
              1970: 8.2,     # [DRV] baisse liée au maintien du salaire en cas de maladie par l'employeur (Lohnfortzahlung, 1970)
              1975: 10.5, 1980: 11.4, 1985: 11.8,  # [DRV] ; années intermédiaires [I]
              1990: 12.6}  # sozialpolitik-aktuell tabII6 (DRV : 12,78 au 1er janvier) ; le BMF retient 12,5
KV = _interp(_kv_points)
KV.update({1991: 12.36, 1992: 12.71, 1993: 13.22, 1994: 13.17, 1995: 13.15, 1996: 13.48, 1997: 13.58, 1998: 13.62,
           1999: 13.60, 2000: 13.57, 2001: 13.58, 2002: 13.98, 2003: 14.31, 2004: 14.22,
           2005: 14.2,   # [WP]/sozialpolitik-aktuell (DRV donne 13,73, valeur de janvier hors 0,9 point)
           2006: 14.21, 2007: 14.80, 2008: 14.86, 2009: _moy((15.5, 6), (14.9, 6)), 2010: 14.9,
           2011: 15.5, 2012: 15.5, 2013: 15.5, 2014: 15.5,
           2015: 15.43, 2016: 15.68, 2017: 15.69, 2018: 15.67, 2019: 15.60, 2020: 15.59, 2021: 15.86, 2022: 15.95,
           2023: 16.10, 2024: 16.27, 2025: 17.49})              # [DRV], 1er janvier, Zusatzbeitrag moyen effectif inclus


def kv_part_salarie(a):
    """Part du taux maladie à la charge du salarié (points de %)."""
    t = KV[a]
    if a < 2005:
        return t / 2
    if a == 2005:
        return (t - 0.45) / 2 + 0.45          # 0,9 point salarié seul à partir de juillet 2005
    if a <= 2014:
        return (t - 0.9) / 2 + 0.9
    if a <= 2018:
        return 14.6 / 2 + (t - 14.6)          # Zusatzbeitrag à la charge du seul salarié
    return t / 2                              # parité rétablie en 2019


# --- Assurance chômage, moitié-moitié --------------------------------------------------------------------------
ALV = {}
ALV.update({y: 4.0 for y in range(1950, 1955)})               # [M]
ALV.update({1955: 3.0, 1956: 3.0})                            # [M]
ALV.update({y: 2.0 for y in range(1957, 1962)})               # [DRV] 1957 et 1960 : 2,0
ALV.update({1962: 1.4, 1963: 1.4})                            # [M]
ALV.update({y: 1.3 for y in range(1964, 1972)})               # [DRV] 1965 et 1970 : 1,3
ALV.update({1972: 1.7, 1973: 1.7, 1974: 1.7, 1975: 2.0})      # [M] ; 1975 [DRV]
ALV.update({y: 3.0 for y in range(1976, 1982)})               # [M] ; 1980 [DRV]
ALV.update({1982: 4.0, 1983: 4.6, 1984: 4.6, 1985: _moy((4.4, 5), (4.1, 7)), 1986: 4.0,
            1987: 4.3, 1988: 4.3, 1989: 4.3, 1990: 4.3})       # [M] ; 1985 et 1990 [DRV]
ALV.update({1991: _moy((4.3, 3), (6.8, 9)), 1992: 6.3})        # [DRV]
ALV.update({y: 6.5 for y in range(1993, 2007)})
ALV.update({2007: 4.2, 2008: 3.3, 2009: 2.8, 2010: 2.8})
ALV.update({y: 3.0 for y in range(2011, 2019)})
ALV.update({2019: 2.5, 2020: 2.4, 2021: 2.4, 2022: 2.4, 2023: 2.6, 2024: 2.6, 2025: 2.6})  # [DRV]

# --- Assurance dépendance (soziale Pflegeversicherung), depuis 1995 ; supplément « sans enfant » salarié seul -------
PV = {y: 0.0 for y in range(1950, 1995)}
PV.update({1995: 1.0, 1996: _moy((1.0, 6), (1.7, 6))})
PV.update({y: 1.7 for y in range(1997, 2008)})
PV.update({2008: _moy((1.7, 6), (1.95, 6))})
PV.update({y: 1.95 for y in range(2009, 2013)})
PV.update({2013: 2.05, 2014: 2.05, 2015: 2.35, 2016: 2.35, 2017: 2.55, 2018: 2.55})
PV.update({y: 3.05 for y in range(2019, 2023)})
PV.update({2023: _moy((3.05, 6), (3.4, 6)), 2024: 3.4, 2025: 3.6})    # [DRV]
PV_SANS_ENFANT = {y: (0.25 if 2005 <= y <= 2021 else 0.0) for y in range(1950, 2026)}
PV_SANS_ENFANT.update({2022: 0.35, 2023: _moy((0.35, 6), (0.6, 6)), 2024: 0.6, 2025: 0.6})  # [DRV] note 2

# --- Plafonds mensuels (Beitragsbemessungsgrenzen), Ouest ------------------------------------------------------
RV_BBG = {y: 600.0 for y in range(1950, 1957)}  # [H] non contraignant pour un salaire moyen de l'époque
RV_BBG.update({1957: 750, 1958: 750, 1959: 800})                # [DRV] 1957 ; [WP] 1959 (9 600 DM par an)
RV_BBG.update({1960: 850, 1961: 900, 1962: 950, 1963: 1000, 1964: 1100, 1965: 1200, 1966: 1300, 1967: 1400,
               1968: 1600, 1969: 1700, 1970: 1800, 1971: 1900, 1972: 2100, 1973: 2300, 1974: 2500, 1975: 2800,
               1976: 3100, 1977: 3400, 1978: 3700, 1979: 4000, 1980: 4200, 1981: 4400, 1982: 4700, 1983: 5000,
               1984: 5200, 1985: 5400, 1986: 5600, 1987: 5700, 1988: 6000, 1989: 6100, 1990: 6300, 1991: 6500,
               1992: 6800, 1993: 7200, 1994: 7600, 1995: 7800, 1996: 8000, 1997: 8200, 1998: 8400, 1999: 8500,
               2000: 8600, 2001: 8700})                          # [WP], DM ; recoupé [DRV] tous les cinq ans
RV_BBG.update({2002: 4500, 2003: 5100, 2004: 5150, 2005: 5200, 2006: 5250, 2007: 5250, 2008: 5300, 2009: 5400,
               2010: 5500, 2011: 5500, 2012: 5600, 2013: 5800, 2014: 5950, 2015: 6050, 2016: 6200, 2017: 6350,
               2018: 6500, 2019: 6700, 2020: 6900, 2021: 7100, 2022: 7050, 2023: 7300, 2024: 7550,
               2025: 8050})                                       # euros, [DRV]/[WP]

# Maladie : [DRV] donne 660 DM en 1957 et 1960, 900 DM en 1965, 1 200 DM en 1970 ; [WP] donne 75 % du plafond
# retraite dès 1960, règle qui n'a été introduite qu'en 1971 : on suit [DRV].
KV_BBG = {1950: 375, 1951: 375}                                  # [M]
KV_BBG.update({y: 500 for y in range(1952, 1957)})               # [M]
KV_BBG[1957] = _moy((500, 8), (660, 4))                          # [M] relèvement de septembre 1957
KV_BBG.update({y: 660 for y in range(1958, 1965)})               # [DRV] 1960
KV_BBG[1965] = _moy((660, 8), (900, 4))                          # [DRV] 900 en 1965 ; date (septembre) [M]
KV_BBG.update({y: 900 for y in range(1966, 1970)})               # [H]
KV_BBG[1970] = 1200                                              # [DRV]
KV_BBG.update({y: 0.75 * RV_BBG[y] for y in range(1971, 2003)})  # règle des 75 % ([WP], recoupé [DRV])
KV_BBG.update({2003: 3450, 2004: 3487.5, 2005: 3525, 2006: 3562.5, 2007: 3562.5, 2008: 3600, 2009: 3675,
               2010: 3750, 2011: 3712.5, 2012: 3825, 2013: 3937.5, 2014: 4050, 2015: 4125, 2016: 4237.5,
               2017: 4350, 2018: 4425, 2019: 4537.5, 2020: 4687.5, 2021: 4837.5, 2022: 4837.5, 2023: 4987.5,
               2024: 5175, 2025: 5512.5})                        # [DRV]

# Chômage : [DRV] 750 DM en 1957, 1960 et 1965, égal au plafond retraite en 1970 et ensuite.
ALV_BBG = {y: KV_BBG[y] for y in range(1950, 1957)}              # [H]
ALV_BBG.update({y: 750 for y in range(1957, 1970)})              # [DRV] 1957, 1960, 1965 ; autres années [H]
ALV_BBG.update({y: RV_BBG[y] for y in range(1970, 2026)})


def en_euros(a, montant):
    """Montant de l'année a exprimé en DM jusqu'en 2001 -> euros."""
    return montant / DM if a < 2002 else montant


# --- Primes annuelles (Sonderzahlungen) -------------------------------------------------------------------------
# La série Destatis est mensuelle hors primes. Le salaire moyen OCDE (Taxing Wages, temps plein, primes comprises)
# vaut en moyenne 1,095 fois douze mois de la série Destatis Allemagne entière sur 2000-2021 : on retient 1,09 pour
# toute la période [H] (les primes de Noël étaient sans doute moins répandues dans les années 1950).
PRIMES = 1.09

# --- Prix -----------------------------------------------------------------------------------------------------
# Destatis : indice des prix « ménages d'ouvriers et employés à revenu moyen » 1948-1961, « tous ménages » Ouest
# 1962-1991, IPC Allemagne 1991-2022 (xlsx « lange Reihen ») ; 2023 +5,9 %, 2024 +2,2 %, 2025 +2,2 % (Destatis,
# communiqué du 16 janvier 2026) ; 2026 : +2,0 % [H].
INFL_APRES_2022 = {2023: 5.9, 2024: 2.2, 2025: 2.2, 2026: 2.0}
