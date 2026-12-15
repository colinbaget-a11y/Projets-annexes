"""Même décomposition que reconstitution.py, pour un salarié à temps plein payé au SMIC (1951-2020, euros de 2026).
Lancer depuis fiscalite/ :  python3 catherine/reconstitution_smic.py
Sortie : catherine/sorties/reconstitution_smic.csv.

Sources (Insee, séries longues sur les salaires, insee.fr/fr/statistiques/8660332) :
- SMIC39 (40 puis 39 heures, 1951-1999) et SMIC35 (35 heures, à partir de 2000) : SMIC mensuel brut, net, et coût
  employeur au SMIC, allègements généraux de cotisations compris (hors CICE, crédit d'impôt) ;
- CS1, CS3, CP1, CP2 : taux légaux par cotisation ; INFLATION : prix.
Hypothèses [H] :
- rupture en 2000 : passage de 39 à 35 heures (la garantie mensuelle de rémunération, qui maintenait le salaire des
  salariés déjà en poste jusqu'en 2005, n'est pas représentée) ;
- les allègements (écart entre le taux légal et le taux effectif au SMIC) sont imputés au prorata des cotisations qu'ils
  couvrent : allocations familiales en 1993-1994 ; cotisations de Sécurité sociale (maladie, vieillesse, famille) de 1995
  à 2014 ; plus la CSA et le FNAL à partir de 2015 ; plus la retraite complémentaire et l'assurance chômage à partir de
  2019. Les cotisations retraite employeur au SMIC sont donc nettes de la part des allègements qui les vise ;
- avant 1968, même partage de l'assurance sociale que pour le salaire moyen.
"""
import csv
from pathlib import Path

ICI = Path(__file__).resolve().parent
SRC = ICI / "donnees"
OUT = ICI / "sorties"


def lire(nom):
    with open(SRC / f"{nom}.csv", encoding="utf-8") as f:
        r = list(csv.reader(f, delimiter=";"))
    d = {}
    for row in r[1:]:
        if row and row[0][:4].isdigit():
            d[int(row[0][:4])] = {h: (0.0 if v in ("so", "", "nd") else float(v.replace(",", "."))) for h, v in zip(r[0][1:], row[1:])}
    return d


S39, S35, CS1, CS3, CP1, CP2, INF = (lire("SMIC39"), lire("SMIC35"), lire("CS1"), lire("CS3"), lire("CP1"), lire("CP2"),
                                     lire("INFLATION"))
I26 = INF[2023]["INFLATION"] * 1.020 * 1.009 * 1.010
V_SAL = CS1[1968]["SS3"] / (CS1[1968]["SS1"] + CS1[1968]["SS3"])
V_PAT = CP1[1968]["SS3"] / (CP1[1968]["SS1"] + CP1[1968]["SS3"])

rows = []
for a in range(1951, 2021):
    s = S35[a] if a >= 2000 else S39[a]
    brut, net, cout = s["SMICBM"], s["SMICNM"], s["COUT_SMICM"]
    c1, p1 = CS1[a], CP1[a]
    ret_s = c1["SS3"] + c1["SS5"] + c1["RET1"] + c1["AGFF1"] + c1["RET5"] + c1["RET7"]
    ret_p = p1["SS3"] + p1["RET1"] + p1["AGFF1"] + p1["RET5"] + p1["RET7"]
    if a < 1968 and c1["SS3"] == 0:
        ret_s += c1["SS1"] * V_SAL
        ret_p += p1["SS1"] * V_PAT
    legal = CP2[a]["INF1NC"]
    effectif = 100 * (cout / brut - 1)
    alleg = max(0.0, legal - effectif)
    # cotisations employeur couvertes par les allègements, et part retraite de ces cotisations
    if a <= 1994:
        couv, couv_ret = p1["SS5"], 0.0
    else:
        couv, couv_ret = p1["SS7"], p1["SS3"]
        if a >= 2015:
            couv += p1["CSA"] + p1["FNAL1"]
        if a >= 2019:
            couv += p1["RET5"] + p1["RET7"] + p1["ASS1"]
            couv_ret += p1["RET5"] + p1["RET7"]
    alleg_ret = alleg * couv_ret / couv if couv else 0.0
    k = I26 / INF[a]["INFLATION"]
    r = dict(annee=a, brut=brut * k, net=net * k, cout=cout * k, csg=brut * k * c1["CSG1"] / 100,
             ret=brut * k * (ret_s + ret_p - alleg_ret) / 100, allegements=brut * k * alleg / 100,
             taux_legal_employeur=legal, taux_effectif_employeur=effectif)
    r["autres"] = r["cout"] - r["net"] - r["csg"] - r["ret"]
    rows.append(r)
with open(OUT / "reconstitution_smic.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
for r in rows:
    if r["annee"] % 5 == 0 or r["annee"] in (1993, 1998, 2019):
        print(r["annee"], {k: round(v) for k, v in r.items() if k not in ("annee",)})
