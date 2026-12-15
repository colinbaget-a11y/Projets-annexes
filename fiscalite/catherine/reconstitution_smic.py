"""Même décomposition que reconstitution.py, pour un salarié à temps plein payé au SMIC (1951-2020, euros de 2026).
Lancer depuis fiscalite/ :  python3 catherine/reconstitution_smic.py
Sortie : catherine/sorties/reconstitution_smic.csv.

Sources (Insee, séries longues sur les salaires, insee.fr/fr/statistiques/8660332) :
- SMIC39 (40 puis 39 heures, 1951-1999) et SMIC35 (35 heures, à partir de 2000) : SMIC mensuel brut, net, et coût
  employeur au SMIC, allègements généraux de cotisations compris (hors CICE, crédit d'impôt) ;
- CS1, CS3, CP1, CP2 : taux légaux par cotisation ; INFLATION : prix.
Hypothèses [H] :
- 2000-2005 : salaire mensuel au niveau de la garantie mensuelle de rémunération (voir heures_gmr) ;
- les allègements (écart entre le taux légal et le taux effectif au SMIC) sont imputés d'abord sur les cotisations non
  contributives, puis sur la retraite (voir la boucle) ; le coût employeur est net du CICE en 2013-2018 (commun.py) ;
- avant 1968, même partage de l'assurance sociale que pour le salaire moyen.
"""
import csv
from pathlib import Path

sys_path_ici = str(Path(__file__).resolve().parent)
import sys as _sys  # noqa: E402
_sys.path.insert(0, sys_path_ici)
from commun import INFL_2024_2026, CICE, part_globale_ss1  # noqa: E402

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
I26 = INF[2023]["INFLATION"] * INFL_2024_2026
V_SAL = CS1[1968]["SS3"] / (CS1[1968]["SS1"] + CS1[1968]["SS3"])
V_PAT = CP1[1968]["SS3"] / (CP1[1968]["SS1"] + CP1[1968]["SS3"])

def heures_gmr(a):
    """Durée mensuelle rémunérée d'un salarié au SMIC à temps plein. 1951-1999 : 40 puis 39 heures (série SMIC39).
    2000-2005 : passage aux 35 heures avec maintien du salaire mensuel par la garantie mensuelle de rémunération (GMR),
    fixée en 2000 à 169 heures au SMIC horaire puis moins revalorisée que le SMIC, jusqu'à la convergence de juillet 2005
    sur 151,67 heures [H : rapprochement linéaire]. À partir de 2006 : 151,67 heures (série SMIC35)."""
    if a < 2000:
        return None
    if a >= 2006:
        return 151.67
    return 169.0 - (169.0 - 151.67) * (a - 2000) / 5.5


rows = []
for a in range(1951, 2021):
    if a < 2000:
        s = S39[a]
        brut, net, cout = s["SMICBM"], s["SMICNM"], s["COUT_SMICM"]
        effectif = 100 * (cout / brut - 1)
    else:
        s = S35[a]
        brut = s["SMICBH"] * heures_gmr(a)
        effectif = 100 * (s["COUT_SMICM"] / s["SMICBM"] - 1)      # taux employeur effectif au SMIC 35 heures (Insee)
        net = brut * (1 - CS3[a]["INF1NC"] / 100)
        cout = brut * (1 + effectif / 100)
    cout -= brut * CICE.get(a, 0.0) / 100                        # coût net du CICE (2013-2018)
    c1, p1 = CS1[a], CP1[a]
    ret_s = c1["SS3"] + c1["SS5"] + c1["RET1"] + c1["AGFF1"] + c1["RET5"] + c1["RET7"]
    ret_p = p1["SS3"] + p1["RET1"] + p1["AGFF1"] + p1["RET5"] + p1["RET7"]
    ret_s += part_globale_ss1(CS1, a) * V_SAL
    ret_p += part_globale_ss1(CP1, a) * V_PAT
    legal = CP2[a]["INF1NC"]
    alleg = max(0.0, legal - effectif)
    # Imputation des allègements [convention] : d'abord sur les cotisations non contributives qu'ils couvrent (famille dès
    # 1993 ; maladie dès septembre 1995 ; CSA et FNAL dès 2015 ; chômage au 1er octobre 2019), puis sur la vieillesse
    # de base (à partir de 1996) et la retraite complémentaire (à partir de 2019). Au SMIC, cette règle est exacte en
    # 1995-1999 (ristourne = maladie + famille) et en 2019 (réduction générale annulant tout son périmètre).
    non_contrib = p1["SS5"]
    if a >= 1995:
        non_contrib += p1["SS1"]
    if a >= 2015:
        non_contrib += p1["CSA"] + p1["FNAL1"]
    if a >= 2019:
        non_contrib += p1["ASS1"] * (0.25 if a == 2019 else 1.0)
    reste = max(0.0, alleg - non_contrib)
    contrib = (p1["SS3"] if a >= 1996 else 0.0) + (p1["RET5"] + p1["RET7"] if a >= 2019 else 0.0)
    alleg_ret = min(reste, contrib)
    k = I26 / INF[a]["INFLATION"]
    r = dict(annee=a, brut=brut * k, net=net * k, cout=cout * k, csg=brut * k * c1["CSG1"] / 100,
             ret=brut * k * (ret_s + ret_p - alleg_ret) / 100, allegements=brut * k * alleg / 100,
             cice=brut * k * CICE.get(a, 0.0) / 100, taux_legal_employeur=legal, taux_effectif_employeur=effectif,
             heures=heures_gmr(a) or s["DUREE"])
    r["autres"] = r["cout"] - r["net"] - r["csg"] - r["ret"]
    rows.append(r)
with open(OUT / "reconstitution_smic.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
for r in rows:
    if r["annee"] % 5 == 0 or r["annee"] in (1993, 1998, 2019):
        print(r["annee"], {k: round(v) for k, v in r.items() if k not in ("annee",)})
