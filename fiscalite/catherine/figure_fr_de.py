"""France et Allemagne côte à côte : coût employeur mensuel en euros de 2026, salaire moyen à temps plein et bas
salaire (SMIC en France ; 40 % du salaire moyen à temps plein en Allemagne, proche du Mindestlohn de 2015-2025).
Lancer depuis fiscalite/ après les reconstitutions française et allemande :
    python3 catherine/figure_fr_de.py
Sortie : catherine/sorties/cout_employeur_france_allemagne.png et .pdf."""
import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
from ir_serie import serie_ir  # noqa: E402

D = ICI / "sorties"
INK, GRIS, ROUGE, VIOLET, BLEU = "#181a1d", "#e9e5db", "#cc3625", "#7a4fa0", "#1f3a5f"


def france(fichier, cle):
    R = list(csv.DictReader(open(D / fichier, encoding="utf-8")))
    g = lambda k: [float(r[k]) for r in R]  # noqa: E731
    return dict(a=[int(r["annee"]) for r in R], net=g("net"), csg=g("csg"), ret=g("ret"), cout=g("cout"),
                ir=serie_ir(R, cle))


def allemagne(niveau):
    R = [r for r in csv.DictReader(open(ICI / "allemagne" / "sorties" / "reconstitution_de.csv", encoding="utf-8"))
         if r["niveau"] == niveau and int(r["annee"]) >= 1951]
    g = lambda k: [float(r[k]) for r in R]  # noqa: E731
    return dict(a=[int(r["annee"]) for r in R], net=g("net"), csg=[0.0] * len(R), ret=g("ret"), cout=g("cout"),
                ir=g("ir"))


def panneau(ax, s, titre, ymax, etiquettes):
    a, net, csg, ret, cout, ir = s["a"], s["net"], s["csg"], s["ret"], s["cout"], s["ir"]
    l_ret = [n + r for n, r in zip(net, ret)]
    l_csg = [x + c for x, c in zip(l_ret, csg)]
    ax.fill_between(a, l_csg, cout, color=GRIS, lw=0)
    ax.fill_between(a, l_ret, l_csg, color=VIOLET, alpha=0.35, lw=0)
    ax.fill_between(a, net, l_ret, color=ROUGE, alpha=0.2, lw=0)
    ai = [y for y, v in zip(a, ir) if v is not None]
    ni = [n for n, v in zip(net, ir) if v is not None]
    vi = [n - v for n, v in zip(ni, [v for v in ir if v is not None])]
    ax.fill_between(ai, vi, ni, color=BLEU, alpha=0.15, lw=0)
    ax.plot(a, cout, color=INK, lw=2.0)
    if any(csg):
        ax.plot(a, l_csg, color=VIOLET, lw=1.3)
    ax.plot(a, l_ret, color=ROUGE, lw=1.5)
    ax.plot(a, net, color=BLEU, lw=1.5)
    ax.plot(ai, vi, color=BLEU, lw=1.0, ls="--")
    ax.set_title(titre, loc="left", fontsize=9.5, fontweight="bold", color=INK)
    ax.set_xlim(1951, 2025)
    ax.set_ylim(0, ymax)
    step = 1000 if ymax > 3000 else 500
    ax.set_yticks(range(0, int(ymax) + 1, step))
    ax.set_yticklabels([f"{v:,} €".replace(",", " ") for v in range(0, int(ymax) + 1, step)])
    ax.grid(axis="y", color="#e2ded4", lw=0.8)
    ax.set_axisbelow(True)
    for (x, t, c, kw, f) in etiquettes:
        i = a.index(x)
        y = f(net[i], l_ret[i], l_csg[i], cout[i], ir[i] or 0)
        ax.text(x, y, t, color=c, ha="center", va="center", **{"fontsize": 7.3, **kw})


