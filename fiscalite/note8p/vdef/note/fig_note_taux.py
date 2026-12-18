"""Deux figures de la note définitive : taux marginal et taux moyen d'un salarié seul sans enfant.

Trois barèmes, sur le revenu annuel après cotisations sociales (IR + CSG + CRDS + contribution sur les hauts revenus) :
- aujourd'hui : droit 2025, taux réels (modèle ir_simple, cas_old) ;
- lissage seul : même forme que le barème retenu (8 % au premier euro, 50 % en haut), niches et quotients conservés,
  donc même recette brute que le barème actuel sur l'assiette élargie (309,9 Md€) ; seul y_demi est recalculé ;
- réforme : barème retenu (ir_lisse_final.json), 251,8 Md€ grâce à la suppression de la plupart des niches.
Le salarié seul sans enfant n'a pas de niche : pour lui, l'écart entre les deux dernières courbes est tout le gain
que permet l'élargissement de l'assiette. Hypothèse : la valeur des niches conservées ne dépend pas du barème.

Lancer depuis `fiscalite/` : python3 note8p/vdef/note/fig_note_taux.py
"""
import json
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent
NOTE8P = ICI.parents[1]
sys.path[:0] = [str(NOTE8P / "ir_simple"), str(NOTE8P)]
import ir_simple as m                                         # noqa: E402
import ir_lisse as L                                          # noqa: E402
from charte import AUJ, NAIF, PROP, ENCRE2, plt, axes, _fr   # noqa: E402
from matplotlib.ticker import FuncFormatter                   # noqa: E402

J = json.loads((NOTE8P / "ir_simple/sorties/ir_lisse_final.json").read_text())
M0, M, YD = J["m0"], J["haut"], J["y_demi"]
G = L.GRILLE
pop = L.population()


def impot_de(mg):
    cum = np.r_[0, np.cumsum((mg[1:] + mg[:-1]) / 2 * np.diff(G))]
    return lambda y: np.interp(np.maximum(y, 0), G, cum) + mg[-1] * np.maximum(y - G[-1], 0)


def courbe(yd):
    return M0 + (M - M0) / (1 + (yd / np.maximum(G, 1e-9)) ** 2)


# lissage seul : même recette brute que le barème actuel sur l'assiette élargie
cible = J["recette_bareme_actuel"]
lo, hi = 1e2, 3e6
for _ in range(60):
    yd_l = np.sqrt(lo * hi)
    lo, hi = (lo, yd_l) if L.recette(pop, impot_de(courbe(yd_l))) < cible else (yd_l, hi)
mg_l, mg_r = courbe(yd_l), courbe(YD)
imp_l, imp_r = impot_de(mg_l), impot_de(mg_r)

z = np.linspace(3000, 300000, 3000)                           # revenu après cotisations
y = z - m.FORFAIT
e = 50.0
auj_t = np.array([m.cas_old(v / m.Z_W)[0] for v in z])
auj_m = np.array([(m.cas_old((v + e) / m.Z_W)[0] - m.cas_old((v - e) / m.Z_W)[0]) / (2 * e) for v in z])
courbes = {
    "marginal": (100 * auj_m, 100 * np.interp(y, G, mg_l), 100 * np.interp(y, G, mg_r)),
    "moyen": (100 * auj_t / z, 100 * imp_l(y) / z, 100 * imp_r(y) / z),
}
smics = [k * m.SMIC_Z for k in (1, 2, 3, 5)]
for nom, (a, l, r) in courbes.items():
    fig, ax = plt.subplots(figsize=(6.3, 2.6))
    ax.plot(z, a, color=AUJ, lw=1.4, label="Aujourd'hui")
    ax.plot(z, l, color=NAIF, lw=1.8, label="Lissage seul (niches conservées, même recette)")
    ax.plot(z, r, color=PROP, lw=2.0, label="Réforme retenue (niches supprimées)")
    ax.legend(loc="lower right", handlelength=1.8)
    for k, s in zip((1, 2, 3, 5), smics):
        ax.axvline(s, color=ENCRE2, lw=0.4, ls=":", zorder=0)
        ax.text(s + 1500, 57.5, f"{k} Smic" if k == 1 else str(k), color=ENCRE2, fontsize=6.5, va="top")
    ax.set_xlim(0, 300000)
    ax.set_ylim(0, 58)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: _fr(v / 1000) + " k€"))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: _fr(v) + " %"))
    ax.set_xlabel("Revenu annuel après cotisations sociales, salarié seul sans enfant")
    axes(ax)
    fig.savefig(ICI / f"fig_taux_{nom}.png", dpi=220)
    fig.savefig(ICI / f"fig_taux_{nom}.pdf")
    plt.close(fig)

pts = (10e3, 19179.0, 30e3, 40e3, 60e3, 100e3, 200e3, 300e3)
out = dict(cible_lissage=cible, y_demi_lissage=yd_l, y_demi_reforme=YD,
           points={int(p): dict(
               marginal=[float(np.interp(p, z, c)) for c in courbes["marginal"]],
               moyen=[float(np.interp(p, z, c)) for c in courbes["moyen"]]) for p in pts})
(ICI / "fig_note_taux.json").write_text(json.dumps(out, indent=1))
print(f"lissage seul : y_demi = {yd_l:.0f} € pour {cible:.1f} Md€ ; réforme : y_demi = {YD:.0f} €")
for p, d in out["points"].items():
    print(f"{p:>7} €  marginal " + " / ".join(f"{v:4.1f}" for v in d["marginal"])
          + "   moyen " + " / ".join(f"{v:4.1f}" for v in d["moyen"]))
