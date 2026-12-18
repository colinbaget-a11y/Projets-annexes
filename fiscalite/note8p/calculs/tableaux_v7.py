"""Tableaux de la note (v7, format de la partie III) : écrits en LaTeX dans tableaux/, à partir des seules sorties JSON.
Tableau 1 : recettes 2025 (Insee 3.217), après réforme (régime de croisière), solde 2032 et en régime de croisière.
Tableaux 2 à 5 : composantes de chaque mesure, avec leur statut (OBS, DED, CAL, HYP). Md€ de 2025.
"""
import json
import re
from pathlib import Path

D = Path(__file__).resolve().parent.parent
S, T = D / "sorties", D / "tableaux"
T.mkdir(exist_ok=True)
L = lambda n: json.loads((S / n).read_text(encoding="utf-8"))  # noqa: E731
P = json.loads((D / "parametres.json").read_text(encoding="utf-8"))
I = L("insee_t3217_2025.json")
B = L("bouclage4.json")["annuel"]
BI = L("bilan_v5.json")
IS4 = L("is4.json")["annuel_caisse"]
IS5 = L("is5.json")["100" if P.get("deduction_taux_final", 1.0) >= 1.0 else "50"]["composantes"]
NP, FP = L("is3.json")["niches_paquet"], P["doublons_partie3"]["facteurs_prudents"]
PART = sum(FP[k] * NP[k]["montant_2026"] for k in P["doublons_partie3"]["niches_is_conservees"]) / sum(FP[k] * NP[k]["montant_2026"] for k in FP)
PO = L("pfu_options.json")
CR = "2040"                                   # régime de croisière : transition de la déduction immédiate achevée
G = P["croissance_nominale"]


def f(v, signe=False, d=1):
    if v is None:
        return ""
    r = round(v, d)
    if r == 0:
        r = 0.0
    s = f"{abs(r):.{d}f}".replace(".", ",")
    if signe:
        return ("+" if r > 0 else ("$-$" if r < 0 else "")) + s
    return ("$-$" if r < 0 else "") + s


def is_lignes(an):
    c = IS5                                   # calendrier 2028 (is5.json, Md€ de 2025)
    return {"taux_reduit": c["taux_reduit"][an], "culture": c["culture"][an], "deduction": c["deduction"][an],
            "pertes": B[an]["is_revalorisation_deficits"],
            "cir": B[an]["cir_tiers_restant"], "outre_mer": B[an]["is_outre_mer"]}      # niches supprimées en plus le 18/12/2026


IS32, ISC = is_lignes("2032"), is_lignes(CR)
assert abs(sum(IS32.values()) - (B["2032"]["is_net_prudent"] + B["2032"]["is_revalorisation_deficits"]
                                 + B["2032"]["cir_tiers_restant"] + B["2032"]["is_outre_mer"])) < 0.01
fon = lambda an: {"sol": B[an]["foncier_taxe_sol"], "dmto": B[an]["foncier_dmto"], "autres": B[an]["foncier_autres"]}  # noqa: E731
F32, FC = fon("2032"), fon(CR)

ir, csg, crds = I["irpp_avant_credits"] + I["irpp_credits_imputes"] + I["irpp_credits_restitues"], I["csg"], I["crds"]
tf, dm = I["taxe_fonciere"], I["dmto_collectivites"]
is_ = I["is_avant_credits"] + I["is_credits_imputes"] + I["is_credits_restitues"]
F3J = L("foncier3.json")
dm_perm = F3J["dmto_total"]                     # droits au taux permanent (hors majoration temporaire de 2025-2028)
apres = {"ir": ir + csg + crds, "tf": tf, "sol": FC["sol"], "dm": dm_perm + FC["dmto"], "is": is_ + sum(ISC.values()) - ISC["pertes"] + ISC["pertes"]}
EP = lambda an: {"pfu": B[an]["pfu_30"], "av": B[an]["assurance_vie"], "livrets": B[an]["livrets_epargne_logement"]}  # noqa: E731
E32, EC = EP("2032"), EP(CR)
s32 = {"ir": B["2032"]["heures_sup_cotisations"], "fon": sum(F32.values()), "is": sum(IS32.values()), "pfu": sum(E32.values())}
scr = {"ir": B[CR]["heures_sup_cotisations"], "fon": sum(FC.values()), "is": sum(ISC.values()), "pfu": sum(EC.values())}
assert abs(sum(s32.values()) - B["2032"]["solde"]) < 0.01 and abs(sum(scr.values()) - B[CR]["solde"]) < 0.01
rec_tot = ir + csg + crds + tf + dm + is_
apr_tot = apres["ir"] + apres["tf"] + apres["sol"] + apres["dm"] + apres["is"]

