"""Coût employeur mensuel d'un salarié allemand à temps plein, en euros de 2026, décomposé comme le graphique 1 de
S. Catherine : salaire net après impôt / impôt sur le revenu (+ Soli) / cotisations retraite (salarié + employeur) /
autres cotisations (maladie, chômage, dépendance). Allemagne de l'Ouest (Destatis, temps plein, série longue).

Deux niveaux : salaire moyen à temps plein, et 40 % de ce salaire (proche du Mindestlohn à temps plein 2015-2025).
Usage : python3 catherine/allemagne/reconstitution_de.py   (depuis fiscalite/)
Sorties : sorties/reconstitution_de.csv, sorties/controle_bmf.csv
"""
import csv
import sys
from pathlib import Path

import openpyxl

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import parametres_de as P  # noqa: E402
from impot_de import impot  # noqa: E402

D = ICI / "donnees"
S = ICI / "sorties"
S.mkdir(exist_ok=True)

# --- salaire brut mensuel moyen à temps plein, hors primes, Ouest (euros ; DM convertis par Destatis) ---------
SAL = {int(r["annee"]): float(r["ouest_mensuel_eur"]) for r in csv.DictReader(open(D / "destatis_vollzeit.csv"))}

# --- prix ------------------------------------------------------------------------------------------------------
wb = openpyxl.load_workbook(D / "vpilr.xlsx", read_only=True, data_only=True)
de, ouest, moyen = {}, {}, {}
for r in wb["JD_Index"].iter_rows(values_only=True):
    if r[0] and str(r[0])[:4].isdigit():
        y = int(str(r[0])[:4])
        for dico, k in ((de, 1), (ouest, 3), (moyen, 5)):
            if isinstance(r[k], (int, float)):
                dico[y] = float(r[k])
PRIX = {}
for y in range(1948, 1962):
    PRIX[y] = moyen[y] / moyen[1962] * ouest[1962]
for y in range(1962, 1992):
    PRIX[y] = ouest[y]
for y in range(1992, 2023):
    PRIX[y] = PRIX[1991] * de[y] / de[1991]
for y in range(2023, 2027):
    PRIX[y] = PRIX[y - 1] * (1 + P.INFL_APRES_2022[y] / 100)
EUR26 = {y: PRIX[2026] / PRIX[y] for y in PRIX}


def cas(a, part):
    """Montants annuels (euros courants) pour un salarié à `part` du salaire moyen à temps plein, année a."""
    brut = 12 * SAL[a] * P.PRIMES * part
    conv = P.DM if a < 2002 else 1.0          # pour comparer aux plafonds exprimés en DM
    base = lambda bbg: min(brut, 12 * P.en_euros(a, bbg))  # noqa: E731
    b_rv, b_kv, b_alv = base(P.RV_BBG[a]), base(P.KV_BBG[a]), base(P.ALV_BBG[a])
    kv_s = P.kv_part_salarie(a)
    sal = {"rv": b_rv * P.RV[a] / 200, "kv": b_kv * kv_s / 100, "alv": b_alv * P.ALV[a] / 200,
           "pv": b_kv * (P.PV[a] / 2 + P.PV_SANS_ENFANT[a]) / 100}
    emp = {"rv": b_rv * P.RV[a] / 200, "kv": b_kv * (P.KV[a] - kv_s) / 100, "alv": b_alv * P.ALV[a] / 200,
           "pv": b_kv * P.PV[a] / 200}
    cs = sum(sal.values())
    t = impot(a, brut, cs)
    ir = t["est"] + t["soli"]
    return {"brut": brut, "cot_sal": cs, "cot_emp": sum(emp.values()), "ret": sal["rv"] + emp["rv"],
            "autres": cs + sum(emp.values()) - sal["rv"] - emp["rv"], "ir": ir, "net": brut - cs,
            "net_apres_ir": brut - cs - ir, "cout": brut + sum(emp.values()),
            "plafond_kv": brut > 12 * P.en_euros(a, P.KV_BBG[a]), "conv": conv}


if __name__ == "__main__":
    lignes = []
    for a in range(1950, 2026):
        for nom, part in (("moyen", 1.0), ("bas", 0.4)):
            c = cas(a, part)
            k = EUR26[a] / 12
            lignes.append({"annee": a, "niveau": nom, **{x: round(c[x] * k, 1) for x in
                          ("brut", "net", "net_apres_ir", "ir", "ret", "autres", "cout")},
                           "plafond_kv_atteint": int(c["plafond_kv"]),
                           "ir_pct_brut": round(100 * c["ir"] / c["brut"], 2),
                           "cot_sal_pct_brut": round(100 * c["cot_sal"] / c["brut"], 2),
                           "cot_emp_pct_brut": round(100 * c["cot_emp"] / c["brut"], 2)})
    with open(S / "reconstitution_de.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(lignes[0]))
        w.writeheader()
        w.writerows(lignes)

    # Contrôle : cas-type du BMF (célibataire, salaire moyen VGR) recalculé avec nos paramètres.
    DRV = {int(r["annee"]): float(r["durchschnittsentgelt_annuel_dm_ou_eur"])
           for r in csv.DictReader(open(D / "drv_durchschnittsentgelt.csv"))}
    ctrl = []
    for r in csv.DictReader(open(D / "bmf_durchschnittsverdiener_ledig.csv")):
        a = int(r["annee"])
        brut = float(r["brut_annuel_eur"]) if r["brut_annuel_eur"] else DRV[a] / P.DM
        sauve = SAL[a]
        SAL[a] = brut / (12 * P.PRIMES)
        c = cas(a, 1.0)
        SAL[a] = sauve
        ctrl.append({"annee": a, "brut_eur": round(brut), "source_brut": "BMF" if r["brut_annuel_eur"] else "DRV",
                     "impot_bmf": r["impot_pct_brut"], "impot_calcule": round(100 * c["ir"] / brut, 1),
                     "cot_bmf": r["cotisations_salariales_pct_brut"],
                     "cot_calcule": round(100 * c["cot_sal"] / brut, 1)})
    with open(S / "controle_bmf.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(ctrl[0]))
        w.writeheader()
        w.writerows(ctrl)
    for c in ctrl:
        print(c)
    for l in lignes:
        if l["annee"] in (1950, 1960, 1965, 1970, 1980, 1990, 2000, 2010, 2019, 2025):
            print(l)
