"""Figure : le graphique 1 de S. Catherine refait sur données Insee, avec la CSG et la CRDS en bande séparée.
Lancer depuis fiscalite/ après reconstitution.py :  python3 catherine/figure.py
Sortie : catherine/sorties/cout_employeur_csg.png et .pdf.
L'impôt sur le revenu n'est pas recalculé : sa part dans le salaire net est reprise du graphique de S. Catherine
(écart entre ses courbes « salaire net » et « salaire net après impôt »)."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import sys  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ir_serie import serie_ir  # noqa: E402

D = Path(__file__).resolve().parent / "sorties"
R = list(csv.DictReader(open(D / "reconstitution.csv", encoding="utf-8")))
a = [int(r["annee"]) for r in R]
f = lambda k: [float(r[k]) for r in R]  # noqa: E731
net, csg, ret, cout = f("net"), f("csg"), f("ret"), f("cout")
net_ir = [n - i for n, i in zip(net, serie_ir(R, "moy"))]
l_ret = [n + r_ for n, r_ in zip(net, ret)]
l_csg = [x + c for x, c in zip(l_ret, csg)]

INK, GRIS, ROUGE, VIOLET, BLEU = "#181a1d", "#e9e5db", "#cc3625", "#7a4fa0", "#1f3a5f"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5, "axes.spines.top": False,
                     "axes.spines.right": False})
fig, ax = plt.subplots(figsize=(8.2, 4.6))
ax.fill_between(a, l_csg, cout, color=GRIS, lw=0)
ax.fill_between(a, l_ret, l_csg, color=VIOLET, alpha=0.35, lw=0)
ax.fill_between(a, net, l_ret, color=ROUGE, alpha=0.2, lw=0)
ax.fill_between(a, net_ir, net, color=BLEU, alpha=0.15, lw=0)
ax.plot(a, cout, color=INK, lw=2.4)
ax.plot(a, l_csg, color=VIOLET, lw=1.6)
ax.plot(a, l_ret, color=ROUGE, lw=1.8)
ax.plot(a, net, color=BLEU, lw=1.8)
ax.plot(a, net_ir, color=BLEU, lw=1.2, ls="--")
x = a[-1] + 1
lab = [(cout[-1], "Coût employeur", INK, "bold"), (l_csg[-1] + 60, "Salaire net + retraite\n+ CSG-CRDS", VIOLET, "normal"),
       (l_ret[-1] - 120, "Salaire net +\ncotisations retraite", ROUGE, "normal"), (net[-1] - 10, "Salaire net", BLEU, "normal"),
       (net_ir[-1] - 200, "Salaire net après\nimpôt sur le revenu", BLEU, "normal")]
for y, t, c, w in lab:
    ax.text(x, y, t, color=c, fontsize=8, va="center", fontweight=w)
i = {y: a.index(y) for y in (1990, 2003, 2010)}
ax.text(1990, (l_csg[i[1990]] + cout[i[1990]]) / 2, "Autres cotisations", color="#6b6b6b", fontsize=8.5, style="italic",
        ha="center", va="center")
ax.annotate("CSG-CRDS", xy=(2010, (l_ret[i[2010]] + l_csg[i[2010]]) / 2), xytext=(2004, 4150), fontsize=8.5,
            color=VIOLET, fontweight="bold", ha="center", arrowprops=dict(arrowstyle="-", color=VIOLET, lw=0.8))
ax.text(2003, (net[i[2003]] + l_ret[i[2003]]) / 2, "Cotisations\nretraite", color=ROUGE, fontsize=8.5, fontweight="bold",
        ha="center", va="center")
ax.annotate("Impôt sur le revenu", xy=(1995, (net[a.index(1995)] + net_ir[a.index(1995)]) / 2), xytext=(1999, 1250),
            fontsize=8, color=BLEU, style="italic", arrowprops=dict(arrowstyle="-", color=BLEU, lw=0.7))
ax.set_xlim(1951, 2020)
ax.set_ylim(0, 5300)
ax.set_yticks(range(0, 5001, 1000))
ax.set_yticklabels([f"{v:,} €".replace(",", " ") for v in range(0, 5001, 1000)])
ax.set_ylabel("Euros de 2026 par mois")
ax.grid(axis="y", color="#e2ded4", lw=0.8)
ax.set_axisbelow(True)
fig.subplots_adjust(right=0.78)
fig.text(0.01, 0.005, "Salarié non cadre à temps plein au salaire net moyen (Insee). Taux légaux de cotisations (Insee, séries longues), "
         "hors accidents du travail et allègements généraux ; CICE déduit en 2013-2018.\nImpôt sur le revenu : OpenFisca-France de 2002 à 2020 ; avant, part lue sur le graphique de S. Catherine, recalée sur OpenFisca 2002-2006. "
         "Avant 1968, assurance sociale partagée entre maladie et vieillesse selon le barème de 1968.", fontsize=6.3, color="#555555")
for ext in ("png", "pdf"):
    fig.savefig(D / f"cout_employeur_csg.{ext}", dpi=200, bbox_inches="tight")
print("figure écrite")
