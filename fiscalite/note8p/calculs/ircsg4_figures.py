"""Bloc IR-CSG v4 : figures finales g1, g2, g3, g3b, g11 (note8p/charte.py). Lancer après ircsg4_cas.py :
    python3 note8p/calculs/ircsg4_figures.py
Titres et sources dans le LaTeX (fichiers *_source.tex), jamais dans l'image."""
import json
import sys
from pathlib import Path

import numpy as np

RACINE = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(RACINE / "note8p"), str(Path(__file__).resolve().parent)]
from charte import AUJ, NAIF, PROP, HAUSSE, ENCRE2, PLEINE, plt, axes, sauver, _fr  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402
import ircsg3_modele as N  # noqa: E402

J = json.loads((RACINE / "note8p/sorties/ircsg4.json").read_text(encoding="utf-8"))
V3 = json.loads((RACINE / "note8p/sorties/ircsg3.json").read_text(encoding="utf-8"))
S = N.continu(J["bareme"]["points"], J["bareme"]["taux"])
O = N.options()
SZ = 19176.48
keur = FuncFormatter(lambda v, _: _fr(v / 1000) + " k€")
pctf = FuncFormatter(lambda v, _: _fr(v) + " %")
eurf = FuncFormatter(lambda v, _: _fr(v) + " €")
CONV = "Repères : 1 Smic = 19 200 € de revenu après cotisations (21 600 € brut par an, 2025)."
SRC_OF = "OpenFisca-France 176.1 (droit des revenus 2025) ; calculs des auteurs (note8p/calculs/ircsg4_*.py)."


plt.rcParams.update({"font.family": "Liberation Sans", "legend.frameon": False})   # charte (écrasée par un import)


def reperes(ax, xmax, haut):
    for m, lab in ((1, "Smic"), (2, "2"), (3, "3 Smic")):
        if m * SZ < xmax:
            ax.axvline(m * SZ, color="#bbbbbb", lw=0.6, ls=":", zorder=0)
            ax.text(m * SZ, haut, lab, fontsize=6.5, color=ENCRE2, ha="center", va="bottom")


T = J["taux"]
z = np.array(T["z"])
# Décision du 17/12/2026 : le nouvel impôt est tracé pour un salarié, forfait de 500 € pour frais professionnels compris
# (clés final_ta_forfait et final_tm_forfait de ircsg4.json ; final_ta et final_tm restent le barème sans forfait).
TA_N, TM_N = T["final_ta_forfait"], T["final_tm_forfait"]
FORF = "Nouvel impôt : forfait de " + _fr(T["forfait_salarie"]) + " € pour frais professionnels déduit du salaire. "

# ------------------------------------------------------------------ g1 : taux moyens
fig, ax = plt.subplots(figsize=(PLEINE, 2.4))
ax.plot(z, T["auj_ta"], color=AUJ, lw=1.8, label="Aujourd'hui (IR, CEHR, CSG, CRDS), sans niche")
ax.plot(z, TA_N, color=PROP, lw=2.2, label="Nouvel impôt")
for zz in (SZ, 2 * SZ, 60e3, 100e3, 200e3):
    i = int(np.argmin(np.abs(z - zz)))
    for v_, c, dy in ((T["auj_ta"], AUJ, 1.4), (TA_N, PROP, -3.2)):
        ax.text(zz, v_[i] + dy, _fr(v_[i], 1) + " %", color=c, fontsize=6.5, ha="center")
reperes(ax, 250e3, 44)
ax.set_xlim(0, 250e3)
ax.set_ylim(0, 47)
ax.xaxis.set_major_formatter(keur)
ax.yaxis.set_major_formatter(pctf)
ax.set_xlabel("Revenu annuel après cotisations sociales", fontsize=7.5)
ax.legend(loc="lower right", fontsize=7)
axes(ax)
sauver(fig, "g1_taux_moyens", SRC_OF, "Salarié vivant seul, sans enfant, sans niche ni frais réels. " + FORF + CONV)

# ------------------------------------------------------------------ g2 : impôt payé et taux marginal (deux panneaux)
# Fusion naïve : IR actuel (abattements, décote) avec la recette de la CSG et de la CRDS reportée sur son barème
# (+ x points sur chaque tranche imposée, CSG supprimée) ; sorties/fusion_naive.json (ircsg6_fusion_naive.py).
# Calcul sur le simulateur du droit actuel (ircsg3_droit), vérifié contre OpenFisca à 0,2 point près pour ce cas-type.
import ircsg3_droit as DR  # noqa: E402
FN = json.loads((RACINE / "note8p/sorties/fusion_naive.json").read_text(encoding="utf-8"))
RA = 1.082 / 1.20                      # revenu après cotisations / salaire brut d'un salarié (modèle)
TN = np.array(FN["points"]["taux"])


