"""Barème lissé : le calcul simple.

Trois ingrédients seulement :
  1. la distribution des revenus individuels (IRCOM 2024, foyers découpés en adultes ; voir ir_simple.foyers) ;
  2. la recette à trouver (chiffres publiés : IR, CSG, CRDS, niches gardées ; voir ir_simple, cible) plus
     l'enveloppe rendue aux familles (coût publié du quotient familial, CPO : 17,1 Md€) ;
  3. une forme de courbe sans marche ni seuil, à un seul paramètre libre :

         m(y) = M / (1 + (y_demi / y)^k)

     m : taux marginal ; M : taux du haut (choisi, 50 %) ; k : raideur de la montée (choisie, 2) ;
     y_demi : revenu où le taux marginal atteint M / 2, seul paramètre calculé, pour que la recette soit la bonne.

On ne simule pas le droit actuel et on n'applique aucun coefficient de recalage : la recette à trouver vient des
comptes publiés, pas d'un modèle. Lancer depuis `fiscalite/` : python3 note8p/ir_simple/ir_lisse.py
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

ICI = Path(__file__).parent
M_HAUT, K, ENV_ENFANTS = 0.50, 2.0, m.CPO_QF
GRILLE = np.linspace(0, 3e6, 300001)                           # pas de 10 €


def bareme(y_demi, k=K, haut=M_HAUT):
    """Renvoie (taux marginal, impôt) comme fonctions du revenu annuel y."""
    def marg(y):
        y = np.maximum(np.asarray(y, float), 1e-9)
        return haut / (1 + (y_demi / y) ** k)
    mg = marg(GRILLE)
    cum = np.r_[0, np.cumsum((mg[1:] + mg[:-1]) / 2 * np.diff(GRILLE))]

    def impot(y):
        y = np.maximum(np.asarray(y, float), 0)
        return np.interp(y, GRILLE, cum) + haut * np.maximum(y - GRILLE[-1], 0)
    return marg, impot


def population(p=None):
    """Adultes (poids, revenu) et foyers, à partir de l'IRCOM. Seule hypothèse lourde : le partage des couples."""
    p = {**m.CENTRAL, **(p or {})}
    r = m.simule(p)                       # sert seulement à récupérer les foyers, le partage et la recette à trouver
    f, sp, old = r["_f"], r["_sp"], r["_old"]
    y1, y2 = m.revenus_individuels(sp, old)
    return dict(f=f, w=f.w.values, cp=f.couple.values > 0, y1=y1, y2=y2, cible=r["cible"], theta=r["theta"])


def recette(pop, impot, abattement=0.0):
    """Recette (Md€) : chaque adulte paie impot(revenu) ; l'abattement des enfants va au parent le mieux payé."""
    hi, lo = np.maximum(pop["y1"], pop["y2"]), np.minimum(pop["y1"], pop["y2"])
    ab = abattement * pop["f"].k.values
    reste = np.maximum(ab - hi, 0)
    t = impot(np.maximum(hi - ab, 0)) + impot(np.maximum(lo - reste, 0)) * pop["cp"]
    return float((pop["w"] * t).sum() / 1e9)


def resout(pop, k=K, haut=M_HAUT, env=ENV_ENFANTS, facteur=1.0):
    """y_demi tel que les adultes paient la recette à trouver plus l'enveloppe des enfants, puis abattement par
    enfant qui rend exactement cette enveloppe. `facteur` < 1 : test où la base serait surestimée."""
    lo, hi = 1e3, 1e6
    for _ in range(60):
        yd = np.sqrt(lo * hi)
        lo, hi = (lo, yd) if facteur * recette(pop, bareme(yd, k, haut)[1]) < pop["cible"] + env else (yd, hi)
    marg, impot = bareme(yd, k, haut)
    sans = facteur * recette(pop, impot)
    lo_a, hi_a = 0.0, 30000.0
    for _ in range(40):
        a = (lo_a + hi_a) / 2
        lo_a, hi_a = (a, hi_a) if sans - facteur * recette(pop, impot, a) < env else (lo_a, a)
    return dict(y_demi=yd, k=k, haut=haut, abattement=a, recette=facteur * recette(pop, impot, a), env=env)


def ligne(res):
    marg, impot = bareme(res["y_demi"], res["k"], res["haut"])
    out = {}
    for y in (10e3, 20e3, 30e3, 40e3, 60e3, 100e3, 160e3, 300e3):
        out[int(y)] = dict(marginal=float(marg(y)), moyen=float(impot(y) / y))
    return out