R = []
R.append(r"\textbf{1. Nouvel impôt sur le revenu} & \textbf{" + f(ir + csg + crds) + "} & \\textbf{" + f(apres["ir"]) + "} & \\textbf{" + f(s32["ir"], 1) + "} & \\textbf{" + f(scr["ir"], 1) + r"} \\")
# Scission (audit du 16/12/2026) : seule la part assise sur les revenus imposés au barème est remplacée par le nouvel
# impôt ; le reste (revenus financiers, revenus absents des déclarations, contributions sur les hauts revenus) est maintenu.
_RP = L("ircsg6_rapprochement.json")
fus = 228.7   # recettes constatées que le nouvel impôt remplace : IR net 82,1 + CSG 138,9 + CRDS 7,7 (ir_simple.py)
R.append(r"\quad Impôt sur le revenu, net des crédits d'impôt & " + f(ir) + r" & & & \\")
R.append(r"\quad CSG & " + f(csg) + r" & & & \\")
R.append(r"\quad CRDS & " + f(crds) + r" & & & \\")
R.append(r"\quad dont remplacés par le nouvel impôt (revenus imposés au barème) & " + f(fus) + " & " + f(fus) + r" & & \\")
R.append(r"\quad dont maintenus (revenus financiers, revenus hors déclarations) & " + f(ir + csg + crds - fus) + " & " + f(ir + csg + crds - fus) + r" & & \\")
R.append(r"\quad Fin de l'exonération de cotisations salariales des heures supplémentaires (nette) & & & " + f(s32["ir"], 1) + " & " + f(scr["ir"], 1) + r" \\")
R.append(r"\textbf{2. Fiscalité foncière} & \textbf{" + f(tf + dm) + "} & \\textbf{" + f(apres["tf"] + apres["sol"] + apres["dm"]) + "} & \\textbf{" + f(s32["fon"], 1) + "} & \\textbf{" + f(scr["fon"], 1) + r"} \\")
R.append(r"\quad Taxe foncière communale (sol et bâti) & " + f(tf) + " & " + f(apres["tf"]) + r" & 0,0 & 0,0 \\")
R.append(r"\quad Taxe nationale sur la valeur du sol & 0,0 & " + f(apres["sol"]) + " & " + f(F32["sol"], 1) + " & " + f(FC["sol"], 1) + r" \\")
R.append(r"\quad Droits de mutation à titre onéreux & " + f(dm) + " & " + f(apres["dm"]) + " & " + f(F32["dmto"], 1) + " & " + f(FC["dmto"], 1) + r" \\")
R.append(r"\quad Déductibilité de la taxe sur le sol, report de paiement & & & " + f(F32["autres"], 1) + " & " + f(FC["autres"], 1) + r" \\")
R.append(r"\textbf{3. Impôt sur les sociétés} & \textbf{" + f(is_) + "} & \\textbf{" + f(apres["is"]) + "} & \\textbf{" + f(s32["is"], 1) + "} & \\textbf{" + f(scr["is"], 1) + r"} \\")
R.append(r"\textbf{4. Épargne} & & & \textbf{" + f(s32["pfu"], 1) + "} & \\textbf{" + f(scr["pfu"], 1) + r"} \\")
R.append(r"\quad Prélèvement forfaitaire unique ramené de 31,4 à 30~\% & & & " + f(E32["pfu"], 1) + " & " + f(EC["pfu"], 1) + r" \\")
R.append(r"\quad Fin des avantages de l'assurance-vie & & & " + f(E32["av"], 1) + " & " + f(EC["av"], 1) + r" \\")
R.append(r"\quad Fin des exonérations des livrets réglementés (hors livret d'épargne populaire) et de l'épargne logement & & & " + f(E32["livrets"], 1) + " & " + f(EC["livrets"], 1) + r" \\")
R.append(r"\midrule \textbf{Total} & \textbf{" + f(rec_tot) + "} & \\textbf{" + f(apr_tot) + "} & \\textbf{" + f(sum(s32.values()), 1) + "} & \\textbf{" + f(sum(scr.values()), 1) + r"} \\")