def _naif(zz):
    DR.TAUX_IR = TN
    ch = DR.charge([("A", zz, RA)], 0, False, dict(csg_ded=False))
    DR.TAUX_IR = np.array(FN["taux_actuels"])
    return ch["ir"]


zg = z[z <= 280e3]
nv = _naif(zg)
naif_ta = 100 * nv / zg
naif_tm = 100 * np.gradient(nv, zg)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(PLEINE, 2.55), gridspec_kw=dict(wspace=0.28))
XM = 250e3
# (a) taux moyen : ce que l'on paie
a1.plot(z, T["auj_ta"], color=AUJ, lw=1.6, label="Aujourd'hui")
a1.plot(zg, naif_ta, color=NAIF, lw=1.4, label="Fusion naïve")
a1.plot(z, TA_N, color=PROP, lw=2.2, label="Nouvel impôt")
for zz in (3 * SZ, 120e3, 210e3):
    i = int(np.argmin(np.abs(z - zz)))
    a1.text(zz, T["auj_ta"][i] + 1.6, _fr(T["auj_ta"][i], 1) + " %", color=AUJ, fontsize=6, ha="center")
    a1.text(zz, TA_N[i] - 4.2, _fr(TA_N[i], 1) + " %", color=PROP, fontsize=6, ha="center")
a1.set_title("Impôt payé, en % du revenu", fontsize=7.5, loc="left", color=ENCRE2)
a1.set_ylim(0, 52)
# (b) taux marginal : ce que l'on paie sur 100 € de plus
a2.plot(z, T["auj_tm"], color=AUJ, lw=1.4, drawstyle="steps-post", label="Aujourd'hui")
a2.plot(zg, naif_tm, color=NAIF, lw=1.4, drawstyle="steps-post", label="Fusion naïve")
a2.plot(z, TM_N, color=PROP, lw=2.2, label="Nouvel impôt")
au, fi = np.array(T["auj_tm"]), np.array(TM_N)
a2.fill_between(z, au, fi, where=(fi > au + 0.05) & (z <= XM), color=HAUSSE, alpha=0.25, lw=0, step=None)
a2.set_title("Prélèvement sur 100 € de plus", fontsize=7.5, loc="left", color=ENCRE2)
a2.set_ylim(0, 68)
k = int(np.argmin(np.abs(zg - 150e3)))
a2.text(150e3, naif_tm[k] + 2, _fr(naif_tm[k], 0) + " %", color=NAIF, fontsize=6.5, ha="center")
a2.text(232e3, 49.5, "48 %", color=PROP, fontsize=6.5, ha="center")
for ax in (a1, a2):
    for m_, lab_ in ((1, "Smic"), (3, "3 Smic")):
        ax.axvline(m_ * SZ, color="#bbbbbb", lw=0.6, ls=":", zorder=0)
        ax.text(m_ * SZ, ax.get_ylim()[1] * 0.94, lab_, fontsize=6, color=ENCRE2, ha="center", va="bottom")
    ax.set_xlim(0, XM)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: _fr(v / 1000) + " k€"))
    ax.yaxis.set_major_formatter(pctf)
    ax.tick_params(labelsize=6.5)
    axes(ax)
fig.text(0.5, 0.0, "Revenu annuel après cotisations sociales", fontsize=6.8, ha="center", color=ENCRE2)
h, l = a2.get_legend_handles_labels()
from matplotlib.patches import Patch  # noqa: E402
h.append(Patch(color=HAUSSE, alpha=0.25, lw=0))
l.append("Taux marginal supérieur à aujourd'hui")
fig.legend(h, l, loc="upper center", ncol=4, fontsize=6.5, bbox_to_anchor=(0.5, -0.04))
pn = FN["points"]
sauver(fig, "g2_taux_marginaux", SRC_OF,
       "Salarié vivant seul, sans enfant, sans niche ni frais réels. Fusion naïve : l'impôt sur le revenu actuel est gardé"
       " (abattement de 10 %, décote, quotient familial) et la recette de la CSG et de la CRDS est reportée sur son barème,"
       " à recette égale : " + _fr(100 * pn["parametre"], 1) + " points de plus sur chaque tranche imposée (taux de "
       + " / ".join(_fr(100 * t, 0) for t in pn["taux"][1:]) + " %). Zones orangées : le nouveau taux marginal, qui monte en"
       " ligne droite, dépasse les marches d'aujourd'hui juste avant chacune d'elles. " + FORF + CONV)

