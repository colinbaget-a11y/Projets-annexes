"""Schéma : taux marginaux d'aujourd'hui, coude et seuil, forme recommandée par la théorie de l'impôt optimal.

Lancer depuis `fiscalite/` : python3 note8p/ir_simple/ir_simple_schema.py -> fiche/fig_schema.pdf et .png
Panneau a : calcul exact (droit 2025, salarié seul). Panneaux b et c : schémas qualitatifs, sans échelle chiffrée.
"""
import json
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).parent))
import ir_simple as m                                         # noqa: E402

F = Path(__file__).parent / "fiche"
BLEU, VERT, GRIS, ORANGE, ENCRE = "#2a64ad", "#1f7a46", "#8a8a8a", "#c0642b", "#222222"
plt.rcParams.update({"font.family": "Liberation Serif", "font.size": 8, "axes.spines.top": False,
                     "axes.spines.right": False, "legend.frameon": False, "legend.fontsize": 7})

c = json.loads((Path(__file__).parent / "sorties" / "ir_simple.json").read_text())["resultats"]["central"]
r = np.array(c["taux"])

fig, ax = plt.subplots(1, 3, figsize=(7.1, 2.6))
fig.subplots_adjust(wspace=0.32, left=0.06, right=0.99, top=0.86, bottom=0.17)

# (a) aujourd'hui et barème proposé : taux marginal sur z (revenu après cotisations), salarié seul
a = ax[0]
z = np.linspace(500, 200000, 1600)
e = 50.0
old = np.array([(m.cas_old((zz + e) / m.Z_W)[0] - m.cas_old(zz / m.Z_W)[0]) / e for zz in z])
new = m.tm_new(z - m.FORFAIT, r)
a.plot(z / 1000, 100 * old, color=GRIS, lw=1.3, label="aujourd'hui (IR + CSG + CRDS)")
a.plot(z / 1000, 100 * new, color=VERT, lw=1.6, label="barème proposé")
a.set_ylim(0, 62)
a.set_xlim(0, 200)
a.set_xlabel("revenu après cotisations (k€)", fontsize=7)
a.set_title("a. Taux marginal, salarié seul (%)", fontsize=8, loc="left")
a.legend(loc="upper left")

# (b) coude et seuil : impôt dû en fonction du revenu
a = ax[1]
y = np.linspace(0, 8, 400)
coude = np.where(y < 5, 0.2 * y, 1.0 + 0.4 * (y - 5))
seuil = 0.2 * y + np.where(y >= 5, 0.8, 0.0)
a.plot(y, coude, color=VERT, lw=1.6, label="coude : le taux change, l'impôt reste continu")
a.plot(y[y < 5], seuil[y < 5], color=ORANGE, lw=1.6, label="seuil : l'impôt saute d'un coup")
a.plot(y[y >= 5], seuil[y >= 5], color=ORANGE, lw=1.6)
a.plot([5, 5], [1.0, 1.8], color=ORANGE, lw=0.8, ls=":")
a.annotate("gagner 1 € de plus\ncoûte des centaines d'€", xy=(5.05, 1.6), xytext=(4.6, 0.2), fontsize=6.5,
           color=ORANGE, arrowprops=dict(arrowstyle="->", color=ORANGE, lw=0.6))
a.set_xticks([])
a.set_yticks([])
a.set_xlabel("revenu", fontsize=7)
a.set_ylabel("impôt dû", fontsize=7)
a.set_title("b. Coude ou seuil (schéma)", fontsize=8, loc="left")
a.legend(loc="upper left", fontsize=6.3)

# (c) forme recommandée par la théorie (schéma)
a = ax[2]
x = np.linspace(0, 10, 500)
impot = 0.62 - 0.52 * np.exp(-((np.maximum(x - 1.2, 0)) / 2.6) ** 1.6)     # bas en bas, monte au-dessus de la masse
aides = 0.45 * np.exp(-(x / 1.3) ** 2.5)                                    # retrait des aides sous condition
dens = np.exp(-((np.log(x + 0.3) - np.log(2.0)) ** 2) / 0.5)
a.fill_between(x, 0, 0.18 * dens / dens.max(), color="#e3e3e3", lw=0)
a.text(1.35, 0.025, "où sont\nles gens", fontsize=6.3, color=GRIS)
a.plot(x, impot + aides, color=ENCRE, lw=1.0, ls="--", label="total, avec le retrait des aides")
a.plot(x, impot, color=VERT, lw=1.8, label="impôt sur le revenu")
a.axhline(0.62, color=GRIS, lw=0.6, ls=":")
a.text(10, 0.585, "taux du haut constant", fontsize=6.5, color=GRIS, ha="right", va="top")
a.set_ylim(0, 0.8)
a.set_xticks([])
a.set_yticks([])
a.set_xlabel("revenu", fontsize=7)
a.set_ylabel("taux marginal", fontsize=7)
a.set_title("c. Forme visée par la théorie (schéma)", fontsize=8, loc="left")
a.legend(loc="upper left", fontsize=6.3, bbox_to_anchor=(0.0, 1.04))

for ext in ("pdf", "png"):
    fig.savefig(F / f"fig_schema.{ext}", dpi=220)
# sauts du taux marginal d'aujourd'hui (pour le texte)
d = np.diff(old)
for i in np.where(np.abs(d) > 0.02)[0]:
    print(f"saut à z = {z[i + 1]:8.0f} € : {100 * old[i]:5.1f} -> {100 * old[i + 1]:5.1f} %")
