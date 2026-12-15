"""Reconstitution, sur données officielles, du graphique 1 du livre de Sylvain Catherine (coût employeur d'un salarié
non cadre au salaire moyen, 1950-2020, euros de 2026), avec la CSG et la CRDS séparées des autres cotisations.

Lancer depuis fiscalite/ :  python3 catherine/reconstitution.py <dossier des CSV Insee> <séries du graphique (json)>
Sorties : catherine/sorties/reconstitution.csv et .md.

Sources (Insee, « Séries longues sur les salaires dans le secteur privé, base Tous salariés », insee.fr/fr/statistiques/8660332) :
- TC01 : salaire net annuel moyen des salariés à temps complet, ensemble, euros courants (1951-2023) ;
- CS1, CS3 : cotisations salariales, détail par cotisation et taux par tranche de salaire brut (y compris CSG et CRDS),
  en % du salaire brut ; CP1, CP2 : cotisations employeurs, idem (taux légaux, hors accidents du travail et hors
  allègements généraux ; le CICE, crédit d'impôt, n'y figure pas) ;
- PLAFOND : plafond mensuel de la Sécurité sociale ; INFLATION : indice des prix, base 100 en 1951.
Hypothèses [H] :
- salarié non cadre, salaire = salaire net moyen à temps complet de l'ensemble des salariés (comme le graphique) ;
- avant octobre 1967, la cotisation d'assurances sociales couvrait ensemble maladie et vieillesse : elle est partagée
  selon le poids de la vieillesse dans le premier barème séparé (1968) ;
- 2020 : salaire de 2019 prolongé par l'évolution du salaire en EQTP (le salaire à temps complet intègre le chômage
  partiel) ;
- euros de 2026 et CICE : voir commun.py (le coût employeur de 2013-2018 est net du CICE, à la différence du
  graphique de S. Catherine).
"""
import csv
import json
import sys
from pathlib import Path

sys_path_ici = str(Path(__file__).resolve().parent)
import sys as _sys  # noqa: E402
_sys.path.insert(0, sys_path_ici)
from commun import INFL_2024_2026, CICE, part_globale_ss1  # noqa: E402

SRC = Path(sys.argv[1])
CATH = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
OUT = Path(__file__).resolve().parent / "sorties"
OUT.mkdir(exist_ok=True)


def lire(nom):
    with open(SRC / f"{nom}.csv", encoding="utf-8") as f:
        r = list(csv.reader(f, delimiter=";"))
    hdr = r[0]
    d = {}
    for row in r[1:]:
        if not row or not row[0][:4].isdigit():
            continue
        d.setdefault(int(row[0][:4]), {})
        for h, v in zip(hdr[1:], row[1:]):
            d[int(row[0][:4])][h] = 0.0 if v in ("so", "", "nd") else float(v.replace(",", "."))
    return d


def lire_tc01():
    out = {}
    with open(SRC / "TC01.csv", encoding="utf-8") as f:
        for row in csv.reader(f, delimiter=";"):
            if row[0].isdigit() and row[1] == "E":
                out[int(row[0])] = float(row[2].replace(",", "."))
    return out


TC, CS1, CS3, CP1, CP2, PLF, INF = (lire_tc01(), lire("CS1"), lire("CS3"), lire("CP1"), lire("CP2"), lire("PLAFOND"),
                                    lire("INFLATION"))
# 2020 : le salaire annuel à temps complet baisse (-3,8 %) parce qu'il intègre le chômage partiel ; comme le graphique de
# S. Catherine, on prolonge 2019 par l'évolution du salaire net moyen en équivalent temps plein (EQTP01, +3,6 %).
with open(SRC / "EQTP01.csv", encoding="utf-8") as f:
    EQ = {int(r[0]): float(r[2]) for r in csv.reader(f, delimiter=";") if r[0].isdigit() and r[1] == "E"}
TC[2020] = TC[2019] * EQ[2020] / EQ[2019]
ANNEES = [a for a in range(1951, 2021) if a in TC and a in CS1 and a in CP1 and a in PLF and a in INF]
I26 = INF[2023]["INFLATION"] * INFL_2024_2026          # indice 2026 (commun.py)

# partage de l'ancienne cotisation d'assurances sociales (maladie + vieillesse), d'après le barème de 1968
V_SAL = CS1[1968]["SS3"] / (CS1[1968]["SS1"] + CS1[1968]["SS3"])
V_PAT = CP1[1968]["SS3"] / (CP1[1968]["SS1"] + CP1[1968]["SS3"])


