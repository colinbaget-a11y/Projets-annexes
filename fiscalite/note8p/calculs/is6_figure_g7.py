"""Figure g7_tmei (version 6, calendrier 2028) : taux marginal effectif d'imposition d'une machine neuve, financée par
fonds propres ou pour un tiers par emprunt, et coût budgétaire (pic de transition et coût durable, Md€ de 2025).
Lancer depuis fiscalite/ après is3_reforme.py, is5_variantes.py et is6_version_coherente.py
-> note8p/figures/g7_tmei.pdf, .png, _source.tex (remplace la version de is4_figure_g7.py, ancien calendrier).
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]           # note8p/
sys.path.insert(0, str(ROOT))
from charte import AUJ, NAIF, PROP, HAUSSE, ENCRE, ENCRE2, PLEINE, plt, axes, sauver, pct, _fr  # noqa: E402

T = json.loads((ROOT / "sorties" / "is3.json").read_text(encoding="utf-8"))["taux_effectifs"]
S5 = json.loads((ROOT / "sorties" / "is5.json").read_text(encoding="utf-8"))
S6 = json.loads((ROOT / "sorties" / "is6.json").read_text(encoding="utf-8"))
d50, d100 = S5["50"]["composantes"]["deduction"], S5["100"]["composantes"]["deduction"]
pic50 = min(d50.values()); an50 = min(d50, key=d50.get)
sup = {a: d50[a] - d100[a] for a in d50}; an_sup = max(sup, key=sup.get)
c225 = 0.025 * 256.8          # 2,5 points sur le bénéfice imposé à 25 % en 2025 (DGFiP n° 51 selon is/simulation_is.py)
coh = S6["100"]["net"]["2040"]

lignes = [  # libellé, fonds propres, un tiers d'emprunt, couleur, texte de coût
    ("Aujourd'hui (taux de 25 %)", T["actuel"]["fp"], T["actuel"]["mixte"], AUJ, "référence"),
    ("Baisse du taux à 22,5 % (comparaison)", T["taux225"]["fp"], T["taux225"]["mixte"], NAIF,
     f"{_fr(c225, 1)} Md€ par an, chaque année"),
    ("Déduction immédiate de 50 % (proposition)", T["ded50"]["fp"], T["ded50"]["mixte"], PROP,
     f"pic {_fr(-pic50, 1)} Md€ en {an50}, puis {_fr(-d50['2040'], 1)} Md€ par an"),
    ("Déduction de 100 % (variante)", T["ded100"]["fp"], T["ded100"]["mixte"], PROP,
     f"{_fr(sup[an_sup], 1)} Md€ de plus en {an_sup}, puis {_fr(-d100['2040'], 1)} Md€ par an"),
    ("100 %, intérêts de la part\ndéduite non déductibles", 0.0, 0.0, PROP,
     f"même transition, puis {_fr(-coh, 1)} Md€ en 2040 (ordre de grandeur)"),
]
fig, ax = plt.subplots(figsize=(PLEINE, 2.6))
n, h = len(lignes), 0.36
from matplotlib.transforms import blended_transform_factory  # noqa: E402
TR = blended_transform_factory(ax.transAxes, ax.transData)
for i, (lab, fp, mx, col, cout) in enumerate(lignes):
    y = n - 1 - i
    for dy, v, c, hat in ((h / 2, fp, col, None), (-h / 2, mx, "white", "////")):
        ax.barh(y + dy, 100 * v if abs(v) > 1e-9 else 0.12, height=h * 0.92, color=c, edgecolor=col, hatch=hat, lw=0.8, zorder=2)
        x = 100 * v
        ax.text(x + (0.4 if x >= 0 else -0.4), y + dy, _fr(x, 0) + " %", va="center", ha="left" if x >= 0 else "right",
                fontsize=6.8, color=ENCRE)
    ax.text(1.04, y, cout, va="center", ha="left", fontsize=6.8, color=ENCRE2, transform=TR)
ax.text(1.04, n - 0.45, "Coût brut pour l'État (Md€ de 2025)", fontsize=6.8, color=ENCRE2, va="bottom", fontstyle="italic", transform=TR)
ax.axvline(0, color=ENCRE, lw=0.6)
ax.set_yticks(range(n))
ax.set_yticklabels([l[0] for l in lignes][::-1], fontsize=6.8)
ax.set_xlim(-21, 22)
ax.set_ylim(-0.6, n - 0.35)
ax.set_xticks([-10, 0, 10, 20])
ax.xaxis.set_major_formatter(pct)
axes(ax, grille="x")
ax.spines["left"].set_visible(False)
ax.tick_params(axis="y", length=0)
from matplotlib.patches import Patch  # noqa: E402
ax.legend(handles=[Patch(color=PROP, label="Fonds propres"), Patch(facecolor="white", edgecolor=PROP, hatch="////",
                                                                          label="Un tiers d'emprunt")],
          loc="lower left", fontsize=6.5, frameon=False, ncol=2, bbox_to_anchor=(0.0, 1.0))
fig.subplots_adjust(right=0.58, left=0.27, top=0.88)
sauver(fig, "g7_tmei",
       "calculs des auteurs, \\texttt{note8p/calculs/is3\\_reforme.py}, \\texttt{is5\\_variantes.py} et"
       " \\texttt{is6\\_version\\_coherente.py} (convention de Devereux et Griffith).",
       "Machine neuve d'une durée d'usage de 7~ans (plan actuel pour moitié linéaire, pour moitié dégressif) ; rendement"
       " réel exigé 5~\\%, inflation 2~\\%, dépréciation 14~\\% par an, intérêt nominal 7,1~\\%, sans impôt personnel."
       " Un taux négatif signifie que l'impôt subventionne l'investissement : la machine est déduite et les intérêts de"
       " l'emprunt aussi. Déduction de 50~\\% : 25~\\% pour l'exercice 2028, 50~\\% ensuite. Dernière ligne : déduction de"
       " 100~\\% sans déduction des intérêts de la dette qui finance la part déduite (logique de l'impôt sur les flux de"
       " trésorerie) ; recette des intérêts estimée avec un tiers d'emprunt et un intérêt de 4~\\%, ordre de grandeur."
       " Coûts bruts, années d'encaissement.")
print("g7_tmei écrite", pic50, an50, sup[an_sup], an_sup, coh)
