"""Graphiques de la partie III (texte de Colin du 19/12/2026), un fichier PNG par graphique dans partie3/fig/.

Cinq graphiques seulement, chacun apportant ce que le texte ne dit pas : les deux courbes de taux de l'impôt sur le
revenu, la valeur des terrains depuis 1978, la régularité comparée des droits de mutation et de la valeur du sol
(Insee, séries de fiscalite/lvt/donnees et note8p/calculs), et le logement de 300 000 € du texte suivi dans le temps.
Les deux graphiques de l'impôt sur le revenu (taux marginal, taux moyen) viennent de vdef/note/fig_note_taux.py.

Lancer depuis n'importe où : python3 note8p/partie3/figures_partie3.py
"""
import json
import shutil
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent
N8 = ICI.parent
sys.path.insert(0, str(N8))
from charte import AUJ, NAIF, PROP, HAUSSE, ENCRE, ENCRE2, plt, axes, _fr   # noqa: E402
from matplotlib.ticker import FuncFormatter                                 # noqa: E402

FIG = ICI / "fig"
plt.rcParams["savefig.bbox"] = "standard"     # toutes les images d'une paire ont la même taille
FIG.mkdir(exist_ok=True)
J = lambda n: json.loads((N8 / "sorties" / n).read_text(encoding="utf-8"))   # noqa: E731
DEMI, H = (3.05, 2.3), 2.3
CHIFFRES = {}


def titre(ax, t):
    ax.set_title(t, loc="left", fontsize=8, fontweight="bold")


def ecrit(fig, nom):
    fig.savefig(FIG / f"{nom}.png", dpi=220)
    plt.close(fig)


# ---------------------------------------------------------------- impôt sur le revenu : figures existantes
for n in ("fig_taux_marginal", "fig_taux_moyen"):
    shutil.copy(N8 / "vdef/note" / f"{n}.png", FIG / f"{n}.png")

# ---------------------------------------------------------------- sol 1 : valeur des terrains bâtis depuis 1978
import pandas as pd                                                          # noqa: E402

PAT = pd.read_csv(N8.parent / "lvt/donnees/patrimoine.csv", index_col=0)     # Insee, comptes de patrimoine ; Md€ et M€ (PIB)
sol = 100 * PAT["terrains_batis"] * 1000 / PAT["pib"]
bat = 100 * PAT["logements"] * 1000 / PAT["pib"]
CHIFFRES["sol_pct_pib"] = {str(a): round(float(sol[a]), 1) for a in (1978, 1998, 2007, 2022, 2024)}
CHIFFRES["logements_pct_pib"] = {str(a): round(float(bat[a]), 1) for a in (1978, 1998, 2024)}
fig, ax = plt.subplots(figsize=DEMI, layout="constrained")
ax.plot(bat.index, bat.values, color=AUJ, lw=1.5)
ax.plot(sol.index, sol.values, color=PROP, lw=1.9)
ax.text(2002.5, 250, "Terrains bâtis", fontsize=7, color=PROP, ha="right", va="center")
ax.text(2009.5, 152, "Constructions\n(logements)", fontsize=7, color=ENCRE2, ha="center", va="top")
for a_ in (1998, 2024):
    ax.plot([a_], [sol[a_]], "o", ms=3.2, color=PROP, zorder=5)
ax.text(1998, sol[1998] - 16, _fr(sol[1998], 0) + " %", fontsize=7, color=ENCRE, ha="center", va="center")
ax.text(2025, sol[2024], _fr(sol[2024], 0) + " %", fontsize=7, color=ENCRE, ha="left", va="center")
ax.set_xlim(1978, 2032)
ax.set_ylim(0, 310)
ax.set_xticks([1980, 1990, 2000, 2010, 2020])
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: _fr(v) + " %"))
titre(ax, "Valeur en % du PIB")
axes(ax)
ecrit(fig, "fig_sol_pib")

