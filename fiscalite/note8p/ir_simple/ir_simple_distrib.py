"""Graphiques de contrôle : distribution des revenus et de l'impôt, aujourd'hui et après la réforme.

Lancer depuis `fiscalite/` : python3 note8p/ir_simple/ir_simple_distrib.py -> fiche/fig_distrib.pdf et .png
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).parent))
import ir_simple as m                                         # noqa: E402

F = Path(__file__).parent / "fiche"
BLEU, VERT, GRIS, CLAIR, ENCRE = "#2a64ad", "#1f7a46", "#8a8a8a", "#c9c9c9", "#222222"
plt.rcParams.update({"font.family": "Liberation Serif", "font.size": 8, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.grid": True, "axes.grid.axis": "y", "grid.color": "#e6e6e6",
                     "grid.linewidth": 0.5, "legend.frameon": False, "legend.fontsize": 7.5})

c = m.simule(dict(m.CENTRAL))
f, old, n, sp = c["_f"], c["_old"], c["_n"], c["_sp"]
w = f.w.values
x = f.attrs["x"]

# groupes de tranches de RFR (IRCOM)
GROUPES = [("<10", 0, 1), ("10-15", 1, 3), ("15-20", 3, 4), ("20-30", 4, 5), ("30-50", 5, 6), ("50-100", 6, 7),
           ("100-200", 7, 8), ("200-500", 8, 11), ("0,5-1 M", 11, 16), (">1 M", 16, 25)]
lab = [g[0] for g in GROUPES]


def par_groupe(v_tranche):
    return np.array([v_tranche[a:b].sum() for _, a, b in GROUPES])


def tranche_sum(v):
    return np.bincount(f.tr.values, weights=w * v, minlength=len(x)) / 1e9


foyers = par_groupe(x.foyers.values) / 1e6
ir_obs = par_groupe(x.impot_net_keur.values) / 1e6                       # IRCOM, revenus 2024
ir_mod = par_groupe(tranche_sum(old["ir"]))
csg_mod = par_groupe(tranche_sum(old["csg"] + old["crds"]))
nouveau = par_groupe(tranche_sum(n)) * c["k_rec"]
# IR payé au PFU (inchangé) : dans l'impôt net de l'IRCOM (91,7) mais pas dans l'IR au barème (82,1) ; réparti
# comme le capital au PFU dans le modèle (moitié au prorata, moitié en haut) [H]
pfu_ir = ir_obs.sum() - m.IR_NET
pfu = pfu_ir * par_groupe(x.cap.values) / x.cap.values.sum()
y1, y2 = m.revenus_individuels(sp, old)

fig, ax = plt.subplots(2, 2, figsize=(7.1, 5.6))
fig.subplots_adjust(hspace=0.62, wspace=0.28, left=0.07, right=0.99, top=0.95, bottom=0.10)

# (a) foyers par tranche de RFR
a = ax[0, 0]
xx = np.arange(len(lab))
a.bar(xx, foyers, color=BLEU, width=0.7)
a.set_xticks(xx, lab, fontsize=6.5, rotation=35, ha="right", rotation_mode="anchor")
a.set_title("a. Foyers fiscaux par tranche de RFR (millions, IRCOM)", fontsize=8, loc="left")
a.set_xlabel("RFR du foyer (k€)", fontsize=7)

# (b) adultes par revenu individuel (base du nouvel impôt)
a = ax[0, 1]
cp = f.couple.values > 0
yy = np.r_[y1, y2[cp]]
ww = np.r_[w, w[cp]]
bords = np.r_[np.arange(0, 150001, 5000), np.inf]
h = np.histogram(np.minimum(yy, 150001), bins=bords, weights=ww)[0] / 1e6
a.bar(bords[:-1] / 1000 + 2.5, h, width=4.3, color=VERT)
for s, t in ((1, "1 Smic"), (2, "2"), (3, "3")):
    a.axvline(s * m.SMIC_Z / 1000, color=GRIS, lw=0.6, ls=":")
    a.text(s * m.SMIC_Z / 1000 + 1, h.max() * 0.97, t, fontsize=6.5, color=GRIS)
a.set_xlim(0, 155)
a.set_xticks([0, 25, 50, 75, 100, 125, 150], ["0", "25", "50", "75", "100", "125", "150 et +"])
a.set_title("b. Adultes par revenu individuel (millions, modèle)", fontsize=8, loc="left")
a.set_xlabel("revenu individuel imposable dans le nouvel impôt (k€)", fontsize=7)
print(f"adultes {ww.sum() / 1e6:.1f} M ; revenu {np.sum(ww * yy) / 1e9:.0f} Md€ ; "
      f"médiane {np.interp(0.5, np.cumsum(ww[np.argsort(yy)]) / ww.sum(), np.sort(yy)):.0f} €")

# (c) le modèle face à l'observé : IR d'aujourd'hui par tranche
a = ax[1, 0]
lw = 0.36
a.bar(xx - lw / 2, ir_obs - pfu, width=lw, color=BLEU, label="observé : IR net hors PFU (IRCOM 2024)")
a.bar(xx + lw / 2, ir_mod, width=lw, color="white", edgecolor=GRIS, lw=0.8,
      label="modèle : IR avant réductions et crédits")
a.axhline(0, color=ENCRE, lw=0.5)
a.set_xticks(xx, lab, fontsize=6.5, rotation=35, ha="right", rotation_mode="anchor")
a.set_title("c. IR d'aujourd'hui par tranche de RFR (Md€)", fontsize=8, loc="left")
a.set_xlabel("RFR du foyer (k€)", fontsize=7)
a.legend(loc="upper left", fontsize=6.5)

# (d) effet de la réforme, à erreur de modèle égale : taux moyen avant et après, tous deux simulés et recalés
a = ax[1, 1]
k = c["kappa"]
avant = k * (ir_mod + csg_mod)
rev = par_groupe(tranche_sum(y1 + y2))
a.plot(xx, 100 * avant / rev, color=GRIS, lw=1.6, marker="o", ms=3, label="aujourd'hui (IR + CSG + CRDS)")
a.plot(xx, 100 * nouveau / rev, color=VERT, lw=1.6, marker="o", ms=3, label="nouvel impôt")
a.set_xticks(xx, lab, fontsize=6.5, rotation=35, ha="right", rotation_mode="anchor")
a.set_ylim(0, None)
a.set_title("d. Taux moyen, modèle avant et après (% du revenu)", fontsize=8, loc="left")
a.set_xlabel("RFR du foyer (k€)", fontsize=7)
a.legend(loc="upper left")

for ext in ("pdf", "png"):
    fig.savefig(F / f"fig_distrib.{ext}", dpi=200)
print("PFU IR", round(pfu_ir, 2))
print("tranche  foyers  IR obs hors PFU  IR modèle  avant(modèle)  après  écart/foyer (€)")
for i, l in enumerate(lab):
    print(f"{l:8s} {foyers[i]:6.2f} {ir_obs[i] - pfu[i]:8.1f} {ir_mod[i]:8.1f} {avant[i]:8.1f} {nouveau[i]:8.1f}"
          f" {1000 * (nouveau[i] - avant[i]) / foyers[i]:+8.0f}")
print("totaux", round(avant.sum(), 1), round(nouveau.sum(), 1))