def table(nom, titre, entete, cols, lignes, source, label):
    txt = (r"\begin{table}[!htbp]\small\setlength{\tabcolsep}{4pt}" "\n"
           r"\caption{" + titre + r"}\label{" + label + "}\n"
           r"\begin{tabularx}{\linewidth}{@{}" + cols + "@{}}\n\\toprule\n" + entete + r" \\" "\n\\midrule\n"
           + "\n".join(re.sub(r"(?<!\\)\s?%", r"~\\%", x) for x in lignes) + "\n\\bottomrule\n\\end{tabularx}\n"
           r"\par\vspace{2pt}{\raggedright\scriptsize\color{gris}" + re.sub(r"(?<!\\)\s?%", r"~\\%", source) + r"\par}" "\n\\end{table}\n")
    (T / f"{nom}.tex").write_text(txt, encoding="utf-8")


table("tab1", "Recettes des impôts concernés et solde public (Md€ de 2025)",
      r"\textbf{Mesure et impôts concernés} & \textbf{Recettes 2025} & \textbf{Après réforme} & \textbf{Solde 2032} & \textbf{Solde à terme}",
      "Xrrrr", R,
      "Source : Insee, comptes nationaux 2025, tableau 3.217 (recettes 2025) ; calculs des auteurs. Après réforme et solde"
      " à terme : régime de croisière, une fois achevée la transition vers la déduction immédiate des investissements"
      f" (recettes de {CR} rapportées à l'économie de 2025). Les droits de mutation de 2025 comprennent la hausse"
      " temporaire autorisée jusqu'en 2028 ; le solde est calculé par rapport au taux permanent (16,1 Md€). L'effet sur"
      " les prélèvements obligatoires est égal au solde public. Prélèvement forfaitaire unique : annulation de la hausse de"
      " 1,4 point de CSG sur les revenus du capital de 2026 (rendement prévu de 1,2 à 1,3 Md€, CCSS et Sénat) ; ses recettes ne"
      " sont pas isolées dans les comptes nationaux. Niches supprimées en plus (heures supplémentaires, crédit d'impôt"
      " recherche, outre-mer, assurance-vie, livrets) : Évaluation des voies et moyens (PLF 2027) et Commission des comptes"
      " de la sécurité sociale (octobre 2026), coûts statiques.", "tab:t1")

# Tableau 2 : impôt sur le revenu (décomposition séquentielle, identique en 2032 et à terme)
it = {i["libelle"]: i["Md"] for i in BI["blocs"][0]["items"]}
g = lambda pref: sum(v for k, v in it.items() if k.startswith(pref))  # noqa: E731
L2 = [("Suppression des niches (réductions et crédits, exonérations, demi-parts)", g("Niches"), "DED"),
      ("Fuite de 10 % sur la recette du crédit emploi à domicile [H]", g("Emploi à domicile"), "HYP"),
      ("Pensions imposées comme les salaires (abattement, CSG, âge)", g("Retraités"), "DED"),
      ("Forfait de 500 € au lieu de l'abattement de 10 % et des frais réels", g("Salariés"), "DED"),
      ("Fin de la CSG déductible", g("Fin de la CSG"), "DED"),
      ("Impôt individuel, fin du quotient conjugal", g("Impôt individuel"), "DED"),
      ("Fin du quotient familial", g("Fin du quotient"), "DED"),
      (f"Franchise de {P['franchise_enfant']:,.0f} € par enfant".replace(",", "\\,"), g("Franchise"), "HYP"),
      ("Baisse de tous les taux (nouveau barème)", g("Baisse"), "CAL"),
      ("Minimum vieillesse, contribution sur les hauts revenus", g("Minimum"), "DED"),
      ("Heures supplémentaires : fin de l'exonération de cotisations salariales (nette)", g("Heures supplémentaires"), "DED")]
