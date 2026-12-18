"""Barème lissé retenu : m(y) = m0 + (M - m0) / (1 + (y_demi / y)^k), m0 = 8 %, M = 48 %, k = 2.
y_demi est calculé pour la recette. Lancer depuis `fiscalite/` : python3 note8p/ir_simple/ir_lisse_final.py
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
import ir_lisse as L                                          # noqa: E402

G = L.GRILLE
M0, M, K = 0.08, 0.48, 2.0
pop = L.population()
besoin = pop["cible"] + L.ENV_ENFANTS


def impot_de(mg):
    cum = np.r_[0, np.cumsum((mg[1:] + mg[:-1]) / 2 * np.diff(G))]
    return lambda y: np.interp(np.maximum(y, 0), G, cum) + mg[-1] * np.maximum(y - G[-1], 0)


def courbe(yd, m0=M0, haut=M, k=K):
    return m0 + (haut - m0) / (1 + (yd / np.maximum(G, 1e-9)) ** k)


def resout(facteur=1.0, haut=M):
    lo, hi = 1e2, 3e6
    for _ in range(60):
        yd = np.sqrt(lo * hi)
        lo, hi = (lo, yd) if facteur * L.recette(pop, impot_de(courbe(yd, haut=haut))) < besoin else (yd, hi)
    return yd


yd = resout()
mg = courbe(yd)
imp = impot_de(mg)
print(f"y_demi = {yd:.0f} € ; recette {L.recette(pop, imp):.1f} pour {besoin:.1f}")
# test : base surestimée de 6 %, quel plafond pour garder la même demi-montée ?
lo, hi = 0.40, 0.70
for _ in range(40):
    h = (lo + hi) / 2
    lo, hi = (h, hi) if 0.94 * L.recette(pop, impot_de(courbe(yd, haut=h))) < besoin else (lo, h)
print(f"base surestimée de 6 % : plafond {100 * h:.1f} % à y_demi inchangé")

# grille jusqu'à 3 M€ : au-delà de 250 000 €, la tranche à 45 % et la contribution sur les hauts revenus
z = np.r_[np.linspace(500, 250000, 2000), np.linspace(251000, 3e6, 2750)]
e = 50.0
old = np.array([m.cas_old(zz / m.Z_W)[0] for zz in z])
old_m = np.array([(m.cas_old((zz + e) / m.Z_W)[0] - m.cas_old(zz / m.Z_W)[0]) / e for zz in z])
y = z - m.FORFAIT
VERT, GRIS = "#1f7a46", "#8a8a8a"
plt.rcParams.update({"font.family": "Liberation Serif", "font.size": 8, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.grid": True, "axes.grid.axis": "y", "grid.color": "#e6e6e6",
                     "grid.linewidth": 0.5, "legend.frameon": False, "legend.fontsize": 7})
fig, ax = plt.subplots(1, 2, figsize=(7.1, 2.6))
fig.subplots_adjust(wspace=0.22, left=0.06, right=0.99, top=0.88, bottom=0.17)
for a, (o, n, t) in zip(ax, ((old_m, np.interp(y, G, mg), "Taux marginal (%)"),
                             (old / z, imp(y) / z, "Taux moyen (%)"))):
    a.plot(z / 1000, 100 * o, color=GRIS, lw=1.3, label="aujourd'hui (IR + CSG + CRDS, taux réels)")
    a.plot(z / 1000, 100 * n, color=VERT, lw=1.8, label="nouvel impôt : 8 % au premier euro, 48 % en haut")
    a.set_title(t, fontsize=8, loc="left")
    a.set_xlim(0, 250)
    a.set_ylim(0, 60)
    a.set_xlabel("revenu après cotisations, salarié seul sans enfant (k€)", fontsize=7)
    for s in (1, 2, 3):
        a.axvline(s * m.SMIC_Z / 1000, color=GRIS, lw=0.5, ls=":")
ax[0].legend(loc="upper left", bbox_to_anchor=(0.0, 1.02))
fig.savefig(Path(__file__).parent / "fiche" / "fig_lisse_final.png", dpi=220)
for v in (10e3, 20e3, 30e3, 40e3, 60e3, 100e3, 160e3, 220e3, 300e3, 600e3):
    print(f"y = {v:7.0f} : marginal {100 * np.interp(v, G, mg):.1f} %  aujourd'hui {100 * np.interp(v + 500, z, old_m):.1f} %")
d = np.interp(y, G, mg) - old_m
print(f"excès max {100 * d.max():.1f} pts, zone z = {z[d > 0.002].min():.0f} à {z[d > 0.002].max():.0f} €")
for s in (1, 1.5, 2, 3, 5, 8, 12):
    zz = s * m.SMIC_Z
    o = m.cas_old(zz / m.Z_W)[0]
    print(f"{s} Smic : {100 * o / zz:.1f} % -> {100 * imp(zz - 500) / zz:.1f} % ({o - imp(zz - 500):+.0f} €)")

# sorties pour les fiches
abat = None
sans = L.recette(pop, imp)
lo, hi = 0.0, 30000.0
for _ in range(40):
    abat = (lo + hi) / 2
    lo, hi = (abat, hi) if sans - L.recette(pop, imp, abat) < L.ENV_ENFANTS else (lo, abat)
hi_y, lo_y = np.maximum(pop["y1"], pop["y2"]), np.minimum(pop["y1"], pop["y2"])
base = float((pop["w"] * (hi_y + lo_y * pop["cp"])).sum() / 1e9)
r_auj = L.recette(pop, impot_de(np.interp(G, y, old_m)))
out = dict(m0=M0, haut=M, k=K, y_demi=yd, abattement=abat, besoin=besoin, cible=pop["cible"], env=L.ENV_ENFANTS,
           base=base, recette_bareme_actuel=r_auj, plafond_base_moins_6=h,
           taux={int(v): dict(nouveau=float(np.interp(v, G, mg)), auj=float(np.interp(v + 500, z, old_m)))
                 for v in (10e3, 20e3, 30e3, 40e3, 60e3, 100e3, 160e3, 220e3, 300e3, 600e3)},
           salarie={str(s): dict(z=s * m.SMIC_Z, avant=float(m.cas_old(s * m.SMIC_Z / m.Z_W)[0]),
                                 apres=float(imp(s * m.SMIC_Z - 500))) for s in (1, 1.5, 2, 3, 5, 8, 12)})
(Path(__file__).parent / "sorties" / "ir_lisse_final.json").write_text(json.dumps(out, indent=1))
print(f"abattement {abat:.0f} € ; base {base:.0f} Md€ ; barème actuel sur assiette élargie {r_auj:.1f}")
