"""Foncier, scénario central (parametres.json : taux sur le sol et part des droits de mutation supprimée ; depuis le
19/12/2026, 0,25 % et la moitié des droits), trois calendriers de déploiement. Vérifications, sensibilités, tableaux 7 et 9, figures g18 à g21.

Lancer depuis fiscalite/ après foncier3_calculs.py et bouclage4.py :
  python3 note8p/calculs/foncier6_calendriers.py  -> sorties/foncier6.json, foncier6.md, tableaux/tab7.tex, tab9.tex,
                                                     figures/g18_rendement_taux, g19_devalorisation,
                                                     g20_foncier_calendriers, g21_solde_calendriers

Formule [S] : un terrain vaut la valeur actuelle de ses loyers, S = R/r. Une taxe annuelle t sur sa valeur réduit le
revenu net à R − t·S', d'où S' = R/(r + t) = S·r/(r + t) et une recette T = t·S' = S·r·t/(r + t).
Calendriers [C] : A, trois paliers égaux 2028-2030 ; B, un dixième du taux final et de la baisse des droits par an ;
C, un vingtième par an. Recette annuelle = règle de trois sur la recette finale (foncier3.trajectoire) ; on vérifie ici l'écart
avec une capitalisation anticipée, année par année, d'un barème connu à l'avance :
  S_a·(1 + r + t_a) = R + S_(a+1)   (on touche le loyer, on paie la taxe de l'année, on revend au prix de l'an suivant).
Statuts : [E] empirique publié, [S] simulation, [H] hypothèse, [C] choix de politique.
"""
import contextlib
import io
import json
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent
N8 = ICI.parent
OUT, TAB = N8 / "sorties", N8 / "tableaux"
sys.path[:0] = [str(N8), str(ICI), str(N8.parent / "foncier")]
_GARDE = {f: f.read_bytes() for f in OUT.glob("foncier.*") if f.is_file()}
with contextlib.redirect_stdout(io.StringIO()):
    import foncier_calculs as fc  # noqa: E402
for _f, _b in _GARDE.items():      # l'import réécrit foncier.json (bruit d'arrondi) : on rétablit
    _f.write_bytes(_b)
from charte import AUJ, NAIF, PROP, HAUSSE, ENCRE, ENCRE2, PLEINE, DEMI, plt, axes, sauver, _fr  # noqa: E402

P = json.loads((N8 / "parametres.json").read_text(encoding="utf-8"))
F3 = json.loads((OUT / "foncier3.json").read_text(encoding="utf-8"))
B4 = json.loads((OUT / "bouclage4.json").read_text(encoding="utf-8"))
PF = P["foncier"]
S0, R_, TF = fc.SOL_TOT, 0.03, PF["taux_sol_national"]
import dmto_cycle  # noqa: E402
_CC = dmto_cycle.coefficient(fc.RAP_PERM)[0]          # moyenne de cycle des droits (17/12/2026) ; 1 = ventes de 2025
PART = PF.get("part_dmto_supprimee", 1.0)              # part des droits de mutation supprimée (0,5 depuis le 19/12)
D_FR, D_LOG = fc.D_FR * _CC * PART, fc.D_LOG_FR * _CC * PART
TXT_T = f"{100 * TF:.2f}".rstrip("0").rstrip(".").replace(".", ",")        # « 0,25 »
TXT_D = "droits de mutation supprimés" if PART == 1 else f"droits de mutation réduits de {100 * PART:.0f} %"
CAL = PF["calendriers"]
ANS = [str(a) for a in range(2027, 2051)]
rec = lambda t, S=S0, r=R_: S * r * t / (r + t)   # noqa: E731
L = []          # foncier6.md
J = {}


def fr(x, d=1, signe=False):
    s = f"{x:+.{d}f}" if signe else f"{x:.{d}f}"
    return s.replace(".", ",").replace("-", "−")


# ------------------------------------------------------------------ 1. vérification des chiffres de l'auteur
E = rec(TF)
traj = F3["calendriers"]["A"]
ded_terme = -traj["2040"]["deductibilite_is_ir"]
net_perm = E - D_FR - ded_terme                       # report de paiement : coût nul en régime permanent (Md€ de 2025)
J["verification"] = dict(S=S0, r=R_, t=TF, recette_brute=E, recette_statique=TF * S0, valeur_sol_apres=S0 * R_ / (R_ + TF),
                         baisse_valeur_sol_pct=100 * TF / (R_ + TF), dmto=D_FR, deductibilite=ded_terme,
                         net_regime_permanent=net_perm, net_2040=traj["2040"]["net"],
                         report_2040=traj["2040"]["report_paiement"])