# ------------------------------------------------------------------ g3 : cas-types nets des niches (€ par mois, + = gain)
C = J["cas_types_nets"]
LIB = [("smic_hs", "Salarié au Smic avec heures sup."), ("milieu", "Salarié seul, 40 000 € brut"),
       ("garde_sans", "Biactifs 2 enfants, sans niche"), ("garde", "Les mêmes, enfants gardés"),
       ("ret_modeste", "Retraité, 14 000 €"), ("cadres", "Cadres 150 000 €, plusieurs niches")]
fig, ax = plt.subplots(figsize=(PLEINE, 2.2))
y = np.arange(len(LIB))[::-1]
for yy, (k, lab) in zip(y, LIB):
    gs, pn, net = -C[k]["gain_systeme_mois"], -C[k]["perte_niches_mois"], -C[k]["net_mois"]
    ax.barh(yy, gs, color=PROP if gs >= 0 else HAUSSE, height=0.6, zorder=2)
    ax.barh(yy, pn, left=gs if gs * pn > 0 else 0, color=NAIF if False else "#d9a77f", height=0.6, zorder=2)
    ax.plot(net, yy, "D", color="black", ms=3.6, zorder=3)
    ax.text(395, yy, ("+" if net > 0.5 else "−" if net < -0.5 else "") + _fr(abs(round(net))) + " €", va="center",
            ha="right", fontsize=7.2, color=ENCRE2, fontweight="bold")
ax.text(395, len(LIB) - 0.35, "Net", ha="right", fontsize=7, color=ENCRE2)
ax.axvline(0, color=ENCRE2, lw=0.7)
ax.set_yticks(y)
ax.set_yticklabels([l for _, l in LIB], fontsize=7.3)
ax.set_xlim(-430, 400)
ax.xaxis.set_major_formatter(eurf)
from matplotlib.patches import Patch  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
ax.legend(handles=[Patch(color=PROP, label="Nouveau système : baisse"), Patch(color=HAUSSE, label="Nouveau système : hausse"),
                   Patch(color="#d9a77f", label="Perte des niches"),
                   Line2D([], [], marker="D", color="black", lw=0, ms=3.6, label="Gain net (valeur affichée)")],
          fontsize=6.5, loc="lower center", bbox_to_anchor=(0.45, 1.0), ncol=4)
axes(ax, grille="x")
ax.spines["left"].set_visible(False)
ax.tick_params(axis="y", length=0)
sauver(fig, "g3_cas_types", "OpenFisca-France 176.1 (droit des revenus 2025, réductions et crédits compris, crédits"
       " restitués compris) ; calculs des auteurs (note8p/calculs/ircsg4_cas.py).",
       "Gain net pour le ménage, € par mois, réforme achevée (+ = il paie moins). Garde : 3 500 € par enfant ; aide à"
       " domicile 3 000 € (4 000 € pour la retraitée) ; cadres : dons 2 000 €, emploi à domicile 6 000 €, Pinel gardé"
       " jusqu'à son terme. Aujourd'hui, aucun frais réel déclaré ; demain, forfait de 500 € sur chaque salaire.")

# ------------------------------------------------------------------ g3b : gains selon le revenu (€ par mois)
Sal, Ret = V3["courbes"]["salarie"], V3["courbes"]["retraite"]
xs = np.array([r["z"] for r in Sal])
gs = np.array([r["auj"] - float(N.impot_z(S, O, [max(r["z"] - 500.0, 0.0)])[0]) for r in Sal]) / 12   # forfait de 500 €
pe = np.array([r["pension"] for r in Ret])
gr = np.array([r["auj"] - float(N.impot_z(S, O, [r["pension"]])[0]) for r in Ret]) / 12
fig, ax = plt.subplots(figsize=(PLEINE, 2.4))
ax.plot(xs, gs, color=PROP, lw=2.2, label="Salarié seul")
ax.plot(pe, gr, color=HAUSSE, lw=2.0, label="Retraité seul")
for zz in (SZ, 2 * SZ, 3 * SZ, 100e3):
    v = float(np.interp(zz, xs, gs))
    ax.text(zz, v + 12, ("+" if v > 0 else "−") + _fr(abs(round(v))), color=PROP, fontsize=6.5, ha="center")
for zz in (14e3, 30e3, 60e3):
    v = float(np.interp(zz, pe, gr))
    ax.text(zz, v - 22, ("+" if v > 0 else "−") + _fr(abs(round(v))), color=HAUSSE, fontsize=6.5, ha="center")
