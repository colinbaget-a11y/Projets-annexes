"""Graphiques de la partie III (texte de Colin du 19/12/2026), un fichier PNG par graphique dans partie3/fig/.

Chaque graphique reprend un exemple ou un chiffre du texte ; les nombres sont lus dans les sorties de calcul
(note8p/sorties/*.json), sauf les exemples du texte lui-même (machine de 100 000 €, logement de 300 000 €).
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
B5, IS8, P5, F3 = J("bouclage5.json"), J("is8.json"), J("pfu5.json"), J("foncier3.json")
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

# ---------------------------------------------------------------- IS 1 : la machine de 100 000 € du texte
fig, ax = plt.subplots(figsize=DEMI, layout="constrained")
an = np.arange(1, 6)
auj, ref = [20] * 5, [60, 10, 10, 10, 10]          # texte : amortissement linéaire sur cinq ans ; moitié déduite à l'achat
ax.bar(an - 0.2, auj, 0.38, color=AUJ, label="Aujourd'hui", zorder=3)
ax.bar(an + 0.2, ref, 0.38, color=PROP, label="Réforme", zorder=3)
for x, v in zip(an + 0.2, ref):
    ax.text(x, v + 1.5, str(v), ha="center", fontsize=7, color=ENCRE)
ax.text(1 - 0.2, 21.5, "20", ha="center", fontsize=7, color=ENCRE2)
ax.set_xticks(an)
ax.set_xticklabels([f"Année {i}" for i in an], fontsize=7)
ax.set_ylim(0, 70)
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: _fr(v) + " k€"))
titre(ax, "Montant déduit du bénéfice imposable")
ax.legend(loc="upper right", handlelength=1.2, fontsize=7)
axes(ax)
ecrit(fig, "fig_is_machine")

# ---------------------------------------------------------------- IS 2 : coût annuel de la déduction immédiate
ded = IS8["deduction_50_des_2028"]
ans = [str(a) for a in range(2028, 2041)]
cout = [-ded[a] for a in ans]
CHIFFRES["is_deduction"] = {a: round(c, 2) for a, c in zip(ans, cout)}
fig, ax = plt.subplots(figsize=DEMI, layout="constrained")
ax.bar(range(len(ans)), cout, 0.7, color=HAUSSE, zorder=3)
for i, a in enumerate(ans):
    if a in ("2029", "2032", "2040"):
        ax.text(i, cout[i] + 0.25, _fr(cout[i], 1), ha="center", fontsize=7, color=ENCRE)
ax.set_xticks(range(0, len(ans), 2))
ax.set_xticklabels(ans[::2], fontsize=7)
ax.set_ylim(0, 10.5)
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: _fr(v)))
titre(ax, "Coût de la déduction immédiate (Md€ par an)")
axes(ax)
ecrit(fig, "fig_is_cout")

# ---------------------------------------------------------------- épargne 1 : taux à recettes constantes
R = P5["resultats"]
lab = ["Aujourd'hui", "Assurance-vie, épargne\nsalariale au droit commun", "Livrets réglementés\nen plus (hors LEP)"]
val = [31.4, R["sans_livrets"]["pfu"], R["lep_garde"]["pfu"]]
CHIFFRES["pfu_taux"] = dict(zip(("aujourdhui", "sans_livrets", "avec_livrets"), [round(v, 2) for v in val]))
fig, ax = plt.subplots(figsize=DEMI, layout="constrained")
yy = [2, 1, 0]
ax.barh(yy, val, 0.6, color=[AUJ, NAIF, PROP], zorder=3)
for y_, v in zip(yy, val):
    ax.text(v + 0.4, y_, _fr(v, 1) + " %", va="center", fontsize=7.5, color=ENCRE)
ax.set_yticks(yy)
ax.set_yticklabels(lab, fontsize=7)
ax.set_xlim(0, 38)
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: _fr(v) + " %"))
titre(ax, "Taux à recettes constantes")
axes(ax, grille="x")
ecrit(fig, "fig_pfu_taux")

# ---------------------------------------------------------------- épargne 2 : ce qu'il reste d'un bénéfice distribué
taux = [31.4, 30, 25, 15]
reste = [75 * (1 - t / 100) for t in taux]
CHIFFRES["benefice_distribue_reste"] = dict(zip(map(str, taux), [round(v, 2) for v in reste]))
fig, ax = plt.subplots(figsize=DEMI, layout="constrained")
ax.bar(range(4), reste, 0.6, color=[AUJ, PROP, NAIF, NAIF], zorder=3)
for i, v in enumerate(reste):
    ax.text(i, v + 1.2, _fr(v + 1e-9, 1) + " €", ha="center", fontsize=7.5, color=ENCRE)
ax.axhline(50, color=ENCRE, lw=0.9, ls=(0, (4, 2)), zorder=4, label="Un euro sur deux")
ax.legend(loc="upper left", handlelength=1.8, fontsize=7)
ax.set_xticks(range(4))
ax.set_xticklabels(["31,4 %\n(aujourd'hui)", "30 %\n(proposé)", "25 %", "15 %"], fontsize=7)
ax.set_xlabel("Taux du prélèvement forfaitaire", fontsize=7)
ax.set_ylim(0, 82)
ax.set_yticks([0, 25, 50, 75])
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: _fr(v) + " €"))
titre(ax, "Reste de 100 € de bénéfice distribué")
axes(ax)
ecrit(fig, "fig_pfu_distribue")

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

# ---------------------------------------------------------------- foncier 2 : recettes en 2032
f32 = F3["annuel_par_scenario"][F3["scenario_central"]["nom"]]["2032"]
taxe, dm, net = f32["taxe_fonciere_nouvelle"], f32["dmto"], f32["net"]
autres = net - taxe - dm
CHIFFRES["foncier_2032"] = dict(taxe=taxe, dmto=dm, autres=round(autres, 3), net=net)
fig, ax = plt.subplots(figsize=DEMI, layout="constrained")
bas = [0, taxe + dm, taxe + dm + autres, 0]
haut = [taxe, -dm, -autres, net]
coul = [PROP, AUJ, AUJ, PROP]
ax.bar(range(4), haut, 0.6, bottom=bas, color=coul, zorder=3)
for i, (b, h, v) in enumerate(zip(bas, haut, [taxe, dm, autres, net])):
    ax.text(i, b + h + 0.35, _fr(v, 1).replace("−", "−") if v < 0 else "+" + _fr(v, 1), ha="center", fontsize=7.5, color=ENCRE)
ax.set_xticks(range(4))
ax.set_xticklabels(["Taxe sur\nle sol", "Droits de\nmutation", "Déductibilité,\nreport", "Recette\nnette"], fontsize=7)
ax.set_ylim(0, 18)
ax.set_yticks([0, 5, 10, 15])
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: _fr(v)))
titre(ax, "Recettes publiques en 2032 (Md€)")
axes(ax)
ecrit(fig, "fig_foncier_recettes")

# ---------------------------------------------------------------- foncier 3 : construire ou attendre
g = F3["g6"]
ref_ = g[F3["scenario_central"]["nom"]]
v_auj = [g["aujourdhui"]["nu"], g["aujourdhui"]["bati"]]
v_ref = [ref_["nu"], ref_["bati"]]
CHIFFRES["foncier_construire"] = dict(aujourdhui=[round(v) for v in v_auj], reforme=[round(v) for v in v_ref],
                                      terrain=g["sol"], immeuble=g["bati"])
fig, ax = plt.subplots(figsize=DEMI, layout="constrained")
x = np.arange(2)
ax.bar(x - 0.2, v_auj, 0.38, color=AUJ, label="Aujourd'hui", zorder=3)
ax.bar(x + 0.2, v_ref, 0.38, color=PROP, label="Réforme", zorder=3)
for xx, v in list(zip(x - 0.2, v_auj)) + list(zip(x + 0.2, v_ref)):
    ax.text(xx, v + 60, _fr(v) + " €", ha="center", fontsize=7, color=ENCRE)
ax.set_xticks(x)
ax.set_xticklabels(["Terrain laissé nu", "Terrain construit"], fontsize=7.5)
ax.set_ylim(0, 3500)
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: _fr(v) + " €"))
titre(ax, "Impôt foncier annuel de deux parcelles voisines")
ax.legend(loc="upper left", handlelength=1.2, fontsize=7)
axes(ax)
ecrit(fig, "fig_foncier_construire")

# ---------------------------------------------------------------- comptes : solde par bloc et par année
A = B5["annuel"]
ans = [str(a) for a in range(2027, 2041)]
IS_CLES = ("is_net_prudent", "is_revalorisation_deficits", "cir_tiers_restant", "is_outre_mer", "is_niches_sectorielles",
           "is_boite_brevets", "is_deduction_des_2028", "is_fin_surtaxe", "is_fin_csb")
blocs = {
    "Foncier": [A[a]["foncier_taxe_sol"] + A[a]["foncier_dmto"] + A[a]["foncier_autres"] for a in ans],
    "Heures supplémentaires": [A[a]["heures_sup_cotisations"] for a in ans],
    "Épargne": [A[a]["pfu_assiette_large"] for a in ans],
    "Impôt sur les sociétés": [sum(A[a][k] for k in IS_CLES) for a in ans],
}
solde = [A[a]["solde"] for a in ans]
assert max(abs(sum(b[i] for b in blocs.values()) - solde[i]) for i in range(len(ans))) < 0.02
CHIFFRES["comptes"] = {a: dict({k: round(v[i], 2) for k, v in blocs.items()}, solde=round(solde[i], 2)) for i, a in enumerate(ans)}
fig, ax = plt.subplots(figsize=(6.3, 2.6), layout="constrained")
coul = {"Foncier": PROP, "Heures supplémentaires": NAIF, "Épargne": "#c9c9c9", "Impôt sur les sociétés": HAUSSE}
pos, neg = np.zeros(len(ans)), np.zeros(len(ans))
for k, v in blocs.items():
    v = np.array(v)
    ax.bar(range(len(ans)), np.maximum(v, 0), 0.68, bottom=pos, color=coul[k], label=k, zorder=3, edgecolor="white", lw=0.6)
    ax.bar(range(len(ans)), np.minimum(v, 0), 0.68, bottom=neg, color=coul[k], zorder=3, edgecolor="white", lw=0.6)
    pos, neg = pos + np.maximum(v, 0), neg + np.minimum(v, 0)
ax.plot(range(len(ans)), solde, color=ENCRE, lw=1.4, marker="o", ms=3.2, label="Solde", zorder=5)
for a in ("2029", "2032", "2040"):
    i = ans.index(a)
    ax.annotate(("+" if solde[i] > 0 else "") + _fr(solde[i], 1), (i, solde[i]), xytext=(0, 6 if solde[i] > 0 else -11),
                textcoords="offset points", ha="center", fontsize=7.5, color=ENCRE, fontweight="bold",
                bbox=dict(facecolor="white", edgecolor="none", pad=0.5), zorder=6)
ax.axhline(0, color="#8a8984", lw=0.6, zorder=4)
ax.set_xticks(range(len(ans)))
ax.set_xticklabels(ans, fontsize=7)
ax.set_ylim(-15, 9)
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: _fr(v)))
titre(ax, "Effet sur les recettes publiques (Md€ de 2025 par an)")
ax.legend(loc="lower right", ncol=3, handlelength=1.2, fontsize=7)
axes(ax)
ecrit(fig, "fig_comptes")

(ICI / "figures_partie3.json").write_text(json.dumps(CHIFFRES, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(CHIFFRES, ensure_ascii=False)[:1800])