def main():
    pop = population()
    central = resout(pop)
    res = {"central": central, "taux": ligne(central), "cible": pop["cible"], "theta": pop["theta"]}
    # salarié seul : impôt d'aujourd'hui (IR + CSG + CRDS, calcul légal exact) et nouveau, aux multiples du Smic
    marg, impot = bareme(central["y_demi"])
    res["salarie"] = {}
    for s in (1, 1.5, 2, 3, 5, 8):
        z = s * m.SMIC_Z
        res["salarie"][str(s)] = dict(z=z, avant=float(m.cas_old(z / m.Z_W)[0]), apres=float(impot(z - m.FORFAIT)))
    # sensibilités : forme, taux du haut, partage des couples, enveloppe, base surestimée de 6 %
    var = {"k = 1,5 (montée plus douce)": dict(k=1.5), "k = 3 (montée plus raide)": dict(k=3.0),
           "taux du haut 45 %": dict(haut=0.45), "taux du haut 48 %": dict(haut=0.48),
           "enveloppe enfants 16,6 (Insee)": dict(env=m.INSEE_QF),
           "base surestimée de 6 %": dict(facteur=0.94)}
    res["variantes"] = {n: resout(pop, **v) for n, v in var.items()}
    for n, pp in {"couples plus égaux (QC 10,6)": dict(qc="bas"), "couples moins égaux (QC 13,5)": dict(qc="haut"),
                  "couples : pente 1,5": dict(pente=1.5), "sans dispersion dans la tranche": dict(disp=0.0),
                  "dispersion ±50 %": dict(disp=0.5)}.items():
        res["variantes"][n] = resout(population(pp))
    (ICI / "sorties" / "ir_lisse.json").write_text(json.dumps(res, indent=1, ensure_ascii=False, default=float))
    print(f"recette à trouver {pop['cible']:.1f} + enfants {ENV_ENFANTS} ; y_demi = {central['y_demi']:.0f} € ; "
          f"abattement {central['abattement']:.0f} € ; recette {central['recette']:.1f}")
    for y, v in res["taux"].items():
        print(f"  y = {y:7d} € : marginal {100 * v['marginal']:5.1f} %  moyen {100 * v['moyen']:5.1f} %")
    for s, v in res["salarie"].items():
        print(f"  salarié seul {s} Smic : {100 * v['avant'] / v['z']:.1f} % -> {100 * v['apres'] / v['z']:.1f} %"
              f" ({v['avant'] - v['apres']:+.0f} €)")
    for n, v in res["variantes"].items():
        print(f"  {n:34s} y_demi {v['y_demi']:7.0f} €  abattement {v['abattement']:5.0f} €")

    # figure : taux marginal et taux moyen, salarié seul, aujourd'hui et nouveau
    BLEU, VERT, GRIS = "#2a64ad", "#1f7a46", "#8a8a8a"
    plt.rcParams.update({"font.family": "Liberation Serif", "font.size": 8, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.grid": True, "axes.grid.axis": "y",
                         "grid.color": "#e6e6e6", "grid.linewidth": 0.5, "legend.frameon": False,
                         "legend.fontsize": 7})
    fig, ax = plt.subplots(1, 2, figsize=(7.1, 2.5))
    fig.subplots_adjust(wspace=0.22, left=0.06, right=0.99, top=0.88, bottom=0.17)
    z = np.linspace(500, 250000, 2000)
    e = 50.0
    old = np.array([m.cas_old(zz / m.Z_W)[0] for zz in z])
    old_m = np.array([(m.cas_old((zz + e) / m.Z_W)[0] - m.cas_old(zz / m.Z_W)[0]) / e for zz in z])
    y = np.maximum(z - m.FORFAIT, 0)
    ax[0].plot(z / 1000, 100 * old_m, color=GRIS, lw=1.3, label="aujourd'hui (IR + CSG + CRDS)")
    ax[0].plot(z / 1000, 100 * marg(y), color=VERT, lw=1.7, label="nouvel impôt")
    for nom, ls in (("k = 1,5 (montée plus douce)", ":"), ("k = 3 (montée plus raide)", "--")):
        v = res["variantes"][nom]
        ax[0].plot(z / 1000, 100 * bareme(v["y_demi"], v["k"])[0](y), color=VERT, lw=0.7, ls=ls,
                   label=nom.replace(" (", ", ").replace(")", ""))
    ax[0].set_title("Taux marginal (%)", fontsize=8, loc="left")
    ax[1].plot(z / 1000, 100 * old / z, color=GRIS, lw=1.3, label="aujourd'hui")
    ax[1].plot(z / 1000, 100 * impot(y) / z, color=VERT, lw=1.7, label="nouvel impôt")
    ax[1].set_title("Taux moyen (%)", fontsize=8, loc="left")
    for a in ax:
        a.set_xlim(0, 250)
        a.set_ylim(0, 60)
        a.set_xlabel("revenu après cotisations, salarié seul sans enfant (k€)", fontsize=7)
        for s in (1, 2, 3):
            a.axvline(s * m.SMIC_Z / 1000, color=GRIS, lw=0.5, ls=":")
    ax[0].legend(loc="lower right")
    ax[1].legend(loc="lower right")
    for ext in ("pdf", "png"):
        fig.savefig(ICI / "fiche" / f"fig_lisse.{ext}", dpi=220)


if __name__ == "__main__":
    main()