R2 = [f"{a} & {f(v, True)} & {s} \\\\" for a, v, s in L2]
R2.append(r"\midrule \textbf{Solde public} & \textbf{" + f(sum(v for _, v, _ in L2), True) + r"} & \\")
table("tab2", "Composantes du nouvel impôt sur le revenu (Md€ de 2025, 2032 et à terme)",
      r"\textbf{Composante} & \textbf{Md€} & \textbf{Statut}", "Xrc", R2,
      "Source : modèle de foyers calé sur les statistiques de l'impôt sur le revenu 2024 (DGFiP) ; OpenFisca-France ;"
      " coûts des niches : Évaluation des voies et moyens (PLF 2026) ; cotisations des heures supplémentaires : Commission des"
      " comptes de la sécurité sociale (octobre 2026), nettes de l'effet sur le nouvel impôt (taux marginal de 20~\\% [H])."
      " Décomposition séquentielle avant réaction des"
      " comportements : l'ordre change la taille de chaque ligne, pas le total. Statut : DED, déduit d'une donnée"
      " observée ; CAL, calé (ici sur la neutralité par rapport au droit de 2032) ; HYP, paramètre choisi.", "tab:t2")

_TRC = F3J["calendriers"][P["foncier"]["calendrier_central"]]
_ded = lambda an: _TRC[an]["deductibilite_is_ir"]  # noqa: E731
_rep = lambda an: _TRC[an]["report_paiement"] + _TRC[an]["calendrier_ventes"]  # noqa: E731
assert abs(_ded("2032") + _rep("2032") - F32["autres"]) < 0.01 and abs(_ded(CR) + _rep(CR) - FC["autres"]) < 0.01
_SC = F3J["scenarios"][P["scenario_foncier"]]
R3 = [("Taxe nationale sur la valeur du sol (taux de " + f(_SC["taux"]["tn_sol"], d=1) + " %)", F32["sol"], FC["sol"], "HYP"),
      ("Suppression des droits de mutation immobiliers", F32["dmto"], FC["dmto"], "OBS"),
      ("Déductibilité de la taxe (bénéfices des entreprises, revenus fonciers)", _ded("2032"), _ded(CR), "DED"),
      ("Report de paiement des propriétaires modestes", _rep("2032"), _rep(CR), "HYP"),
      ("Taxe communale sur la valeur de marché, en deux parts", 0.0, 0.0, "HYP")]
R3 = [f"{a} & {f(x, True)} & {f(y, True)} & {s} \\\\" for a, x, y, s in R3] + [
    r"\midrule \textbf{Solde public} & \textbf{" + f(sum(F32.values()), True) + "} & \\textbf{" + f(sum(FC.values()), True) + r"} & \\"]
table("tab3", "Composantes de la réforme foncière (Md€ de 2025)",
      r"\textbf{Composante} & \textbf{2032} & \textbf{À terme} & \textbf{Statut}", "Xrrc", R3,
      "Source : valeurs foncières des ventes (DVF), comptes de patrimoine de l'Insee ; droits de mutation au taux"
      " permanent, 16,1 Md€ en 2025 (OFGL, DGFiP) ; calculs des auteurs. Calendrier rapide (trois paliers, 2028-2030)."
      " Recette : 0,5 % de la valeur du sol après la baisse que provoque la taxe, " + f"{_SC['taux']['sol_apres']:,.0f}".replace(",", "\\,")
      + " Md€ au lieu de " + f"{F3J['assiette']['sol']:,.0f}".replace(",", "\\,") + " (construite, non observée). Le coût du"
      " report de paiement s'éteint à mesure que les sommes reportées sont remboursées, à la vente ou à la succession"
      " (0,3 Md€ en 2050). La taxe communale garde sa recette de 2025.", "tab:t3")