ax.axhline(0, color=ENCRE2, lw=0.6)
reperes(ax, 150e3, 230)
ax.set_xlim(5000, 150e3)
ax.set_ylim(-150, 320)
ax.xaxis.set_major_formatter(keur)
ax.yaxis.set_major_formatter(eurf)
ax.set_xlabel("Revenu annuel après cotisations (salaire net de cotisations, pension brute)", fontsize=7.5)
ax.set_ylabel("Gain, € par mois", fontsize=7)
ax.legend(loc="lower center", bbox_to_anchor=(0.55, 0.02), fontsize=7)
axes(ax)
sauver(fig, "g3b_gains_revenu", SRC_OF, "Hors niches : ni réduction, ni crédit, ni frais réels. Gain = baisse de l'impôt"
       " (IR, CEHR, CSG, CRDS aujourd'hui) ; négatif = hausse. Nouvel impôt : forfait de 500 € sur les salaires. " + CONV)

# ------------------------------------------------------------------ g11 : où vont les ressources
K = J["cascade_categories"]
CB = {c["etape"]: c["Md"] for c in J["cascade_brute"]}
ITEMS = [("Suppression des vraies niches", K["vraies_niches"], "src"),
         ("Pensions imposées comme les salaires", K["alignement_pensions"], "src"),
         ("Impôt individuel : fin du quotient conjugal", K["unite_fiscale"], "src"),
         ("Fin du quotient familial", CB["qf"], "src"),
         ("Assiette avant CSG (fin de la CSG déductible)", K["technique_csg_deductible"], "tec"),
         ("Fin du forfait de 10 % pour frais", K["technique_frais"], "tec"),
         ("Avantages non recensés supprimés (écart du modèle)", K.get("ecart_inexplique_retire", 0.0), "src"),
         ("Fuite de 10 % sur l'emploi à domicile [H]", K.get("fuite_emploi_domicile", 0.0), "use"),
         ("Apport des autres réformes (IS, foncier)", K["financement_externe"], "src"),
         ("Franchise de 6 000 € par enfant", K["quotient_familial_vers_franchise"] - CB["qf"], "use"),
         ("Minimum vieillesse sur la pension nette", K["aspa_nette"], "use"),
         ("Contribution sur les hauts revenus intégrée", K["cehr_absorbee"], "use"),
         ("Baisse des taux (nouveau barème)", K["bareme"], "use")]
fig, ax = plt.subplots(figsize=(PLEINE, 2.9))
y = np.arange(len(ITEMS))[::-1]
for yy, (lab, v, t) in zip(y, ITEMS):
    col = {"src": HAUSSE, "tec": "#d9a77f", "use": PROP}[t]
    ax.barh(yy, v, color=col, height=0.62, zorder=2)
    ax.text(v + (1.5 if v >= 0 else -1.5), yy, ("+" if v > 0 else "−") + _fr(abs(v), 1 if abs(v) < 10 else 0), va="center",
            ha="left" if v >= 0 else "right", fontsize=7, color=ENCRE2)
ax.axvline(0, color=ENCRE2, lw=0.7)
ax.set_yticks(y)
ax.set_yticklabels([i[0] for i in ITEMS], fontsize=7.3)
ax.set_xlim(-110, 40)
ax.set_xlabel("Md€ par an (niveau 2025, réforme achevée, avant réaction des comportements)", fontsize=7)
axes(ax, grille="x")
ax.spines["left"].set_visible(False)
ax.tick_params(axis="y", length=0)
sauver(fig, "g11_cascade", "calculs des auteurs (modèle de foyers calé sur l'IRCOM des revenus 2024 porté en 2025 ; CPO 2026 ;"
       " DGFiP Statistiques n° 41 ; Voies et moyens PLF 2026).",
       "Ocre : ressources ; ocre clair : ajustements techniques de la fusion ; bleu : emplois. Le solde est nul : la fusion est à recette constante. Décomposition séquentielle, avant réaction des comportements (l'ordre change la taille de chaque ligne, pas le total). Vraies niches : coût des"
       " réductions, crédits et exonérations supprimés (dont 3,3 Md€ de revenus aujourd'hui exonérés, comme l'épargne"
       " salariale) ; les avantages gardés (engagements Pinel, revenus de source étrangère, invalidité, dépendance) et"
       " ne sont pas comptés ; l'écart inexpliqué du modèle est compté à part (décision du 17/12/2026), de même que la fuite"
       " de 10 % sur l'emploi à domicile (hypothèse des auteurs, sans source). Forfait : frais réels gardés, en hausse.")
print("figures écrites")