L += [f"# Foncier : taxe de {TXT_T} % sur le sol, {TXT_D}, trois calendriers", "",
      "## 1. Vérification", "",
      f"- Recette brute : {S0:.0f} × 0,03 × {fr(TF, 4)} / {fr(R_ + TF, 4)} = **{fr(E, 2)} Md€** (sans capitalisation : {fr(TF*S0, 1)}).",
      f"- Valeur du sol après capitalisation : {S0:.0f} × 0,03/{fr(R_ + TF, 4)} = {S0*R_/(R_+TF):.0f} Md€ (−{fr(100*TF/(R_+TF))} %).",
      f"- Droits de mutation en moins ({100 * PART:.0f} % des droits) : −{fr(D_FR, 2)} Md€ (taux permanent, moyenne de cycle ; {fr(fc.D_FR * PART, 2)} aux ventes de 2025 ; logements {fr(D_LOG, 1)}).",
      f"- Déductibilité (IS, revenus fonciers) : −{fr(ded_terme, 2)} Md€.",
      f"- Net en régime permanent : {fr(net_perm, 2)} Md€ ; en 2040, {fr(traj['2040']['net'], 2)} Md€ parce que le stock de"
      f" taxe reportée par les propriétaires modestes se remplit encore ({fr(traj['2040']['report_paiement'], 2)} Md€).", ""]

# ------------------------------------------------------------------ 2. sensibilité de la recette brute
D_ann = D_FR
sens = {
    "central": E,
    "droits capitalisés à moitié (κ = 0,5)": TF * (R_ * S0 + 0.5 * D_ann) / (R_ + TF),
    "droits capitalisés entièrement (κ = 1)": TF * (R_ * S0 + D_ann) / (R_ + TF),
    "déductibilité capitalisée": None,
    "taux de capitalisation 2,5 %": rec(TF, r=0.025),
    "taux de capitalisation 4 %": rec(TF, r=0.04),
    "valeur du sol −10 %": rec(TF, S=0.9 * S0),
    "valeur du sol +10 %": rec(TF, S=1.1 * S0),
}
part_ded = ded_terme / E                               # part de la taxe compensée par la déduction (en moyenne)
sens["déductibilité capitalisée"] = TF * R_ * S0 / (R_ + (1 - part_ded) * TF)
J["sensibilite_recette_brute"] = sens
J["communal"] = ("transfert de la taxe communale du bâti vers le sol à recette inchangée : nul en moyenne sur la"
                 " valeur du sol (convention résiduelle : le bâti reste à son coût de remplacement, toute taxe sur"
                 " l'immobilier pèse déjà sur le sol) ; il redistribue entre biens")
L += ["## 2. Sensibilité de la recette brute (Md€)", "", "| Hypothèse | Recette | Écart |", "|---|---|---|"]
L += [f"| {k} | {fr(v, 1)} | {fr(v - E, 1, True)} |" for k, v in sens.items()]
L += ["", "Taxe communale à double taux : " + J["communal"] + ".", ""]

# ------------------------------------------------------------------ 3. capitalisation progressive
cap = {}
for k, n in CAL.items():
    t = {a: TF * min(max(a - 2027, 0), n) / n for a in range(2027, 2121)}
    Rl = R_ * S0
    S = {2120: Rl / (R_ + TF)}
    for a in range(2119, 2026, -1):
        S[a] = (Rl + S[a + 1]) / (1 + R_ + t[a])
    prev = {a: t[a] * S[a] for a in range(2028, 2051)}
    trois = {a: t[a] * Rl / (R_ + TF) for a in range(2028, 2051)}
    myope = {a: t[a] * Rl / (R_ + t[a]) for a in range(2028, 2051)}
    ecart = max(prev[a] - trois[a] for a in prev)
    cap[k] = dict(baisse_annonce_pct=100 * (1 - S[2027] / S0), baisse_finale_pct=100 * TF / (R_ + TF),
                  part_immediate=(1 - S[2027] / S0) / (TF / (R_ + TF)),
                  ecart_max_Md=ecart, ecart_max_pct=max(100 * (prev[a] / trois[a] - 1) for a in prev if trois[a] > 0),
                  anticipee={str(a): prev[a] for a in prev}, regle_de_trois={str(a): trois[a] for a in prev},
                  sans_anticipation={str(a): myope[a] for a in prev})
