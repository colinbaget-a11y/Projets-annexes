"""Déduction immédiate : taux effectifs selon le financement, et ordre de grandeur d'une version « cohérente ».

Lancer depuis fiscalite/ après is3_reforme.py et is5_variantes.py -> note8p/sorties/is6.json et is6.md

Problème. Avec la déduction immédiate, la machine est déjà déduite l'année de l'achat ; si les intérêts de l'emprunt qui
la finance restent déductibles, l'État paie deux fois le coût du capital : l'investissement financé par dette devient
subventionné (taux effectif négatif). Les taux effectifs viennent de is3.json (convention Devereux et Griffith : rendement
réel exigé 5 %, inflation 2 %, dépréciation 14 % pour les équipements, intérêt nominal 7,1 %, un tiers d'emprunt pour le
cas « mixte »).

Version cohérente (logique de l'impôt sur les flux de trésorerie, Meade 1978) : la part de l'investissement déduite tout
de suite ne donne plus droit à la déduction des intérêts de la dette qui la finance. Le taux effectif est alors nul quel
que soit le financement. Ce programme en donne seulement l'ordre de grandeur budgétaire : recette = 25 % × 75 % (part
des entreprises imposables, comme pour la déduction) × intérêt × dette qui finance la part déduite des achats faits depuis
la réforme. Hypothèses [H] : un tiers des achats financé par emprunt, dette remboursée au rythme de la dépréciation
économique (et réduite de 3 % par an en euros de 2025) (14 % équipements, 33 % logiciels), intérêt moyen 4 % (3 à 5 %), exercice N encaissé en N+1, Md€ de 2025
(achats constants : 84 Md€ d'équipements, 31 Md€ de logiciels acquis). Ce n'est pas un chiffrage de proposition.
"""
import json
from pathlib import Path

N8 = Path(__file__).resolve().parent.parent
S = N8 / "sorties"
T = json.loads((S / "is3.json").read_text(encoding="utf-8"))["taux_effectifs"]
IS5 = json.loads((S / "is5.json").read_text(encoding="utf-8"))
TAU, PART, DETTE = 0.25, 0.75, 1 / 3
I_EQ, I_LOG = 75.5 + 8.5, 0.40 * 77.5          # Md€ de 2025 (is/simulation_is.py ; is4_reforme.py)
D_EQ, D_LOG = 0.14, 0.33
G = 0.03                                         # croissance nominale : en euros de 2025, une dette nominale ancienne se réduit aussi de 3 % par an
ANS = list(range(2027, 2041))
SCHED = {  # part déduite tout de suite, par exercice (calendrier 2028 de is5)
    "50": {"eq": {2028: 0.25, **{e: 0.5 for e in range(2029, 2041)}}, "log": {e: 0.5 for e in range(2030, 2041)}},
    "100": {"eq": {2028: 0.25, 2029: 0.5, 2030: 0.5, **{e: 1.0 for e in range(2031, 2041)}},
            "log": {2030: 0.5, **{e: 1.0 for e in range(2031, 2041)}}},
}


def dette(ex, sched):
    """Dette (Md€ de 2025) qui finance la part déduite des achats des exercices <= ex, à la fin de l'exercice ex."""
    return sum(DETTE * b * I_EQ * ((1 - D_EQ) / (1 + G)) ** (ex - e) for e, b in sched["eq"].items() if e <= ex) + \
        sum(DETTE * b * I_LOG * ((1 - D_LOG) / (1 + G)) ** (ex - e) for e, b in sched["log"].items() if e <= ex)


def perm(b, i):
    """Régime établi : dette = un tiers × b × achats × (1 + g) / (g + dépréciation), en euros de 2025."""
    return TAU * PART * i * DETTE * b * (1 + G) * (I_EQ / (G + D_EQ) + I_LOG / (G + D_LOG))


res = {"taux_effectifs_pct": {k: {f: round(100 * T[k][f], 1) for f in ("fp", "mixte", "dette")}
                              for k in ("actuel", "ded50", "ded100")},
       "hypotheses": dict(part_dette=DETTE, interet=[0.03, 0.04, 0.05], depreciation=[D_EQ, D_LOG], part_imposable=PART)}
md = ["# Déduction immédiate : taux effectifs selon le financement et version cohérente (ordre de grandeur)", "",
      "| Configuration | Fonds propres | Un tiers d'emprunt | Tout emprunt |", "|---|---|---|---|"]
for k, lib in (("actuel", "Aujourd'hui"), ("ded50", "Déduction de 50 %"), ("ded100", "Déduction de 100 %")):
    t = res["taux_effectifs_pct"][k]
    md.append(f"| {lib} | {t['fp']:.1f} % | {t['mixte']:.1f} % | {t['dette']:.1f} % |")
md += ["| Version cohérente (intérêts de la part déduite non déductibles) | 0 % | 0 % | 0 % |", ""]
for nom in ("50", "100"):
    ded = IS5[nom]["composantes"]["deduction"]
    rec = {a: TAU * PART * 0.04 * dette(a - 1, SCHED[nom]) for a in ANS}
    res[nom] = dict(deduction={a: ded[str(a)] for a in ANS}, recette_interets_4pct={a: round(rec[a], 3) for a in ANS},
                    net={a: round(ded[str(a)] + rec[a], 3) for a in ANS},
                    regime_etabli={f"{int(100*i)}pct": round(perm(int(nom) / 100, i), 2) for i in (0.03, 0.04, 0.05)},
                    cout_deduction_etabli=ded["2040"])
    md += [f"## Déduction de {nom} % : coût de la déduction et recette des intérêts non déduits (Md€ de 2025, 4 %)", "",
           "| | " + " | ".join(str(a) for a in (2029, 2030, 2031, 2032, 2033, 2035, 2040)) + " |", "|---" * 8 + "|",
           "| Déduction | " + " | ".join(f"{ded[str(a)]:+.2f}" for a in (2029, 2030, 2031, 2032, 2033, 2035, 2040)) + " |",
           "| Intérêts non déduits | " + " | ".join(f"{rec[a]:+.2f}" for a in (2029, 2030, 2031, 2032, 2033, 2035, 2040)) + " |",
           "| Net | " + " | ".join(f"{ded[str(a)] + rec[a]:+.2f}" for a in (2029, 2030, 2031, 2032, 2033, 2035, 2040)) + " |", "",
           f"Régime établi (achats constants en euros de 2025) : intérêts non déduits "
           + ", ".join(f"{v:.2f} à {k[:-3]} %" for k, v in res[nom]["regime_etabli"].items())
           + f" ; coût durable de la déduction {ded['2040']:+.2f}.", ""]
(S / "is6.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
(S / "is6.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print("\n".join(md))
