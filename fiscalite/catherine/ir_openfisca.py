"""Impôt sur le revenu d'un célibataire sans enfant au SMIC et au salaire moyen, 2002-2020, avec OpenFisca-France
(droit de chaque année ; OpenFisca ne couvre pas les années antérieures à 2002). Lancer avec un Python où
openfisca-france est installé, depuis fiscalite/ :  <python> catherine/ir_openfisca.py
Salaire imposable = brut × (1 − cotisations salariales hors CSG − CSG déductible), taux Insee (CS2) et CSG déductible
légale (5,1 % jusqu'en 2017, 6,8 % ensuite, sur l'assiette après abattement de 3 % puis 1,75 % à partir de 2012).
Sortie : catherine/sorties/ir_openfisca.csv (euros courants par an)."""
import csv
from pathlib import Path
from openfisca_france import FranceTaxBenefitSystem
from openfisca_core.simulation_builder import SimulationBuilder

ICI = Path(__file__).resolve().parent
TBS = FranceTaxBenefitSystem()


def lire(nom):
    with open(ICI / "donnees" / f"{nom}.csv", encoding="utf-8") as f:
        r = list(csv.reader(f, delimiter=";"))
    return {int(x[0][:4]): {h: (0.0 if v in ("so", "") else float(v.replace(",", "."))) for h, v in zip(r[0][1:], x[1:])}
            for x in r[1:] if x and x[0][:4].isdigit()}


S35, CS2, INF = lire("SMIC35"), lire("CS2"), lire("INFLATION")
MOY = {int(r["annee"]): float(r["brut"]) for r in csv.DictReader(open(ICI / "sorties/reconstitution.csv", encoding="utf-8"))}
I26 = INF[2023]["INFLATION"] * 1.020 * 1.009 * 1.010


def ir(annee, sal_imp):
    case = {"individus": {"a": {"salaire_imposable": {str(annee): sal_imp}, "date_naissance": {"ETERNITY": "1980-01-01"}}},
            "foyers_fiscaux": {"f": {"declarants": ["a"]}}, "menages": {"m": {"personne_de_reference": ["a"]}},
            "familles": {"fa": {"parents": ["a"]}}}
    sim = SimulationBuilder().build_from_entities(TBS, case)
    return float(sim.calculate("ip_net", str(annee))[0])


rows = []
for a in range(2002, 2021):
    ded = 0.051 if a < 2018 else 0.068
    ab = 0.97 if a < 2012 else 0.9825
    t = CS2[a]["INF1NC"] / 100 + ded * ab
    smic = 12 * S35[a]["SMICBM"]
    moy = 12 * MOY[a] * INF[a]["INFLATION"] / I26          # brut annuel courant
    r = dict(annee=a, smic_brut=smic, ir_smic=ir(a, smic * (1 - t)), moy_brut=moy, ir_moy=ir(a, moy * (1 - t)))
    rows.append(r)
    print(a, {k: round(v) for k, v in r.items()})
with open(ICI / "sorties/ir_openfisca.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