J["capitalisation_progressive"] = cap
L += ["## 3. Capitalisation progressive (marché qui anticipe un barème connu)", "",
      "| Calendrier | Baisse du sol à l'annonce | Baisse finale | Part capitalisée tout de suite | Écart max. avec la règle de trois |",
      "|---|---|---|---|---|"]
L += [f"| {k} | −{fr(v['baisse_annonce_pct'])} % | −{fr(v['baisse_finale_pct'])} % | {100*v['part_immediate']:.0f} % |"
      f" {fr(v['ecart_max_Md'], 2)} Md€ ({fr(v['ecart_max_pct'])} %) |" for k, v in cap.items()]
L += ["", "La règle de trois (recette = taux de l'année × assiette finale) sous-estime légèrement la recette : c'est une"
      " borne basse. Même étalée sur 20 ans, la hausse se capitalise aux trois quarts dès l'annonce.", ""]

# ------------------------------------------------------------------ 4. dévalorisation selon la part du terrain
L_, W_ = fc.L, fc.W
o = L_.lam.sort_values()
cw = W_[o.index].cumsum() / W_.sum()
lam_q = {q: float(o[cw >= q].iloc[0]) for q in (0.1, 0.5, 0.9)}
val_men = float(fc.SOL_BATI["S14"] + fc.BATI["S14"])
delta = D_LOG / val_men                                # droits payés chaque année / valeur des logements des ménages
lam_moy = float(fc.SOL_BATI["S14"] / val_men)
J["devalorisation"] = dict(perte_par_point_de_terrain=TF / (R_ + TF), gain_droits_capitalises=delta / (R_ + TF),
                           delta_droits=delta, lambda_quantiles=lam_q, lambda_moyen_valeur=lam_moy,
                           perte_moyenne_k0=100 * lam_moy * TF / (R_ + TF),
                           perte_moyenne_k1=100 * (lam_moy * TF / (R_ + TF) - delta / (R_ + TF)))
L += ["## 4. Dévalorisation d'un logement selon la part du terrain λ", "",
      f"ΔV/V = −λ·t/(r+t) = −{fr(100*TF/(R_+TF))} % × λ ; si la suppression des droits se capitalise entièrement,"
      f" +δ/(r+t) = +{fr(100*delta/(R_+TF))} % (δ = droits des logements / valeur des logements des ménages ="
      f" {fr(100*delta, 3)} % par an). λ : P10 {lam_q[0.1]:.2f}, médiane {lam_q[0.5]:.2f}, P90 {lam_q[0.9]:.2f} ;"
      f" moyenne pondérée par la valeur {lam_moy:.2f} (perte moyenne {fr(J['devalorisation']['perte_moyenne_k0'])} %,"
      f" {fr(J['devalorisation']['perte_moyenne_k1'])} % si les droits se capitalisent).", ""]

# ------------------------------------------------------------------ 5. trois calendriers : tableaux
C = B4["calendriers"]
SEL = ["2028", "2030", "2032", "2035", "2040", "2045", "2050"]
J["calendriers"] = {}
for k in CAL:
    tr, an = F3["calendriers"][k], C[k]["annuel"]
    J["calendriers"][k] = {a: dict(taxe=tr[a]["taxe_fonciere_nouvelle"], dmto=tr[a]["dmto"],
                                   deductibilite_report=tr[a]["deductibilite_is_ir"] + tr[a]["report_paiement"],
                                   calendrier_ventes=tr[a]["calendrier_ventes"], foncier_net=tr[a]["net"],
                                   solde_ensemble=an[a]["solde"], cumul=C[k]["cumul"][a]) for a in ANS}
NOMS = {"A": "A, rapide (2028-2030)", "B": "B, progressif (2028-2037)", "C": "C, très progressif (2028-2047)"}
lig = []
for k in CAL:
    v = J["calendriers"][k]
    lig.append(r"\multicolumn{" + str(len(SEL) + 1) + r"}{@{}l}{\textbf{Calendrier " + NOMS[k] + r"}} \\")
    for lab, cle in (("\\quad Taxe nationale sur le sol", "taxe"), ("\\quad Suppression des droits de mutation", "dmto"),
                     ("\\quad Déductibilité et report de paiement", "deductibilite_report"),
                     ("\\quad \\textbf{Réforme foncière, solde net}", "foncier_net"),
                     ("\\quad \\textbf{Ensemble des quatre mesures}", "solde_ensemble")):
        gras = "textbf" in lab
        cel = [fr(v[a][cle] + (v[a]["calendrier_ventes"] if cle == "deductibilite_report" else 0.0), 1, True) for a in SEL]
        lig.append(lab + " & " + " & ".join(("\\textbf{" + c + "}") if gras else c for c in cel) + r" \\")