AUT = lambda t: (t, "#6b6b6b", dict(style="italic"), lambda n, r, c, k, i: (c + k) / 2)  # noqa: E731
RET = lambda t: (t, ROUGE, dict(fontweight="bold"), lambda n, r, c, k, i: (n + r) / 2)  # noqa: E731
NET = lambda t: (t, BLEU, dict(fontweight="bold"), lambda n, r, c, k, i: (n - i) / 2)  # noqa: E731

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.spines.top": False, "axes.spines.right": False})
fig, ((f1, f2), (d1, d2)) = plt.subplots(2, 2, figsize=(11, 8.4), gridspec_kw=dict(wspace=0.18, hspace=0.28))
Y1, Y2 = 7000, 2900
panneau(f1, france("reconstitution.csv", "moy"), "France, salaire moyen (non cadre)", Y1,
        [(1984, *AUT("Autres cotisations")), (2005, *RET("Retraite")), (1985, *NET("Net après impôt"))])
panneau(f2, france("reconstitution_smic.csv", "smic"), "France, SMIC", Y2,
        [(1985, *AUT("Autres\ncotisations")), (1992, *RET("Retraite")), (1980, *NET("Net"))])
panneau(d1, allemagne("moyen"), "Allemagne (Ouest), salaire moyen à temps plein", Y1,
        [(2012, *AUT("Maladie, chômage,\ndépendance")), (2003, *RET("Retraite")), (1985, *NET("Net après impôt"))])
panneau(d2, allemagne("bas"), "Allemagne (Ouest), 40 % du salaire moyen à temps plein", Y2,
        [(2008, *AUT("Maladie, chômage,\ndépendance")), (2003, *RET("Retraite")), (1985, *NET("Net après impôt"))])
for ax in (f1, d1):
    ax.set_ylabel("Euros de 2026 par mois")
for ax in (f1, f2):
    R = list(csv.DictReader(open(D / ("reconstitution.csv" if ax is f1 else "reconstitution_smic.csv"), encoding="utf-8")))
    r = R[[int(x["annee"]) for x in R].index(2012)]
    y = float(r["net"]) + float(r["ret"]) + float(r["csg"]) / 2
    ax.annotate("CSG-CRDS", xy=(2012, y), xytext=((1999, 4150) if ax is f1 else (2008, 2200)), fontsize=7.3, color=VIOLET,
                fontweight="bold", ha="center", arrowprops=dict(arrowstyle="-", color=VIOLET, lw=0.8))
for ax in (f1, f2, d1, d2):
    ax.text(0.99, 0.02, "bande bleue : impôt sur le revenu", transform=ax.transAxes, ha="right", fontsize=6.3,
            color=BLEU, alpha=0.8)
d2.axvline(2015, color="#999999", lw=0.6, ls=":")
d2.text(2014.5, Y2 * 0.97, "2015 : Mindestlohn", fontsize=6.5, color="#555555", va="top", ha="right")
fig.text(0.01, 0.035,
         "France : voir la figure « salaire moyen et SMIC » (Insee ; IR OpenFisca 2002-2020, S. Catherine recalé avant ; SMIC net "
         "des allègements généraux et du CICE). Allemagne : salaire brut mensuel moyen des salariés\nà temps plein de l'ancienne "
         "Allemagne de l'Ouest (Destatis, série longue, hors primes), multiplié par 13,1 pour les primes annuelles (hypothèse calée sur "
         "l'OCDE 2000-2021) ; taux et plafonds de cotisations : Deutsche\nRentenversicherung, « Rentenversicherung in Zeitreihen » ; "
         "taux moyens maladie avec cotisations additionnelles, supplément dépendance des sans-enfant ; hors accidents du travail et "
         "prélèvements U1-U3. Impôt :\nLohnsteuer et Soli d'un célibataire sans enfant (classe I), hors impôt d'Église. Prix : Destatis. "
         "France 1951-2020, Allemagne 1951-2025.",
         fontsize=6.4, color="#555555", va="top")
for ext in ("png", "pdf"):
    fig.savefig(D / f"cout_employeur_france_allemagne.{ext}", dpi=200, bbox_inches="tight")
print("figure écrite")
