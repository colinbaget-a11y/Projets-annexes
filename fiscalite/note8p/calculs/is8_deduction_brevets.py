"""Boîte à brevets supprimée et déduction immédiate renforcée dès la première année (décision du 18/12/2026, soir).

1. Boîte à brevets (CGI art. 238, revenus nets de brevets taxés à 10 % au lieu de 25 %) : coût 1,554 Md€ prévu pour
   2026 (Voies et moyens, PLF 2027, code 210326 ; réalisé 2025 : 1,232). Ces revenus sont mobiles : on ne compte que la
   moitié [H, décote de 50 %], soit 0,78 Md€, encaissée à partir de 2029 (exercice 2028 payé en 2029).
2. Déduction immédiate : le calendrier retenu jusqu'ici démarrait à 25 % des équipements pour l'exercice 2028, et les
   logiciels acquis à partir de 2030. Variante financée : 50 % des équipements ET des logiciels dès l'exercice 2028.
   Même modèle que is4_reforme.py (chemin_gen : part imposable 75 %, plan actuel moitié linéaire, moitié dégressif sur
   sept ans, logiciels sur trois ans), même passage en caisse et en euros de 2025 que is5_variantes.py.
   Contrôle : le calendrier retenu reproduit la ligne « déduction » de is5.json.
3. Variante plus forte (repère) : 60 % dès 2028, et ce que le produit des brevets permettrait de payer à terme.
Sorties : sorties/is8.json, sorties/is8.md.
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

N8 = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(N8.parent / "is"))
import simulation_is as sim  # noqa: E402

G, TAU, PART_IMP, H = 0.03, 0.25, 0.75, 60
LIN, DEG = list(sim.plan("lineaire")), list(sim.plan("degressif"))
EQ = [LIN, DEG]
I_EQ27 = sim.I1
I_LOG27 = 0.40 * 77.5 * (1 + G) ** 2
PLAN_LOG = [0.5 / 3, 1 / 3, 1 / 3, 0.5 / 3]
ANS = list(range(2027, 2041))
D = lambda a: (1 + G) ** (a - 2025)


def chemin(I0, plans, bonus):
    out = np.zeros(H + 12)
    for pl in plans:
        pl = np.array(pl)
        e0 = np.zeros(len(pl)); e0[0] = 1.0
        for t in range(H):
            b = bonus(2027 + t)
            out[t:t + len(pl)] += TAU * PART_IMP * I0 * (1 + G) ** t * (b * e0 + (1 - b) * pl - pl) / len(plans)
    return out[:H]


def sched(*paliers):
    def f(a):
        b = 0.0
        for an, x in paliers:
            if a >= an:
                b = x
        return b
    return f


def caisse(eq_sched, log_sched):
    """Coût (signe −) par année d'encaissement, Md€ de 2025 : exercice a−1 payé en a."""
    s = chemin(I_EQ27, EQ, eq_sched) + chemin(I_LOG27, [PLAN_LOG], log_sched)
    return {a: -float(s[a - 1 - 2027]) / D(a) if a - 1 >= 2027 else 0.0 for a in ANS}


RETENU = caisse(sched((2028, 0.25), (2029, 0.5)), sched((2030, 0.5)))
IS5 = json.loads((N8 / "sorties/is5.json").read_text(encoding="utf-8"))["50"]["composantes"]["deduction"]
ecart = max(abs(RETENU[a] - IS5[str(a)]) for a in ANS)
assert ecart < 0.02, ecart

V50 = caisse(sched((2028, 0.5)), sched((2028, 0.5)))
V60 = caisse(sched((2028, 0.6)), sched((2028, 0.6)))

VM = {r["code"]: r for r in csv.DictReader(open(N8 / "ir_simple/donnees/vm_plf2027_tome2.csv", encoding="utf-8"))}
BREVETS_STAT = float(VM["210326"]["p2026"]) / 1000
DECOTE = 0.5
BREVETS = {a: (BREVETS_STAT * (1 - DECOTE) if a >= 2029 else 0.0) for a in ANS}

surcout50 = {a: V50[a] - RETENU[a] for a in ANS}
surcout60 = {a: V60[a] - RETENU[a] for a in ANS}
net50 = {a: BREVETS[a] + surcout50[a] for a in ANS}
net60 = {a: BREVETS[a] + surcout60[a] for a in ANS}
cum = lambda d: sum(d[a] for a in ANS if a >= 2028)

out = dict(note=__doc__, controle_ecart_is5=round(ecart, 4), brevets_statique=BREVETS_STAT, decote=DECOTE,
           brevets=BREVETS, deduction_retenue=RETENU, deduction_50_des_2028=V50, deduction_60_des_2028=V60,
           surcout_50=surcout50, surcout_60=surcout60, net_50=net50, net_60=net60,
           cumul_2028_2040=dict(brevets=cum(BREVETS), surcout_50=cum(surcout50), surcout_60=cum(surcout60),
                                net_50=cum(net50), net_60=cum(net60)))
(N8 / "sorties/is8.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

f = lambda x: f"{x:+.2f}".replace(".", ",")
A = (2028, 2029, 2030, 2031, 2032, 2033, 2035, 2040)
md = ["# Brevets et déduction renforcée (is8_deduction_brevets.py), Md€ de 2025, années d'encaissement", "",
      f"Contrôle : calendrier retenu = is5.json à {ecart:.3f} près.", "",
      "| | " + " | ".join(map(str, A)) + " | Cumul 2028-2040 |", "|---|" + "---:|" * (len(A) + 1)]
for lib, d in (("Boîte à brevets supprimée (moitié du coût)", BREVETS), ("Déduction retenue (25 % puis 50 %)", RETENU),
               ("Déduction 50 % dès 2028, logiciels compris", V50), ("Surcoût 50 % dès 2028", surcout50),
               ("Net brevets + 50 % dès 2028", net50), ("Déduction 60 % dès 2028", V60), ("Surcoût 60 %", surcout60),
               ("Net brevets + 60 % dès 2028", net60)):
    md.append(f"| {lib} | " + " | ".join(f(d[a]) for a in A) + f" | {f(cum(d))} |")
(N8 / "sorties/is8.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print("\n".join(md))