lig = [x.replace("−", "$-$") for x in lig]
src7 = ("Source : calculs des auteurs (valeurs DVF, comptes de patrimoine de l'Insee, droits de 2025 au taux permanent)."
        f" Années d'encaissement, Md€ de 2025. Taxe de {TXT_T}~\\% de la valeur du sol, {TXT_D}, au même"
        " rythme : A, trois paliers égaux de 2028 à 2030 ; B, un dixième du taux final et de la baisse des droits chaque"
        " année ; C, un vingtième. Recette de l'année : taux de l'année appliqué à la valeur du sol une fois la taxe"
        " entièrement capitalisée (borne basse). La ligne déductibilité comprend le calendrier des ventes autour de chaque"
        " baisse de droits. Ensemble : nouvel impôt sur le revenu, foncier, impôt sur les sociétés (déduction de 50~\\%)"
        " et prélèvement forfaitaire unique à 30~\\% ; après 2040, ces trois derniers sont prolongés à leur niveau de 2040.")
(TAB / "tab7.tex").write_text(
    "\\begin{table}[!htbp]\\small\\setlength{\\tabcolsep}{4pt}\n"
    "\\caption{Réforme foncière et solde de l'ensemble selon le calendrier de déploiement (Md€ de 2025)}\\label{tab:t7}\n"
    "\\begin{tabularx}{\\linewidth}{@{}X" + "r" * len(SEL) + "@{}}\n\\toprule\n\\textbf{Composante} & "
    + " & ".join("\\textbf{" + a + "}" for a in SEL) + " \\\\\n\\midrule\n" + "\n".join(lig)
    + "\n\\bottomrule\n\\end{tabularx}\n\\par\\vspace{2pt}{\\raggedright\\scriptsize\\color{gris}" + src7
    + "\\par}\n\\end{table}\n", encoding="utf-8")

# Tableau 9 : finançabilité
lig9 = []
J["financabilite"] = {}
for k in CAL:
    c = C[k]
    cum = c["cumul"]
    retour = next((a for a in ANS if int(a) > int(c["annee_besoin_max"]) and cum[a] >= 0), None)
    J["financabilite"][k] = dict(deficit_annuel_max=c["deficit_annuel_max"], annee_deficit_max=c["annee_deficit_max"],
                                 besoin_max=c["besoin_financement_cumule_max"], annee_besoin_max=c["annee_besoin_max"],
                                 annees_deficit=c["annees_deficit"], retour_cumul_positif=retour,
                                 solde_2032=c["annuel"]["2032"]["solde"], solde_2040=c["annuel"]["2040"]["solde"],
                                 solde_2050=c["annuel"]["2050"]["solde"], cumul_2028_2050=c["cumul_2028_2050"])
    f9 = J["financabilite"][k]
    lig9.append(f"{NOMS[k]} & {fr(f9['deficit_annuel_max'], 1, True)} ({f9['annee_deficit_max']}) & "
                f"{fr(f9['besoin_max'], 1, True)} ({f9['annee_besoin_max']}) & {retour or '—'} & "
                f"{fr(f9['solde_2032'], 1, True)} & {fr(f9['solde_2040'], 1, True)} & {fr(f9['cumul_2028_2050'], 0, True)} \\\\")
