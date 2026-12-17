"""Figures de la fiche « Chiffrage simplifié IR-CSG » : distribution IRCOM et taux avant / après.

Lancer depuis fiscalite/ après ir_simple.py :  python3 note8p/ir_simple/ir_simple_figures.py
Couleurs : bleu = donnée externe, vert = notre calcul, gris = droit actuel (calculé sur le même cas type).
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import ir_simple as M  # noqa: E402

BLEU, VERT, GRIS, ENCRE = "#2a64ad", "#1f7a46", "#8a8a8a", "#222222"
plt.rcParams.update({"font.family": "Liberation Serif", "font.size": 8, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": "#555555", "axes.linewidth": 0.6,
                     "xtick.major.width": 0.6, "ytick.major.width": 0.6, "axes.grid": True, "grid.color": "#e6e6e6",
                     "grid.linewidth": 0.5, "legend.frameon": False, "legend.fontsize": 7.5})
FIG = ICI / "fiche"


def court(t):
    a, b = M.bornes(t)
    if np.isinf(b):
        return f">{a / 1e6:g} M" if a >= 1e6 else f">{a / 1e3:g}k"
    if a < 1:
        return f"<{b / 1e3:g}k"
    return f"{a / 1e6:g}-{b / 1e6:g} M" if a >= 1e6 else f"{(a - 1) / 1e3:g}-{b / 1e3:g}k"


def fig_ircom():
    x = M.X0.copy()
    lab = [court(t) for t in x.tranche]
    series = [("Foyers (millions)", x.foyers / 1e6), ("RFR (Md€)", x.rfr_keur / 1e6),
              ("Impôt net (Md€)", x.impot_net_keur / 1e6)]
    fig, ax = plt.subplots(1, 3, figsize=(7.1, 1.95), sharey=True)
    y = np.arange(len(lab))
    for a, (titre, v) in zip(ax, series):
        a.barh(y, v, color=BLEU, height=0.72)
        a.set_title(titre, fontsize=8, loc="left")
        a.grid(axis="y", visible=False)
        a.tick_params(axis="y", length=0, labelsize=5.2)
        a.axvline(0, color="#555555", lw=0.6)
    ax[0].set_yticks(y)
    ax[0].set_yticklabels(lab)
    ax[0].invert_yaxis()
    fig.tight_layout(pad=0.3, w_pad=0.8)
    fig.savefig(FIG / "fig_ircom.pdf")


def fig_taux():
    d = json.loads((ICI / "sorties/ir_simple.json").read_text())
    r = np.array(d["resultats"]["central"]["taux"])
    z = np.linspace(2000, 250000, 1500)
    W = z / M.Z_W
    old = np.array([M.cas_old(w)[0] for w in W])
    old_d = np.array([M.cas_old(w + 1 / M.Z_W)[0] for w in W]) - old
    new = M.impot_new(z - M.FORFAIT, r)
    new_d = M.impot_new(z - M.FORFAIT + 1, r) - new
    fig, ax = plt.subplots(1, 2, figsize=(7.1, 1.8))
    k = z / 1000
    ax[0].plot(k, 100 * old_d, color=GRIS, lw=1.6, label="aujourd'hui (IR + CSG + CRDS)")
    ax[0].plot(k, 100 * new_d, color=VERT, lw=1.6, label="nouvel impôt")
    ax[0].set_title("Taux marginal (%)", fontsize=8, loc="left")
    ax[1].plot(k, 100 * old / z, color=GRIS, lw=1.6, label="aujourd'hui")
    ax[1].plot(k, 100 * new / z, color=VERT, lw=1.6, label="nouvel impôt")
    ax[1].set_title("Taux moyen (%)", fontsize=8, loc="left")
    for a in ax:
        for s in (1, 2, 3):
            a.axvline(s * M.SMIC_Z / 1000, color="#bbbbbb", lw=0.6, ls=":")
            a.text(s * M.SMIC_Z / 1000 + 2, 0.97, f"{s}", transform=a.get_xaxis_transform(), fontsize=6,
                   ha="left", va="top", color="#666666")
        a.set_xlabel("z, revenu après cotisations (k€) ; pointillés : 1, 2, 3 Smic", fontsize=7)
        a.set_xlim(0, 250)
        a.set_ylim(0, 60 if a is ax[0] else 45)
    ax[0].legend(loc="lower right")
    fig.tight_layout(pad=0.3, w_pad=1.2)
    fig.savefig(FIG / "fig_taux.pdf")


if __name__ == "__main__":
    FIG.mkdir(exist_ok=True)
    fig_ircom()
    fig_taux()
    print("figures écrites dans", FIG)
