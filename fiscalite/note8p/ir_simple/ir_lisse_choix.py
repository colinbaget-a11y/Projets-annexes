"""Deux barèmes candidats, même recette : A, jamais au-dessus du taux marginal d'aujourd'hui ; B, lissé depuis 0.

Lancer depuis `fiscalite/` : python3 note8p/ir_simple/ir_lisse_choix.py -> fiche/fig_choix.png
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).parent))
import ir_simple as m                                         # noqa: E402
import ir_lisse as L                                          # noqa: E402

G = L.GRILLE
pop = L.population()
besoin = pop["cible"] + L.ENV_ENFANTS


def impot_de(mg):
    cum = np.r_[0, np.cumsum((mg[1:] + mg[:-1]) / 2 * np.diff(G))]
    return lambda y: np.interp(np.maximum(y, 0), G, cum) + mg[-1] * np.maximum(y - G[-1], 0)


# A : droite entre les points où le taux d'aujourd'hui est le plus bas avant chaque marche (salarié seul),
# puis tout est multiplié par un même facteur pour tomber sur la recette. y = z - 500.
KN = np.array([0, 20700, 35600, 102000, 157000, 213000]) - 500.0
KN[0] = 0
TX = np.array([0.107, 0.107, 0.24, 0.357, 0.449, 0.486])
brut = np.interp(G, KN, TX)
fA = besoin / L.recette(pop, impot_de(brut))
mgA = fA * brut
resB = L.resout(pop)
mgB = L.bareme(resB["y_demi"])[0](G)
print("A : facteur", round(fA, 4), "taux aux noeuds", np.round(100 * fA * TX, 1), "noeuds", KN)
print("recettes", L.recette(pop, impot_de(mgA)), L.recette(pop, impot_de(mgB)), "besoin", besoin)

z = np.linspace(500, 250000, 2000)
e = 50.0
old = np.array([m.cas_old(zz / m.Z_W)[0] for zz in z])
old_m = np.array([(m.cas_old((zz + e) / m.Z_W)[0] - m.cas_old(zz / m.Z_W)[0]) / e for zz in z])
y = z - m.FORFAIT
VERT, ORANGE, GRIS = "#1f7a46", "#c0642b", "#8a8a8a"
plt.rcParams.update({"font.family": "Liberation Serif", "font.size": 8, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.grid": True, "axes.grid.axis": "y", "grid.color": "#e6e6e6",
                     "grid.linewidth": 0.5, "legend.frameon": False, "legend.fontsize": 7})
fig, ax = plt.subplots(1, 2, figsize=(7.1, 2.6))
fig.subplots_adjust(wspace=0.22, left=0.06, right=0.99, top=0.88, bottom=0.17)
for a, (o, fa, fb, t) in zip(ax, ((old_m, np.interp(y, G, mgA), np.interp(y, G, mgB), "Taux marginal (%)"),
                                  (old / z, impot_de(mgA)(y) / z, impot_de(mgB)(y) / z, "Taux moyen (%)"))):
    a.plot(z / 1000, 100 * o, color=GRIS, lw=1.3, label="aujourd'hui (IR + CSG + CRDS)")
    a.plot(z / 1000, 100 * fa, color=VERT, lw=1.7, label="A : jamais au-dessus d'aujourd'hui")
    a.plot(z / 1000, 100 * fb, color=ORANGE, lw=1.7, label="B : lissé depuis 0, 50 % en haut")
    a.set_title(t, fontsize=8, loc="left")
    a.set_xlim(0, 250)
    a.set_ylim(0, 60)
    a.set_xlabel("revenu après cotisations, salarié seul sans enfant (k€)", fontsize=7)
    for s in (1, 2, 3):
        a.axvline(s * m.SMIC_Z / 1000, color=GRIS, lw=0.5, ls=":")
ax[0].legend(loc="lower right")
fig.savefig(Path(__file__).parent / "fiche" / "fig_choix.png", dpi=220)
for s in (1, 2, 3, 5, 8):
    zz = s * m.SMIC_Z
    o = m.cas_old(zz / m.Z_W)[0]
    print(f"{s} Smic : aujourd'hui {100 * o / zz:.1f} %  A {100 * impot_de(mgA)(zz - 500) / zz:.1f} % "
          f"({o - impot_de(mgA)(zz - 500):+.0f} €)  B {100 * impot_de(mgB)(zz - 500) / zz:.1f} % "
          f"({o - impot_de(mgB)(zz - 500):+.0f} €)")