lig9 = [x.replace("−", "$-$") for x in lig9]
(TAB / "tab9.tex").write_text(
    "\\begin{table}[!htbp]\\small\\setlength{\\tabcolsep}{4pt}\n"
    "\\caption{Solde de l'ensemble de la réforme selon le calendrier foncier (Md€ de 2025)}\\label{tab:t9}\n"
    "\\begin{tabularx}{\\linewidth}{@{}Xrrcrrr@{}}\n\\toprule\n\\textbf{Calendrier} & \\textbf{Déficit}"
    " & \\textbf{Besoin cumulé} & \\textbf{Cumul} & \\multicolumn{2}{c}{\\textbf{Solde}} & \\textbf{Cumul} \\\\\n"
    " & \\textbf{maximal} & \\textbf{maximal} & \\textbf{positif en} & \\textbf{2032} & \\textbf{2040}"
    " & \\textbf{2028-2050} \\\\\n\\midrule\n" + "\n".join(lig9)
    + "\n\\bottomrule\n\\end{tabularx}\n\\par\\vspace{2pt}{\\raggedright\\scriptsize\\color{gris}Source : calculs des"
    " auteurs. Solde de l'ensemble des quatre mesures, niches supprimées le 18/12 comprises, années d'encaissement,"
    " cumul depuis 2027. Le seul déficit, en 2027, vient des acheteurs qui reportent leurs achats à la baisse des droits"
    " de 2028 ; il est d'autant plus faible que la baisse est étalée. Ensuite, le coût de transition de l'impôt sur les"
    " sociétés (déduction immédiate) est couvert chaque année, d'autant moins largement que la réforme foncière est"
    " étalée.\\par}\n\\end{table}\n", encoding="utf-8")

L += ["## 5. Trois calendriers (Md€ de 2025)", ""]
for k in CAL:
    v = J["calendriers"][k]
    L += [f"### Calendrier {NOMS[k]}", "", "| Année | " + " | ".join(SEL) + " |", "|---" * (len(SEL) + 1) + "|"]
    for lab, cle in (("Taxe sur le sol", "taxe"), ("Droits de mutation", "dmto"), ("Déductibilité + report",
                     "deductibilite_report"), ("Calendrier des ventes", "calendrier_ventes"), ("Foncier net", "foncier_net"),
                     ("Solde de l'ensemble", "solde_ensemble"), ("Solde cumulé", "cumul")):
        L.append(f"| {lab} | " + " | ".join(fr(v[a][cle], 1, True) for a in SEL) + " |")
    f9 = J["financabilite"][k]
    L += ["", f"Déficit annuel maximal {fr(f9['deficit_annuel_max'], 2, True)} ({f9['annee_deficit_max']}) ; besoin de"
          f" financement cumulé maximal {fr(f9['besoin_max'], 2, True)} ({f9['annee_besoin_max']}) ; cumul de nouveau"
          f" positif en {f9['retour_cumul_positif']} ; années en déficit : {', '.join(f9['annees_deficit']) or 'aucune'}.", ""]

# ------------------------------------------------------------------ 6. figures
COUL = {"A": PROP, "B": NAIF, "C": HAUSSE}
LAB = {"A": "A : rapide (3 ans)", "B": "B : progressif (10 ans)", "C": "C : très progressif (20 ans)"}

# g18 : rendement selon le taux
tt = np.linspace(0, 0.015, 151)
fig, ax = plt.subplots(figsize=(DEMI, 2.4))
ax.plot(100 * tt, tt * S0, color=NAIF, lw=1.6, ls="--", label="Sans capitalisation (valeur du sol inchangée)")
ax.plot(100 * tt, rec(tt), color=PROP, lw=1.9, label="Avec capitalisation : $S\\,rt/(r+t)$")
ax.plot([100 * TF], [E], "o", color=PROP, ms=5, zorder=3)
ax.plot([100 * TF], [TF * S0], "o", color=NAIF, ms=4, zorder=3)
ax.annotate(f"{TXT_T} % : {_fr(E, 1)} Md€", (100 * TF, E), xytext=(0.62, 20), fontsize=6.8, color=PROP,
            arrowprops=dict(arrowstyle="-", color=PROP, lw=0.6))
ax.annotate(f"{_fr(TF * S0, 1)} Md€", (100 * TF, TF * S0), xytext=(0.2, 40), fontsize=6.8, color=ENCRE2,
            arrowprops=dict(arrowstyle="-", color=ENCRE2, lw=0.6))
ax.set_xlim(0, 1.5)
ax.set_ylim(0, 100)
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: _fr(v, 2 if v % 0.5 else 1) + " %"))
ax.set_xlabel("Taux de la taxe nationale sur la valeur du sol", fontsize=7.2)
ax.set_ylabel("Recette brute, Md€ par an", fontsize=7.2)
ax.legend(fontsize=6.5, loc="upper left")
axes(ax)
sauver(fig, "g18_rendement_taux", "calculs des auteurs (note8p/calculs/foncier6_calendriers.py) ; comptes de"
       " patrimoine de l'Insee (valeur du sol des secteurs privés fin 2025, 6 656 Md€).",
       "Avec capitalisation : la taxe fait baisser la valeur du sol de t/(r+t), avec un taux de capitalisation r de 3 %,"
       " et la recette est assise sur la valeur réduite. Recette brute, avant suppression des droits de mutation et"
       " déductibilité.")