def tranches(cs, cp, plaf, g):
    """Taux moyens (en part du brut) pour un brut mensuel g : (salarial total, employeur total)."""
    bornes = [(0, 1, "INF1NC"), (1, 3, "DE1A3NC"), (3, 4, "DE3A4NC"), (4, 8, "DE4A8NC"), (8, 1e9, "SUP8NC")]
    s = p = 0.0
    for lo, hi, k in bornes:
        part = max(0.0, min(g, hi * plaf) - lo * plaf)
        s += part * cs[k] / 100
        p += part * cp[k] / 100
    return s / g, p / g


rows = []
for a in ANNEES:
    net = TC[a] / 12
    plaf = PLF[a]["PLFB"]
    # brut : résoudre net = brut × (1 − taux salarial moyen), taux par tranche (CS3, y compris CSG et CRDS)
    lo, hi = net, 3 * net
    for _ in range(60):
        g = (lo + hi) / 2
        ts, _ = tranches(CS3[a], CP2[a], plaf, g)
        lo, hi = (g, hi) if g * (1 - ts) < net else (lo, g)
    g = (lo + hi) / 2
    ts, tp = tranches(CS3[a], CP2[a], plaf, g)
    c1, p1 = CS1[a], CP1[a]
    f1 = min(g, plaf) / g                                    # part du brut sous le plafond
    f2 = 1 - f1
    # retraite : vieillesse de base (et veuvage), complémentaires (Arrco, Agirc-Arrco, AGFF, CEG, CET)
    ret_s = (f1 * (c1["SS3"] + c1["SS5"] + c1["RET1"] + c1["AGFF1"] + c1["RET5"] + c1["RET7"])
             + f2 * (c1["SS4"] + c1["SS6"] + c1["RET2"] + c1["AGFF2"] + c1["RET6"] + c1["RET8"] + c1["RET9"]))
    ret_p = (f1 * (p1["SS3"] + p1["RET1"] + p1["AGFF1"] + p1["RET5"] + p1["RET7"])
             + f2 * (p1["SS4"] + p1["RET2"] + p1["AGFF2"] + p1["RET6"] + p1["RET8"] + p1["RET9"]))
    ret_s += f1 * part_globale_ss1(CS1, a) * V_SAL          # assurance sociale globale avant octobre 1967 [H]
    ret_p += f1 * part_globale_ss1(CP1, a) * V_PAT
    csg = c1["CSG1"] if g <= 4 * plaf else c1["CSG2"]        # CSG et CRDS, % du brut (abattement d'assiette compris)
    k = I26 / INF[a]["INFLATION"]                            # passage en euros de 2026
    brut = g * k
    cout = brut * (1 + tp - CICE.get(a, 0.0) / 100)          # coût net du CICE (2013-2018)
    r = dict(annee=a, net=net * k, brut=brut, cout=cout, csg=brut * csg / 100, ret=brut * (ret_s + ret_p) / 100,
             cot_sal_hors=brut * (ts - csg / 100), cot_pat=brut * tp)
    r["autres"] = cout - r["net"] - r["csg"] - r["ret"]
    r["brut_sur_plafond"] = g / plaf
    for c in ("cout_employeur", "net_plus_retraite", "net", "net_apres_ir"):
        r["cath_" + c] = CATH[c].get(str(a))
    rows.append(r)

with open(OUT / "reconstitution.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)

L = ["# Graphique de S. Catherine : reconstitution sur données Insee", "",
     "Euros de 2026 par mois. Catherine : valeurs lues sur son graphique (SVG du site). « Écart » : reconstitution − Catherine.", "",
     "| Année | Net (Insee) | Net (Cath.) | Coût employeur | Coût (Cath.) | Retraite | Retraite (Cath.) | CSG-CRDS | Autres cotisations | Brut / plafond |",
     "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
for r in rows:
    if r["annee"] % 5 == 0 or r["annee"] in (1951, 1991, 1998, 2018, 2019):
        cr = (r["cath_net_plus_retraite"] or 0) - (r["cath_net"] or 0)
        L.append(f"| {r['annee']} | {r['net']:,.0f} | {r['cath_net'] or 0:,.0f} | {r['cout']:,.0f} | {r['cath_cout_employeur'] or 0:,.0f} | "
                 f"{r['ret']:,.0f} | {cr:,.0f} | {r['csg']:,.0f} | {r['autres']:,.0f} | {r['brut_sur_plafond']:.2f} |".replace(",", " "))
(OUT / "reconstitution.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
print(f"partage avant 1968 : vieillesse = {100 * V_SAL:.0f} % (salarié), {100 * V_PAT:.0f} % (employeur) de l'assurance sociale")