c32 = IS4["2032"]["is_cir_suppression_statique"] / (1 + G) ** 7
R4 = [("Fin du taux réduit de 15 % des petites entreprises", IS32["taux_reduit"], ISC["taux_reduit"], "DED"),
      ("Fin des crédits d'impôt culture (cinéma, jeux vidéo, spectacle)", IS32["culture"], ISC["culture"], "DED"),
      ("Déduction immédiate des investissements (exercices : 25 % en 2028, 50 % dès 2029, logiciels en 2030)", IS32["deduction"], ISC["deduction"], "DED"),
      ("Revalorisation des déficits reportables au taux de l'État", IS32["pertes"], ISC["pertes"], "HYP"),
      ("Suppression du crédit d'impôt recherche : dernier tiers, compté dès 2032", IS32["cir"], ISC["cir"], "HYP"),
      ("Fin des niches outre-mer (crédits d'investissement et de logement social, abattement)", IS32["outre_mer"], ISC["outre_mer"], "DED")]
R4 = [f"{a} & {f(x, True)} & {f(y, True)} & {s} \\\\" for a, x, y, s in R4] + [
    r"\midrule \textbf{Solde public} & \textbf{" + f(sum(IS32.values()), True) + "} & \\textbf{" + f(sum(ISC.values()), True) + r"} & \\",
    r"\midrule \emph{Pour mémoire, compté en partie III : les deux premiers tiers du crédit d'impôt recherche} & \emph{+5,2} & \emph{+5,2} & \\",
    r"\emph{Pour mémoire, compté en partie III : mécénat, zonages, crédit famille} & & & \\"]
table("tab4", "Composantes de la réforme de l'impôt sur les sociétés (Md€ de 2025)",
      r"\textbf{Composante} & \textbf{2032} & \textbf{À terme} & \textbf{Statut}", "Xrrc", R4,
      "Source : Insee (recettes 2025) ; DGFiP, \\emph{Statistiques} n\\textsuperscript{o}~51 ; Évaluation des voies et moyens"
      " (PLF 2026) ; calculs des auteurs. Crédits culture après une décote de 25~\\% pour la réaction des entreprises."
      " La déduction immédiate coûte davantage en 2032 qu'à terme parce que l'État rembourse encore les amortissements des"
      " investissements passés. Crédit d'impôt recherche : supprimé en entier ; la partie III en compte 5,2 Md€, les 2,6 restants sont comptés ici avec une décote de 20~\\%."
      " Outre-mer : Voies et moyens (PLF 2027), réalisé 2025, moitié la première année.", "tab:t4")

R5 = []
for k, taux in (("30", "47,5"), ("25", "44")):
    o = PO[k]
    R5.append(f"Prélèvement forfaitaire unique à {k}~\\%{' (retenu)' if k == '30' else ' (variante)'} & {f(-o['statique'], True)} & {f(-o['central'], True)} & {f(-o['bas'], True)} à {f(-o['haut'], True)} & {taux}~\\% \\\\")
table("tab5", "Coût d'une baisse du prélèvement forfaitaire unique par rapport au taux de 2026, 31,4~\\% (Md€ de 2025)",
      r"\textbf{Option} & \textbf{Statique} & \textbf{Retenu} & \textbf{Fourchette} & \textbf{Taux cumulé}", "Xrrrr", R5,
      "Source : DGFiP (dividendes, intérêts et plus-values déclarés au titre de 2024, 80 Md€) ; élasticité du revenu"
      " déclaré de 0,22 à 0,96 (Lefebvre, Lehmann et Sicsic) ; CCSS et Sénat pour le rendement prévu de la hausse de 2026."
      " À 30~\\% : statique, 1,4 point de CSG sur 82 Md€ ; retenu, le rendement prévu de la hausse de 2026 (1,2 à 1,3 Md€),"
      " sans réaction favorable des contribuables."
      " Taux cumulé : impôt sur les sociétés à 25~\\% puis prélèvement sur le dividende, à comparer aux 48~\\% du haut du"
      " nouvel impôt sur le revenu.", "tab:t5")

out = dict(recettes_2025=dict(ir=ir, csg=csg, crds=crds, tf=tf, dmto=dm, is_=is_, total=rec_tot), apres=apres, apres_total=apr_tot,
           solde_2032=s32, solde_terme=scr, is_2032=IS32, is_terme=ISC, foncier_2032=F32, foncier_terme=FC,
           po_terme_points=100 * sum(scr.values()) / I["pib_2025"], cir_statique_modele=c32)
(S / "tableaux_v7.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=0)[:1500])