# g19 : dévalorisation selon la part du terrain
lam = np.linspace(0, 1, 101)
k0 = -100 * lam * TF / (R_ + TF)
k1 = k0 + 100 * delta / (R_ + TF)
fig, ax = plt.subplots(figsize=(DEMI, 2.4))
ax.plot(100 * lam, k0, color=PROP, lw=1.9, label="Droits supprimés sans effet sur les prix")
ax.plot(100 * lam, k1, color=NAIF, lw=1.6, ls="--", label="Suppression des droits entièrement capitalisée")
ax.axhline(0, color=ENCRE2, lw=0.6)
for q, txt in ((0.1, "P10"), (0.5, "médiane"), (0.9, "P90")):
    x = 100 * lam_q[q]
    ax.axvline(x, color=AUJ, lw=0.6, ls=":")
    ax.text(x, 3.2, txt, ha="center", fontsize=6.3, color=ENCRE2)
ax.set_xlim(0, 100)
ax.set_ylim(-16, 5)
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: _fr(v) + " %"))
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: _fr(v) + " %"))
ax.set_xlabel("Part du terrain dans la valeur du logement", fontsize=7.2)
ax.set_ylabel("Variation de la valeur du logement", fontsize=7.2)
ax.legend(fontsize=6.4, loc="lower left")
axes(ax)
sauver(fig, "g19_devalorisation", "calculs des auteurs (note8p/calculs/foncier6_calendriers.py) ; part du terrain par"
       " logement : modèle de logements de la note (valeurs DVF).",
       f"Taxe nationale de {TXT_T} % sur le sol ; la construction garde sa valeur (coût de remplacement), toute la baisse porte"
       f" sur le terrain : −{_fr(100 * TF / (R_ + TF), 1)} % de sa valeur. Pointillés verticaux : part du terrain du"
       f" logement P10, médian et P90. Ligne en tirets : si l'acheteur paie d'autant plus cher que les droits disparaissent"
       f" (droits payés chaque année : {_fr(100 * delta, 2)} % de la valeur des logements). La refonte de la taxe"
       " communale, à recette inchangée, déplace en plus l'impôt des logements où le bâti pèse lourd vers ceux où le"
       " terrain pèse lourd ; elle n'est pas représentée.")

# g20 et g21 : trois calendriers
xa = [int(a) for a in ANS]
for nom, cle, ylab, note in (
        ("g20_foncier_calendriers", "foncier_net", "Solde net de la réforme foncière, Md€",
         f"Taxe de {TXT_T} % sur le sol moins {TXT_D}, déductibilité, report de paiement et calendrier des"
         " ventes. Md€ de 2025, années d'encaissement."),
        ("g21_solde_calendriers", "solde_ensemble", "Solde de l'ensemble de la réforme, Md€",
         "Nouvel impôt sur le revenu (neutre), réforme foncière, impôt sur les sociétés (déduction immédiate de 50 %),"
         " prélèvement forfaitaire unique ramené à 30 %. Md€ de 2025, années d'encaissement ; après 2040, impôt sur"
         " les sociétés et prélèvement forfaitaire prolongés à leur niveau de 2040.")):
    fig, ax = plt.subplots(figsize=(PLEINE, 2.6))
    for k in CAL:
        ax.plot(xa, [J["calendriers"][k][a][cle] for a in ANS], color=COUL[k], lw=1.8, label=LAB[k])
    ax.axhline(0, color=ENCRE, lw=0.9)
    if cle == "solde_ensemble":
        ax.text(2049.5, 0.3, "équilibre", ha="right", fontsize=6.4, color=ENCRE)
    ax.set_xlim(2027, 2050)
    ax.set_ylim(-5 if cle == "solde_ensemble" else -1.5, 11)
    ax.set_xticks([2027, 2030, 2035, 2040, 2045, 2050])
    ax.set_ylabel(ylab, fontsize=7)
    ax.legend(fontsize=7, loc="lower right")
    axes(ax)
    sauver(fig, nom, "calculs des auteurs (note8p/calculs/foncier3_calculs.py, bouclage4.py, foncier6_calendriers.py).",
           note)

# ------------------------------------------------------------------ sorties
(OUT / "foncier6.json").write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "foncier6.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
