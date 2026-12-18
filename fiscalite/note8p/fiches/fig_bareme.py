"""Figure de la fiche « impôt sur le revenu » : taux prélevé sur un euro de plus, aujourd'hui et après la réforme.
Aujourd'hui : salarié seul, taux réel (impôt sur le revenu, CSG, CRDS, contribution sur les hauts revenus).
Lancer depuis `fiscalite/` : python3 note8p/fiches/fig_bareme.py
"""
import json
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent
sys.path[:0] = [str(ICI.parent / "ir_simple"), str(ICI.parent)]
import ir_simple as m                                         # noqa: E402
from charte import AUJ, PROP, HAUSSE, ENCRE2, plt, axes, _fr  # noqa: E402
from matplotlib.ticker import FuncFormatter                   # noqa: E402

J = json.loads((ICI.parent / "ir_simple/sorties/ir_lisse_final.json").read_text())
YD, M0, M = J["y_demi"], J["m0"], J["haut"]
y = np.linspace(200, 400000, 4000)                            # revenu après cotisations et forfait de 500 €
z = y + m.FORFAIT
auj = np.array([(m.cas_old((v + 50) / m.Z_W)[0] - m.cas_old((v - 50) / m.Z_W)[0]) / 100 for v in z])
new = M0 + (M - M0) / (1 + (YD / y) ** 2)

fig, ax = plt.subplots(figsize=(6.3, 2.3))
ax.fill_between(y, 100 * auj, 100 * new, where=new > auj, color=HAUSSE, alpha=0.25, lw=0)
ax.plot(y, 100 * auj, color=AUJ, lw=1.4)
ax.plot(y, 100 * new, color=PROP, lw=2.0)
ax.text(5000, 60, "Aujourd'hui (taux réel d'un salarié seul, en gris)", color=ENCRE2, fontsize=7.5, va="bottom")
ax.text(160000, 49.8, "tranche à 41 %,\ndéduction de 10 % plafonnée", color=ENCRE2, fontsize=6.5, va="bottom", ha="center")
ax.text(250000, 53.5, "45 %", color=ENCRE2, fontsize=6.5, va="bottom", ha="center")
ax.text(345000, 56.3, "45 % + contribution\nsur les hauts revenus", color=ENCRE2, fontsize=6.5, va="bottom", ha="center")
ax.text(300000, 43.2, "Réforme", color=PROP, fontsize=7.5, va="bottom", fontweight="bold")
ax.annotate("au-dessus d'aujourd'hui,\nde 4 points au plus", xy=(90000, 37.3), xytext=(55000, 47), color=HAUSSE,
            fontsize=7, ha="center", arrowprops=dict(arrowstyle="-", color=HAUSSE, lw=0.6))
for k in (1, 3, 5):
    x = k * m.SMIC_Z - m.FORFAIT
    v = 100 * (M0 + (M - M0) / (1 + (YD / x) ** 2))
    ax.plot([x], [v], "o", color=PROP, ms=3.5, mec="white", mew=0.6, zorder=5)
    dx, dy = (6000, -4.5) if k == 5 else (2500, -1.6)
    ax.text(x + dx, v + dy, f"{k} Smic : {_fr(v, 0)} %", color=PROP, fontsize=7, va="top")
ax.set_xlim(0, 400000)
ax.set_ylim(0, 64)
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: _fr(v / 1000) + " k€"))
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: _fr(v) + " %"))
ax.set_xlabel("Revenu annuel de la personne, après cotisations sociales")
axes(ax)
fig.savefig(ICI / "fig_bareme.pdf")
fig.savefig(ICI / "fig_bareme.png", dpi=110)
print("écrit", ICI / "fig_bareme.pdf")
