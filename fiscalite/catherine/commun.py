"""Paramètres communs aux reconstitutions (décembre 2026, après contre-vérification)."""
# Prix : indice Insee (INFLATION, base 100 en 1951) jusqu'en 2023, puis +2,0 % en 2024 et +0,9 % en 2025 (Insee,
# moyennes annuelles) et +2,1 % en 2026 [H : moyenne des glissements annuels de janvier à novembre 2026, Insee].
INFL_2024_2026 = 1.020 * 1.009 * 1.021
# CICE (crédit d'impôt, salaires jusqu'à 2,5 SMIC), en % du brut : remplacé en 2019 par une baisse de 6 points de la
# cotisation maladie. Retranché du coût employeur pour que 2013-2018 et 2019 soient comparables (Sénat, rapport l18-147).
CICE = {2013: 4.0, 2014: 6.0, 2015: 6.0, 2016: 6.0, 2017: 7.0, 2018: 6.0}


def part_globale_ss1(cs, a):
    """Part de la colonne SS1 (maladie) qui est encore l'assurance sociale globale (maladie + vieillesse), avant la
    séparation des risques au 1er octobre 1967 : toute la colonne avant 1967 ; en 1967, neuf mois, soit SS1 moins un
    trimestre au taux maladie de 1968."""
    if a < 1967:
        return cs[a]["SS1"]
    if a == 1967:
        return cs[1967]["SS1"] - 0.25 * cs[1968]["SS1"]
    return 0.0