# ---------------------------------------------------------------- sol 2 : droits de mutation et valeur du sol, variations annuelles
DM = pd.read_csv(N8 / "calculs/donnees_dmto_pib.csv", comment="#", index_col=0)["dmto_collectivites"]
var = 100 * pd.DataFrame({"dmto": DM, "sol": PAT["terrains_batis"]}).dropna().pct_change().dropna()
v08 = var.loc[2008:]
CHIFFRES["variations_annuelles_2008_2024"] = {
    "ecart_type": {k: round(float(v08[k].std()), 1) for k in v08}, "pire_annee": {k: round(float(v08[k].min()), 1) for k in v08},
    "ecart_type_1996_2024": {k: round(float(var[k].std()), 1) for k in var},
    "sol_1998_2006": [round(float(x), 0) for x in var.loc[1998:2006, "sol"]],
    "dmto_2022_2024_pct": round(100 * (float(DM[2024]) / float(DM[2022]) - 1), 1),
    "sol_2022_2024_pct": round(100 * (float(PAT.loc[2024, "terrains_batis"]) / float(PAT.loc[2022, "terrains_batis"]) - 1), 1)}
fig, ax = plt.subplots(figsize=DEMI, layout="constrained")
ax.axhline(0, color="#8a8984", lw=0.6, zorder=2)
ax.plot(v08.index, v08["dmto"], color=AUJ, lw=1.5, marker="o", ms=2.4)
ax.plot(v08.index, v08["sol"], color=PROP, lw=1.9, marker="o", ms=2.4)
ax.text(2010.6, 33, "Droits de mutation", fontsize=7, color=ENCRE2, ha="left", va="center")
ax.text(2017.5, -9, "Valeur des\nterrains bâtis", fontsize=7, color=PROP, ha="center", va="top")
ax.set_xlim(2007.5, 2024.5)
ax.set_ylim(-32, 40)
ax.set_xticks([2008, 2012, 2016, 2020, 2024])
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: ("+" if v > 0 else "") + _fr(v) + " %"))
titre(ax, "Variation d'une année sur l'autre")
axes(ax)
ecrit(fig, "fig_sol_variations")

# ---------------------------------------------------------------- foncier 1 : le logement de 300 000 € du texte
n = np.arange(0, 41)
droits, demi = 18.0, 9.0                     # texte : de l'ordre de 18 000 € de droits ; divisés par deux
fig, ax = plt.subplots(figsize=DEMI, layout="constrained")
ax.plot(n, np.full(n.shape, droits), color=AUJ, lw=1.4)
ax.plot(n, demi + 0.5 * n, color=NAIF, lw=1.6)
ax.plot(n, demi + 0.25 * n, color=PROP, lw=1.8)
ax.text(0.8, droits + 0.9, "Aujourd'hui", fontsize=7, color=ENCRE2)
ax.text(40, demi + 0.5 * 40 + 1.0, "Réforme, terrain\n= 2/3 du prix", fontsize=7, color=ENCRE, ha="right", va="bottom")
ax.text(40, 12.2, "Réforme, terrain = 1/3 du prix", fontsize=7, color=PROP, ha="right", va="top")
ax.set_xlim(0, 40)
ax.set_ylim(0, 36)
ax.set_xticks([0, 10, 20, 30, 40])
ax.set_xlabel("Années passées dans le logement", fontsize=7)
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: _fr(v) + " k€"))
titre(ax, "Droits et taxe payés, logement de 300 000 €")
axes(ax)
ecrit(fig, "fig_foncier_menage")
CHIFFRES["foncier_point_mort_ans"] = {"terrain_un_tiers": (droits - demi) / 0.25, "terrain_deux_tiers": (droits - demi) / 0.5}

(ICI / "figures_partie3.json").write_text(json.dumps(CHIFFRES, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(CHIFFRES, ensure_ascii=False)[:1800])
