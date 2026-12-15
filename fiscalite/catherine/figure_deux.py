"""Deux graphiques côte à côte : salaire moyen (non cadre) et SMIC, 1951-2020, euros de 2026, CSG-CRDS séparée.
Lancer depuis fiscalite/ après reconstitution.py, reconstitution_smic.py et ir_openfisca.py :
    python3 catherine/figure_deux.py
Sortie : catherine/sorties/cout_employeur_moyen_smic.png et .pdf.
Impôt sur le revenu (célibataire sans enfant) : OpenFisca-France de 2002 à 2020 ; avant 2002, salaire moyen : part
reprise du graphique de S. Catherine ; SMIC : non reconstitué (OpenFisca ne couvre pas ces années)."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import sys  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ir_serie import serie_ir  # noqa: E402

D = Path(__file__).resolve().parent / "sorties"
INK, GRIS, ROUGE, VIOLET, BLEU = "#181a1d", "#e9e5db", "#cc3625", "#7a4fa0", "#1f3a5f"
IRO = {int(r["annee"]): r for r in csv.DictReader(open(D / "ir_openfisca.csv", encoding="utf-8"))}


def series(fichier, cle_ir):
    R = list(csv.DictReader(open(D / fichier, encoding="utf-8")))
    a = [int(r["annee"]) for r in R]
    g = lambda k: [float(r[k]) for r in R]  # noqa: E731
    net, csg, ret, cout, brut = g("net"), g("csg"), g("ret"), g("cout"), g("brut")
    ir = serie_ir(R, cle_ir.replace("ir_", ""))
    return a, net, csg, ret, cout, ir


def panneau(ax, a, net, csg, ret, cout, ir, titre, ymax, etiquettes):
    l_ret = [n + r for n, r in zip(net, ret)]
    l_csg = [x + c for x, c in zip(l_ret, csg)]
    ax.fill_between(a, l_csg, cout, color=GRIS, lw=0)
    ax.fill_between(a, l_ret, l_csg, color=VIOLET, alpha=0.35, lw=0)
    ax.fill_between(a, net, l_ret, color=ROUGE, alpha=0.2, lw=0)
    ai = [y for y, v in zip(a, ir) if v is not None]
    ni = [n for n, v in zip(net, ir) if v is not None]
    vi = [n - v for n, v in zip(ni, [v for v in ir if v is not None])]
    ax.fill_between(ai, vi, ni, color=BLEU, alpha=0.15, lw=0)
    ax.plot(a, cout, color=INK, lw=2.2)
    ax.plot(a, l_csg, color=VIOLET, lw=1.4)
    ax.plot(a, l_ret, color=ROUGE, lw=1.6)
    ax.plot(a, net, color=BLEU, lw=1.6)
    ax.plot(ai, vi, color=BLEU, lw=1.1, ls="--")
    ax.set_title(titre, loc="left", fontsize=9.5, fontweight="bold", color=INK)
    ax.set_xlim(1951, 2020)
    ax.set_ylim(0, ymax)
    step = 1000 if ymax > 3000 else 500
    ax.set_yticks(range(0, int(ymax) + 1, step))
    ax.set_yticklabels([f"{v:,} €".replace(",", " ") for v in range(0, int(ymax) + 1, step)])
    ax.grid(axis="y", color="#e2ded4", lw=0.8)
    ax.set_axisbelow(True)
    for (x, y, t, c, kw) in etiquettes(a, net, l_ret, l_csg, cout):
        ax.text(x, y, t, color=c, ha="center", va="center", **{"fontsize": 7.5, **kw})


plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.spines.top": False, "axes.spines.right": False})
fig, (g1, g2) = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw=dict(wspace=0.18))


def et_moy(a, net, l_ret, l_csg, cout):
    i = {y: a.index(y) for y in (1995, 2003)}
    return [(1995, (l_csg[i[1995]] + cout[i[1995]]) / 2, "Autres cotisations", "#6b6b6b", dict(style="italic")),
            (2003, (net[i[2003]] + l_ret[i[2003]]) / 2, "Cotisations\nretraite", ROUGE, dict(fontweight="bold")),
            (1985, net[a.index(1985)] / 2, "Salaire net", BLEU, dict(fontweight="bold"))]


def et_smic(a, net, l_ret, l_csg, cout):
    i = {y: a.index(y) for y in (1985, 1990)}
    return [(1985, (l_csg[i[1985]] + cout[i[1985]]) / 2, "Autres\ncotisations", "#6b6b6b", dict(style="italic")),
            (1990, (net[i[1990]] + l_ret[i[1990]]) / 2, "Cotisations\nretraite", ROUGE, dict(fontweight="bold")),
            (1980, net[a.index(1985)] / 2, "Salaire net", BLEU, dict(fontweight="bold"))]


panneau(g1, *series("reconstitution.csv", "ir_moy"), "Salaire moyen (non cadre)", 5300, et_moy)
panneau(g2, *series("reconstitution_smic.csv", "ir_smic"), "SMIC", 2300, et_smic)
g1.set_ylabel("Euros de 2026 par mois")
g2.axvline(1993, color="#999999", lw=0.6, ls=":")
g2.text(1992.5, 2260, "1993 : premiers\nallègements", fontsize=6.5, color="#555555", va="top", ha="right")
g2.axvline(2000, color="#999999", lw=0.6, ls=":")
g2.text(2000.5, 260, "2000-2005 :\n35 heures\n(GMR)", fontsize=6.5, color="#555555", va="center")


def csg_fleche(ax, a, cle, x_txt, y_txt):
    R = list(csv.DictReader(open(D / cle, encoding="utf-8")))
    r = R[[int(x["annee"]) for x in R].index(2012)]
    y = float(r["net"]) + float(r["ret"]) + float(r["csg"]) / 2
    ax.annotate("CSG-CRDS", xy=(2012, y), xytext=(x_txt, y_txt), fontsize=7.5, color=VIOLET, fontweight="bold",
                ha="center", arrowprops=dict(arrowstyle="-", color=VIOLET, lw=0.8))


csg_fleche(g1, None, "reconstitution.csv", 2004, 4200)
csg_fleche(g2, None, "reconstitution_smic.csv", 2008, 2200)
fig.text(0.01, 0.0,
         "Salarié à temps plein, non cadre. Salaire net moyen à temps complet, SMIC brut et net, taux de cotisations : Insee, séries longues sur les "
         "salaires. Coût employeur au SMIC après allègements\ngénéraux (Insee) ; 2000-2005 : garantie mensuelle (GMR) interpolée de 169 h à 151,67 h. "
         "CICE déduit du coût en 2013-2018. Allègements imputés d'abord aux cotisations non contributives (famille,\nmaladie, puis CSA, FNAL, chômage), "
         "le reste à la vieillesse puis à la retraite complémentaire. Hors accidents du travail, versement mobilité, prévoyance. Impôt sur le revenu "
         "(célibataire sans enfant) :\nOpenFisca-France de 2002 à 2020 (après décote et réductions, non perçu sous 61 €) ; avant 2002, salaire moyen : "
         "part lue sur le graphique de S. Catherine, recalée sur OpenFisca 2002-2006 ; SMIC : non\nreconstitué. Prime pour l'emploi et prime d'activité "
         "non représentées. Avant 1968, assurance sociale partagée selon le barème de 1968 (hypothèse ; Catherine semble retenir environ moitié-moitié).",
         fontsize=6.5, color="#555555", va="top")
for ext in ("png", "pdf"):
    fig.savefig(D / f"cout_employeur_moyen_smic.{ext}", dpi=200, bbox_inches="tight")
print("figure écrite")
