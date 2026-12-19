"""Annexe « les chiffrages de A à Z » : génère annexe_chiffrages_A_Z.md à partir des sorties du dépôt.

Les tableaux et la plupart des nombres du texte sont lus dans les sorties (bouclage5, pfu5, is5, is7, is8, foncier3,
ir_simple). Lancer depuis n'importe où : python3 note8p/annexe_az/build_annexe.py
Puis : pandoc annexe_chiffrages_A_Z.md -o annexe_chiffrages_A_Z.pdf --pdf-engine=pdflatex --toc (voir README).
"""
import csv
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
N8 = ICI.parent
S = N8 / "sorties"
J = lambda p: json.loads((N8 / p).read_text(encoding="utf-8"))  # noqa: E731

B5 = J("sorties/bouclage5.json")
B = B5["annuel"]
P5 = J("sorties/pfu5.json")
I5 = J("sorties/is5.json")["50"]["composantes"]
I7 = J("sorties/is7.json")
I8 = J("sorties/is8.json")
F3 = J("sorties/foncier3.json")
PAR0 = J("parametres.json")
FO = F3["annuel_par_scenario"][PAR0["scenario_foncier"]]      # scénario central lu dans parametres.json
SCF = F3["scenarios"][PAR0["scenario_foncier"]]
F6 = J("sorties/foncier6.json")
IRF = J("ir_simple/sorties/ir_lisse_final.json")
IRB = J("ir_simple/sorties/ir_simple.json")["budget"]
NR = J("ir_simple/sorties/note_report.json")
FN = J("vdef/note/fig_note_taux.json")
PAL = J("sorties/pal.json")["pertes"]["national"]["indexation_cout_regime_Md"]
PAR = J("parametres.json")
VM = {r["code"]: r for r in csv.DictReader(open(N8 / "ir_simple/donnees/vm_plf2027_tome2.csv", encoding="utf-8"))}
NICHES = list(csv.DictReader(open(N8 / "ir_simple/sorties/niches.csv", encoding="utf-8")))


def f(x, d=1, signe=False):
    """Nombre au format français."""
    if round(x, d) == 0:
        x = 0.0
    s = f"{x:+,.{d}f}" if signe else f"{x:,.{d}f}"
    s = s.replace(",", " ").replace(".", ",")
    return s.replace("-", "−")


def vm(c, k="p2027"):
    v = VM[c][k]
    return int(v) / 1000 if v not in ("nc", "-", "ε", "") else None


ANS = ["2027", "2028", "2029", "2030", "2031", "2032", "2035", "2040"]
IS_CLES = ("is_net_prudent", "is_revalorisation_deficits", "cir_tiers_restant", "is_outre_mer",
           "is_niches_sectorielles", "is_boite_brevets", "is_deduction_des_2028", "is_fin_surtaxe", "is_fin_csb")


def tab(entetes, lignes, align=None):
    align = align or ["l"] + ["r"] * (len(entetes) - 1)
    # largeurs relatives : pandoc les lit dans le nombre de tirets de la ligne de séparation
    lg = [min(max(len(str(c)) for c in [e] + [l[i] for l in lignes]), 70) for i, e in enumerate(entetes)]
    lg = [max(4, round(80 * x / sum(lg))) for x in lg]
    sep = ["-" * (n - 1) + ":" if a == "r" else "-" * n for a, n in zip(align, lg)]
    out = ["| " + " | ".join(entetes) + " |", "| " + " | ".join(sep) + " |"]
    out += ["| " + " | ".join(str(c) for c in l) + " |" for l in lignes]
    return "\n".join(out)


md = []
w = md.append

# ------------------------------------------------------------------ en-tête
w("""---
title: "Taxer mieux plutôt que davantage — les chiffrages de A à Z"
subtitle: "Annexe de méthode : données, hypothèses, calculs et résultats de chaque réforme"
author: "Fondation Robert de Sorbon — décembre 2026"
lang: fr
geometry: margin=2.2cm
fontsize: 10pt
toc: true
toc-depth: 2
---
""")

w("""Cette annexe explique, réforme par réforme, d'où vient chaque chiffre du chiffrage : la donnée de départ et sa
source, les hypothèses, l'enchaînement des calculs et le résultat, année par année. Elle est écrite pour être lue
sans accès aux programmes : un lecteur, ou un assistant d'intelligence artificielle, doit pouvoir refaire chaque
calcul à la main ou dans un tableur. Elle est moins précise que les programmes sur un point : elle arrondit et
présente parfois une formule simplifiée là où le programme suit chaque génération d'achats ou chaque foyer ; quand
c'est le cas, elle le dit et donne le résultat exact du programme.

Les étiquettes suivantes disent de quoi relève chaque élément :

- **[D] donnée** publiée, avec sa source ;
- **[H] hypothèse** des auteurs, que les données ne tranchent pas ;
- **[C] choix** de réforme ou convention de chiffrage ;
- **[K] calcul** des auteurs à partir des éléments précédents.
""")

# ------------------------------------------------------------------ 0. conventions
w(f"""# 0. Conventions communes

**Calendrier [C].** Toutes les réformes démarrent le 1er janvier 2028. Les résultats sont donnés pour 2032, première
année où toutes les mesures portent leur plein effet ou presque, et « à terme », c'est-à-dire en 2040. Après 2040,
l'impôt sur le revenu, l'impôt sur les sociétés et le prélèvement forfaitaire sont supposés en régime permanent ; seul
le foncier a sa propre trajectoire jusqu'en 2050.

**Unité [C].** Milliards d'euros de 2025 (Md€), par année d'encaissement. Un montant encaissé l'année $a$ en euros
courants est divisé par $1{{,}}03^{{a-2025}}$ : la croissance nominale est fixée à {f(100*PAR['croissance_nominale'],0)} % par an.
L'impôt sur les sociétés d'un exercice est encaissé l'année suivante : la déduction des achats de 2028 réduit les
recettes de 2029.

**Neutralité [C].** Le nouvel impôt sur le revenu est calculé à recette constante : tout ce que rapporte la suppression
des avantages est rendu en baisse de taux ; une erreur sur son assiette déplace ses taux, pas le solde. La réforme de
l'épargne l'est presque : le taux retenu, {f(100*P5['taux_retenu'],0)} %, est arrondi au-dessus du taux exact et laisse {f(P5['marge_taux_retenu'],1)} Md€ par an.
Le solde de l'ensemble n'est affecté à rien : c'est la marge de sécurité du chiffrage.

**Comportements [C].** Aucune réaction favorable n'est comptée (plus de travail, plus de ventes immobilières, plus
d'investissement). Les réactions défavorables sont couvertes par des décotes forfaitaires, sans modèle : 15 % sur les
niches de l'impôt sur le revenu qui entrent en euros, 20 % sur le reliquat du crédit d'impôt recherche, 25 % sur les
crédits culture, 50 % sur la boîte à brevets.

**Coût d'une niche et recette [D/K].** Le coût publié d'une dépense fiscale (tome II des *Voies et moyens* annexé au
projet de loi de finances pour 2027, colonnes « réalisé 2025 », « prévision 2026 », « prévision 2027 ») est calculé niche
par niche, à comportements inchangés. Ce n'est pas une recette certaine : supprimer plusieurs niches à la fois, ou
une niche dont les bénéficiaires changent de comportement, ne rapporte pas la somme des coûts. Les 420 fiches de ce
document ont été extraites automatiquement du PDF officiel ; seuls les montants du crédit d'impôt recherche ont été
recoupés avec d'autres sources (rapports du Sénat sur le PLF 2027).
""")

# ------------------------------------------------------------------ 1. IR
TP = 100 * P5["taux_retenu"]            # taux du PFU retenu (%), scénario central
robs = IRB["IR_net"] + IRB["CSG_ccss_total"] + IRB["CRDS"]
rici_adj = IRB["RICI"] - IRB["CI_etr"]
A = IRB["RICI_kept_new"] + IRB["DP_kept"] + IRB["CEHR_bar"]
H_e = 0.85 * IRB["E_ext"]
H_r = 0.15 * (IRB["R_supp"] + IRB["DP_supp"] + (IRB["dons_old"] - IRB["dons_new"]))
cible = IRF["cible"]
BAISSE = 1 - IRF["besoin"] / IRF["recette_bareme_actuel"]
TX = IRF["taux"]
SAL = IRF["salarie"]
moy = lambda k, c: f(100 * SAL[k][c] / SAL[k]['z'])  # noqa: E731
besoin = IRF["besoin"]
w(f"""# 1. Impôt sur le revenu, CSG et CRDS fusionnés

## 1.1 Ce que fait la réforme

Un impôt individuel, prélevé à la source, remplace l'impôt sur le revenu, la CSG et la CRDS sur les salaires, pensions,
allocations de chômage, bénéfices des indépendants et loyers, ainsi que la contribution exceptionnelle sur les hauts
revenus pour la part qui porte sur ces revenus [C]. Les revenus financiers restent au prélèvement forfaitaire (partie 4).
Sont supprimés : le quotient conjugal ; le quotient familial, remplacé par un abattement par enfant ; la déduction de
10 % des salariés et les frais réels, remplacés par un forfait de 500 € ; l'abattement de 10 % et la CSG réduite des
retraités ; l'exonération des heures supplémentaires ; une trentaine de niches (tableau 1.5). Sont gardés : la garde
des jeunes enfants, les dons (réduction ramenée de 66 à 50 %), l'épargne retraite, les pensions alimentaires, les
dispositions liées au handicap et à la dépendance ; les prestations sociales restent exonérées.

## 1.2 Ce que le nouvel impôt doit rapporter

**Recettes remplacées [D].** Impôt sur le revenu au barème net des réductions et crédits : {f(IRB['IR_net'])} Md€
(impôt brut {f(IRB['IR_brut'])} moins réductions et crédits {f(IRB['RICI'])} ; DGFiP, *Statistiques* n° 53, revenus 2025).
CSG sur ces revenus : {f(IRB['CSG_ccss_total'])} Md€ (activité {f(IRB['CSG_ccss']['activite'],2)}, retraites
{f(IRB['CSG_ccss']['retraites'],2)}, chômage {f(IRB['CSG_ccss']['chomage'],2)}, invalidité et indemnités journalières
{f(IRB['CSG_ccss']['invalidite_ij'],2)}, autres {f(IRB['CSG_ccss']['autres_rempl'],2)} ; Commission des comptes de la sécurité
sociale, octobre 2026). CRDS : {f(IRB['CRDS'],2)} Md€ (montant du modèle de la note, non vérifié à la source).
Total : $R_{{obs}}$ = {f(robs)} Md€.

**Avantages gardés [K].** Le modèle calcule l'impôt avant les réductions et crédits conservés ; si le barème rapporte
100 € et que le ménage a ensuite droit à un crédit de 10 €, l'État n'encaisse que 90 €. Il faut donc demander au
barème le coût des avantages gardés : réductions et crédits d'aujourd'hui ({f(IRB['RICI'])}) moins le crédit sur
revenus étrangers, hors champ ({f(IRB['CI_etr'],2)}), moins les avantages supprimés (emploi à domicile
{f(IRB['R_supp'],2)} et baisse de la réduction pour dons {f(IRB['dons_old']-IRB['dons_new'],2)}) : {f(IRB['RICI_kept_new'],2)} Md€ ;
plus les avantages liés à l'invalidité et à l'âge que le modèle ne simule pas ({f(IRB['DP_kept'],2)}) ; plus la
contribution sur les hauts revenus que le barème absorbe ({f(IRB['CEHR_bar'],2)}). Total : $A$ = {f(A)} Md€.

**Revenus nouvellement imposés [H/K].** Les exonérations supprimées font entrer dans l'assiette des revenus absents
des données fiscales (épargne salariale, titres-restaurant, apprentis, indemnités…). Leur coût publié est de
{f(IRB['E_ext'],2)} Md€ (tableau 1.5, traitement « E ») ; on en compte 85 %, soit {f(H_e,2)} Md€ que le barème n'a pas à
fournir. Symétriquement, le modèle retire en entier les réductions, crédits et demi-parts supprimés ; la même
prudence de 15 % sur leur gain ({f(IRB['R_supp']+IRB['DP_supp']+IRB['dons_old']-IRB['dons_new'],2)} Md€) ajoute
{f(H_r,2)} Md€ à trouver. Net : $H$ = {f(H_e-H_r,2)} Md€.

**Recette à trouver [K].** $R^* = R_{{obs}} + A - H$ = {f(robs,2)} + {f(A,2)} − {f(H_e-H_r,2)} = **{f(cible,2)} Md€**, à obtenir
après l'abattement pour enfants. S'y ajoute l'enveloppe rendue aux familles, $F$ = {f(IRF['env'])} Md€ [D] : le gain
que le quotient familial procure aux foyers avec enfants (Conseil des prélèvements obligatoires, rapport particulier
n° 2, 2024, revenus 2023). Avant abattement, le barème doit rapporter **{f(besoin)} Md€**.

## 1.3 L'assiette : des foyers aux adultes

**Données [D].** La DGFiP publie les revenus déclarés en 2024 par tranche de revenu fiscal de référence (IRCOM, 25
tranches, 41 millions de foyers) et le nombre de couples, d'enfants, de frais réels et d'heures supplémentaires
(cases de la déclaration 2042). Ces données ne disent pas comment les revenus se partagent entre conjoints.

**Reconstitution [H].** Dans chaque tranche, on construit des foyers types (actifs ou retraités, seuls ou en couple,
avec ou sans enfants). Les revenus sont portés en 2025 (+2,3 % pour les salaires et revenus d'activité, +3,3 % pour les
pensions). Le partage des revenus d'un couple est réglé pour que le coût du quotient conjugal ainsi reconstitué égale
celui que publie le Conseil des prélèvements obligatoires, 12,5 Md€ : c'est la principale hypothèse du calcul. Pour
un salarié, le revenu retenu est le salaire après cotisations, avant CSG et CRDS, moins 500 € de frais ; les pensions
sont retenues avant prélèvements sociaux.

**Résultat [K].** 54,7 millions d'adultes, {f(IRF['base'],0)} Md€ de revenus après cotisations. Deux recoupements :
la CSG et la CRDS recalculées sur cette base donnent 143,1 Md€ pour 146,6 constatés (2 % d'écart) ; les taux
d'aujourd'hui appliqués à cette assiette, sans niches ni quotients, rapporteraient {f(IRF['recette_bareme_actuel'])} Md€,
soit {f(100*IRF['recette_bareme_actuel']/IRF['base'])} % des revenus. Il en faut {f(besoin)}, soit
{f(100*besoin/IRF['base'])} % : **les taux baissent de {f(100*BAISSE,1)} % en moyenne**
($1 - {f(besoin)}/{f(IRF['recette_bareme_actuel'])}$). Les {f(IRF['recette_bareme_actuel']-besoin)} Md€ d'écart mesurent ce que
valent, nets, les quotients, abattements et niches supprimés, une fois les 17,1 Md€ rendus aux familles.

**Taux d'aujourd'hui, en taux réels [K].** Les taux affichés ne s'additionnent pas. Pour un salarié « dans la tranche à
30 % », la CSG et la CRDS (9,7 % de 98,25 % du brut) prennent 10,7 % du revenu après cotisations ; l'impôt sur le revenu
ne porte que sur 83 % de ce revenu (déduction de 10 %, CSG en partie déductible). Il perd $30 \\times 0{{,}}83 + 10{{,}}7
= 35{{,}}7$ % d'un euro de plus, et non 40 %. C'est à ces taux réels que le nouveau barème est comparé.

## 1.4 Le barème

**Forme [C].** Sur le revenu $y$ d'un adulte (après cotisations, moins 500 €, moins l'abattement pour enfants), le
taux marginal et l'impôt valent

$$m(y) = m_0 + \\frac{{M-m_0}}{{1+(y_{{1/2}}/y)^2}}, \\qquad T(y) = m_0\\,y + (M-m_0)\\left[y - y_{{1/2}}\\arctan\\frac{{y}}{{y_{{1/2}}}}\\right]$$

avec $m_0$ = 8 % au premier euro et $M$ = 50 % vers lequel la courbe tend [C]. L'exposant 2 fixe la forme : la courbe
part à plat, monte le plus vite vers 30 000 € et s'aplatit en haut. Le taux ne saute nulle part.

**Calibrage [K].** $y_{{1/2}}$, le revenu où le taux est à mi-chemin (28 %), est le seul nombre calculé : on additionne
les impôts de tous les adultes, pondérés, et on ajuste $y_{{1/2}}$ jusqu'à obtenir {f(besoin)} Md€ (recherche par
dichotomie). Résultat : $y_{{1/2}}$ = **{f(IRF['y_demi'],0)} €**. Puis l'abattement par enfant, imputé sur
le revenu du parent le mieux payé (le reliquat sur l'autre), est relevé jusqu'à ce que le produit descende à
{f(cible)} Md€ : **{f(IRF['abattement'],0)} €**, arrondi à 5 060 €. Chaque millier d'euros d'abattement en plus coûte
{f(NR['cout_par_millier'])} Md€. L'abattement vaut {f(NR['enfant_bas'],0)} € d'impôt par enfant en bas du barème (8 % ×
5 060) et {f(NR['enfant_haut'],0)} € tout en haut (50 % × 5 060) ; le quotient familial actuel est plafonné à 1 807 € par
demi-part.

**Exemple [K].** Salarié au Smic sans enfant : revenu après cotisations 19 179 €, $y$ = 18 679 € ;
$T = 0{{,}}08 \\times 18\\,679 + 0{{,}}42 \\times (18\\,679 - 54\\,105 \\times \\arctan 0{{,}}345) \\approx 1\\,494 + 291 \\approx 1\\,785$ €,
contre {f(SAL['1']['avant'],0)} € aujourd'hui.

Taux marginal d'un salarié seul sans enfant (%), revenu après cotisations en milliers d'euros [K] :

{tab([''] + [str(int(k) // 1000) for k in TX],
     [['Aujourd’hui (IR, CSG, CRDS, contribution hauts revenus)'] + [f(100 * v['auj']) for v in TX.values()],
      ['Nouvel impôt'] + [f(100 * v['nouveau']) for v in TX.values()]])}

En haut de l'échelle, le taux actuel se lit ainsi, par euro de revenu après cotisations : la déduction de 10 % est
plafonnée, seule la CSG déductible (6,8 points, soit 7,6 % de ce revenu) sort de l'assiette, donc 92,4 % de l'euro
supplémentaire est imposé, auquel s'ajoutent 10,7 % de CSG et de CRDS : $45 \\times 0{{,}}924 + 10{{,}}7 \\approx 52{{,}}3$ % dans la
tranche à 45 % (à partir d'environ 212 000 €), {f(100*TX['300000']['auj'])} % avec la contribution sur les hauts revenus à 3 %
(à partir d'environ 285 000 €), {f(100*TX['600000']['auj'])} % avec la contribution à 4 % (au-delà d'environ 556 000 €). La réforme
les ramène à {f(100*TX['220000']['nouveau'],0)}-{f(100*TX['600000']['nouveau'],0)} %.

**Lissage seul, pour comparaison (graphique de la note sur l'impôt sur le revenu) [K].** Même forme de barème (8 % au premier euro,
50 % en haut), mais niches et quotients conservés : le barème doit alors rapporter autant que les taux actuels sur
l'assiette élargie, {f(FN['cible_lissage'])} Md€, la valeur des niches étant supposée ne pas dépendre du barème. On trouve
$y_{{1/2}}$ = {f(FN['y_demi_lissage'],0)} € au lieu de {f(FN['y_demi_reforme'],0)} €. À 40 000 € de revenu après cotisations, le taux marginal
est de {f(FN['points']['40000']['marginal'][0])} % aujourd'hui, {f(FN['points']['40000']['marginal'][1])} % avec le lissage seul et {f(FN['points']['40000']['marginal'][2])} % avec la réforme ; à 100 000 €,
{f(FN['points']['100000']['marginal'][0])}, {f(FN['points']['100000']['marginal'][1])} et {f(FN['points']['100000']['marginal'][2])} %. Programme : `vdef/note/fig_note_taux.py`.

Le taux moyen d'un salarié seul baisse à tous les niveaux : de {moy('1','avant')} à {moy('1','apres')} % au Smic, de {moy('2','avant')} à {moy('2','apres')} % à 2 Smic,
de {moy('3','avant')} à {moy('3','apres')} % à 3 Smic, de {moy('5','avant')} à {moy('5','apres')} % à 5 Smic, de {moy('12','avant')} à {moy('12','apres')} % à 12 Smic. La courbe dépasse le taux marginal actuel de
{f(NR['exces_max'])} points au plus entre 76 000 et 101 000 € de revenu après cotisations, juste avant l'entrée dans la tranche à 41 % ; de 2,3 points au plus entre 15 000 et 20 000 €, juste avant la tranche à 30 % ; de moins d'un point entre 148 000 et 157 000 €, juste avant que la déduction de 10 % soit plafonnée.
Le sommet de 50 % est voisin de l'imposition totale d'un bénéfice distribué après réforme : 25 % d'impôt sur les
sociétés puis {f(TP,0)} % de prélèvement forfaitaire sur les 75 restants, soit $25 + 75 \\times 0{{,}}{TP:.0f} = {f(25+0.75*TP).replace(',', '{,}')}$ % ({f(25+0.75*(TP+4))} %
avec la contribution sur les hauts revenus de 4 %).

## 1.5 Les niches, une par une

Coûts publiés (Voies et moyens, PLF 2027 ; réalisé 2025 et prévision 2027, Md€). Traitement : **S** simulée dans le
modèle de foyers ; **E** exonération supprimée, le revenu entre en euros avec une décote de 15 % ; **R** réduction ou
crédit supprimé ; **D** demi-part supprimée ; **M** modifiée ; **K** gardée ; **X** en extinction, engagements tenus,
gain non compté ; **A** non tranchée, gardée dans le chiffrage ; **P** prestation, reste exonérée ; **C** revenu du
capital, traité dans la partie 4.
""")
lib_t = dict(S="simulée", E="exonération supprimée", R="supprimée", D="supprimée", M="modifiée", K="gardée",
             X="extinction", A="non tranchée, gardée", P="prestation, gardée", C="partie 4")
w(tab(["Code", "Niche", "Traitement", "2025", "2027"],
      [[n["code"], n["libelle"], f"{n['traitement']} ({lib_t[n['traitement']]})", f(float(n["r2025"]), 3),
        f(float(n["p2027"]), 3)] for n in NICHES], ["l", "l", "l", "r", "r"]))
somme = lambda t: sum(float(n["r2025"]) for n in NICHES if n["traitement"] == t)  # noqa: E731
w(f"""
Totaux (réalisé 2025) : exonérations supprimées (E) {f(somme('E'),2)} Md€, dont participation et intéressement
{f(vm('120108','r2025'),2)} ; réductions et crédits supprimés (R) {f(somme('R'),2)} ; demi-parts supprimées (D)
{f(somme('D'),2)} ; dons {f(somme('M'),2)} ramenés à {f(somme('M')*50/66,2)} ; en extinction (X) {f(somme('X'),2)} ; non tranchées
(A) {f(somme('A'),2)}. Ne figurent pas dans ce tableau, parce qu'ils ne sont pas des dépenses fiscales au sens
budgétaire, les quotients conjugal et familial, la déduction de 10 % des salariés et la CSG réduite des retraités :
leur effet est simulé dans le modèle de foyers et compris dans l'écart entre {f(IRF['recette_bareme_actuel'])} et
{f(robs)} Md€. Aucun coût publié de la déduction de 10 % n'a été trouvé.

## 1.6 Heures supplémentaires : la seule recette nette de ce bloc

La réduction de cotisations salariales sur les heures supplémentaires a coûté
{f(PAR['niches_1812']['heures_sup_cotisations_salariales_Md'],2)} Md€ en 2025 [D, CCSS octobre 2026]. Sa suppression
rapporte ces cotisations ; le revenu imposable baisse d'autant et le nouvel impôt en reperd 20 % (taux marginal moyen
supposé [H]) : $2{{,}}35 \\times 0{{,}}8$ = **{f(B['2032']['heures_sup_cotisations'],2)} Md€** par an dès 2028. L'exonération
d'impôt sur le revenu de ces heures (2,21 Md€) est, elle, simulée dans le barème et rendue en baisse de taux.

## 1.7 Limites

Le calcul donne la recette et le barème, pas la distribution des gains et des pertes : un salarié seul sans niche
gagne à tous les niveaux ; la baisse est financée par les couples aux revenus inégaux, les retraités et les
utilisateurs des niches supprimées, dont l'effort net n'est pas chiffré. Si les revenus étaient surestimés de 6 %, il
faudrait 55 % en haut au lieu de 50 % pour la même recette. Les taux marginaux cumulés avec la prime d'activité et les
aides au logement ne sont pas calculés. Le lissage optionnel sur cinq ans des revenus professionnels n'est pas chiffré.
""")

# ------------------------------------------------------------------ 2. foncier
Ssol, r, t = 6655.9, 0.03, PAR["foncier"]["taux_sol_national"]
XD = PAR["foncier"]["part_dmto_supprimee"]            # part des droits de mutation supprimée (0,5 = divisés par deux)
assert XD == 0.5, "le texte de la partie 2 est écrit pour des droits divisés par deux"
E = t * Ssol * r / (r + t)
rec = lambda rr, S=Ssol: t * S * rr / (rr + t)   # noqa: E731
TXD = F3["indicateurs_annuels"][PAR["scenario_foncier"]]
SB = F6["sensibilite_recette_brute"]
pc = lambda x, d=2: f(100 * x, d)                # noqa: E731
w(f"""# 2. Foncier : une taxe sur le sol contre la moitié des droits de mutation

## 2.1 Ce que fait la réforme

Les droits de mutation à titre onéreux (DMTO), payés à chaque achat immobilier, sont divisés par deux dans un premier
temps, en trois paliers (2028, 2029, 2030 : taux de {f(TXD['2027']['taux_dmto_pct'],2)} → {f(TXD['2028']['taux_dmto_pct'],2)} → {f(TXD['2029']['taux_dmto_pct'],2)} → {f(TXD['2030']['taux_dmto_pct'],2)} %) [C]. En contrepartie, une taxe nationale
de {pc(t)} % par an porte sur la seule valeur du sol, hors constructions [C]. La taxe foncière communale demeure, sur une
base où chaque euro de sol compte pour quatre euros de bâti [C], le conseil municipal votant le taux. Le chiffrage
antérieur au 19/12/2026 portait sur une taxe de 0,5 % et la suppression complète des droits ; aller plus loin que la
moitié n'est pas chiffré ici.

## 2.2 L'assiette : la valeur du sol

**Donnée [D].** Comptes de patrimoine de l'Insee (tableau 8.200, fin 2025) : terrains des ménages, des sociétés et des
associations, hors terres agricoles et biens publics : {f(Ssol,0)} Md€, dont 565 de terrains non bâtis ; bâti 6 560 Md€.

**Capitalisation [H/K].** Une taxe annuelle permanente fait baisser le prix du sol : un terrain qui rapporte 3 000 € de
loyer par an vaut 100 000 € si l'acheteur exige 3 % ; s'il doit payer {pc(t)} % de taxe et veut encore 3 % net, les
3 000 € doivent représenter {pc(r+t)} % du prix, qui tombe à 3 000 / {f(r+t,4)} ≈ {f(round(3000/(r+t),-2),0)} €. Appliqué à tout le sol, avec un
rendement exigé $r$ = 3 % [H] : valeur après réforme $S\\,r/(r+t)$ = {f(Ssol,0)} × 3/{pc(r+t)} = {f(Ssol*r/(r+t),0)} Md€
(soit −{f(100*t/(r+t))} %), et taxe $E = t\\,S\\,r/(r+t)$ = {pc(t)} % × {f(Ssol*r/(r+t),0)} = **{f(E,2)} Md€** ({f(t*Ssol)} sans baisse des prix).
Sensibilité : {f(rec(0.025))} Md€ si $r$ = 2,5 %, {f(rec(0.04))} Md€ si $r$ = 4 %. Sans les terrains non bâtis : {f(rec(r, Ssol-565))} Md€. On
suppose que la baisse des droits ne fait pas remonter le prix du sol [H] ; si elle le faisait, la recette atteindrait
{f(SB['droits capitalisés à moitié (κ = 0,5)'])} à {f(SB['droits capitalisés entièrement (κ = 1)'])} Md€.

## 2.3 Les droits de mutation divisés par deux

**Donnée et correction [D/K].** Les droits ont rapporté 16,15 Md€ sur les ventes de 2025, une fois retirée la hausse
temporaire de taux (montant reconstitué par les auteurs à partir de l'OFGL et des fichiers de ventes DVF). Les ventes de
2025 sont basses : les droits représentent 0,571 % du PIB en 2025 contre 0,665 % en moyenne de 2016 à 2025. Pour retirer
un niveau moyen et non un creux, on multiplie par le rapport des deux : 16,15 × 0,665 / 0,571 = {f(F3['dmto_total'],1)} Md€ pour
la totalité des droits ; la moitié supprimée coûte donc **{f(-FO['2032']['dmto'],1)} Md€** [K]. L'Insee indique 17,7 Md€ de droits en
2025 contre 16,7 pour l'OFGL ; l'écart de périmètre n'est pas expliqué. Sur les seules ventes de 2025, le solde gagnerait
{f(-FO['2032']['dmto']-XD*F3['dmto_ventes_2025'])} Md€ par an.

## 2.4 Ce que la taxe coûte ailleurs

**Déductibilité [D/H].** La taxe est déductible du bénéfice des sociétés et des revenus fonciers des bailleurs (droit en
vigueur). Les auteurs estiment qu'environ 21 % de la taxe est payée par des sociétés et 17 % par des bailleurs, avec des
taux effectifs d'économie de 20 % et 25 % [H] : $(0{{,}}20 \\times 21~\\% + 0{{,}}25 \\times 17~\\%) \\times {f(E,2).replace(',', '{,}')} \\approx$
**{f(-FO['2032']['deductibilite_is_ir'])} Md€** par an, encaissés l'année suivante.

**Report de paiement [C/H].** Les propriétaires occupants modestes peuvent différer la hausse jusqu'à la vente ou la
succession. Provision : 25 % des hausses des propriétaires occupants sont dues par des ménages éligibles, la moitié
choisit le report, intérêt de 3 %, 1/15 du stock remboursé chaque année. Coût net : {f(-FO['2032']['report_paiement'])} Md€ en 2032,
{f(-FO['2040']['report_paiement'])} en 2040.

**Achats différés [H].** En 2027, une partie des acheteurs attend la baisse des droits : 3 % des ventes annuelles
décalées de décembre à janvier par point de baisse annoncée (calé sur Bérard et Trannoy, 2018) : {f(FO['2027']['calendrier_ventes'])} Md€.

## 2.5 Taxe communale à deux taux

Pour simuler la bascule, chaque commune garde sa recette [C] : base sol + bâti/4, taux $t_c$ = recette / base. Exemple
fictif : une commune lève 1 M€ sur 200 M€ de bâti et 75 M€ de sol ; base pondérée $200 + 4 \\times 75$ = 500 M€ ; taux du
bâti 0,2 %, du sol 0,8 % ; le bâti paie 400 000 €, le sol 600 000 €. Taux communal moyen obtenu : {f(SCF['taux']['tc_sol'],3)} % du sol et
{f(SCF['taux']['tc_bati'],3)} % du bâti.

## 2.6 Trajectoire (calendrier A, Md€ de 2025)
""")
cles = [("taxe_fonciere_nouvelle", "Taxe sur le sol"), ("dmto", "Droits de mutation"), ("calendrier_ventes", "Achats différés"),
        ("report_paiement", "Report de paiement"), ("deductibilite_is_ir", "Déductibilité"), ("net", "**Net**")]
w(tab([""] + ANS, [[lib] + [f(FO[a][k], 1, True) for a in ANS] for k, lib in cles]))
w(f"""
Calendriers B et C [C] : la bascule se fait en dix ou vingt paliers au lieu de trois. Le foncier dégage alors
{f(B5['calendriers']['B']['annuel']['2032']['solde']-B['2032']['solde']+FO['2032']['net'])} et
{f(B5['calendriers']['C']['annuel']['2032']['solde']-B['2032']['solde']+FO['2032']['net'])} Md€ en 2032 (au lieu de {f(FO['2032']['net'])}) ;
le niveau final est voisin.

## 2.7 Limites

Valeurs du sol des sociétés sans géographie ; contenu mal connu des terrains non bâtis (8,5 % de la recette) ; taxe
répartie au prorata de la valeur dans chaque commune ; rotation des logements mesurée sur une seule année de ventes ;
calendrier d'évaluation des terrains ambitieux. La reprise durable des ventes, la mobilité et la construction
supplémentaire ne sont pas chiffrées. Le partage du produit entre l'État et les collectivités n'est pas fixé.
""")

# ------------------------------------------------------------------ 3. IS
d50 = I8["deduction_50_des_2028"]
w(f"""# 3. Impôt sur les sociétés

## 3.1 Ce que fait la réforme

Le taux revient à 25 % pour toutes les sociétés [C]. La contribution exceptionnelle sur les bénéfices des grands
groupes, créée pour 2025 et reconduite en 2026 puis en 2027, n'est pas reconduite en 2028. Le Gouvernement en attend
5 Md€ en 2027 aux taux du projet de loi (15,7 et 31,4 % de l'impôt, soit un taux global de 29,75 et 33,68 %) [D] ; le
texte adopté retient 17,9 et 35,8 % (30,30 et 34,78 %), non vérifié sur le texte définitif. On porte le rendement au
prorata, $5{{,}}0 \\times 35{{,}}8/31{{,}}4 = 5{{,}}7$ Md€ de 2027 [H], soit **{f(-B['2032']['is_fin_surtaxe'],2)} Md€ de 2025** par an dès 2028 (elle
est payée par acompte en décembre). En droit, elle s'éteint d'elle-même fin 2027 : mesurée contre le droit en vigueur,
sa fin ne coûte rien ; on la compte parce que les recettes de 2027 la contiennent. La contribution sociale sur les
bénéfices (3,3 % de l'impôt au-delà de 763 000 €, qui porte le taux des grandes sociétés à 25,8 %) est supprimée elle
aussi : 1,52 Md€ en 2024 (Voies et moyens, PLF 2026) [D] ; les comptes nationaux donnent 1,15 Md€ en 2025 ; on retient la
valeur haute [C], soit **{f(-B['2032']['is_fin_csb'],2)} Md€** par an dès 2028. Les sociétés déduisent tout de suite la moitié du prix de leurs équipements et de
leurs logiciels achetés, dès l'exercice 2028 ; l'autre moitié suit l'amortissement habituel. Les pertes reportées
sont revalorisées chaque année au taux d'emprunt de l'État. En contrepartie disparaissent le taux réduit de 15 % des
petites sociétés, le crédit d'impôt recherche, la boîte à brevets, les crédits culture, les niches de l'outre-mer et
les autres crédits sectoriels. La taxe au tonnage des armateurs est gardée.

## 3.2 La déduction immédiate : un exemple

Une société gagne 100 € par an avant le coût de sa machine ; elle l'achète 100 € et l'utilise cinq ans ; son bénéfice
est taxé à 25 % (exemple fictif). Sans réforme, elle déduit 20 € par an : 80 € imposables, 20 € d'impôt chaque année.
Avec la réforme, elle déduit 50 € tout de suite et 10 € par an sur l'autre moitié : 60 € la première année (impôt
$0{{,}}25 \\times 40$ = 10 €), puis 10 € par an (impôt $0{{,}}25 \\times 90$ = 22,50 €).

| Année | 1 | 2 | 3 | 4 | 5 | Total |
|---|---:|---:|---:|---:|---:|---:|
| Impôt sans réforme | 20 | 20 | 20 | 20 | 20 | 100 |
| Impôt avec réforme | 10 | 22,5 | 22,5 | 22,5 | 22,5 | 100 |

L'impôt total est le même : l'État avance 10 € la première année et les récupère par 2,50 € pendant quatre ans. La
société emprunte 10 € de moins l'année de l'achat et économise les intérêts : c'est ce qui rend l'investissement plus
rentable. Pour l'État, le coût d'une année est l'avance accordée sur les achats de l'année moins ce qu'il récupère sur
les achats passés : si une seconde machine est achetée l'année suivante, il avance 10 € et récupère déjà 2,50 €, d'où un
coût de 7,50 €.

## 3.3 La déduction immédiate : le calcul national

**Achats [D/H].** Investissement des sociétés non financières en 2025 (Insee, comptes nationaux, tableau 8.212) :
84 Md€ d'équipements retenus ; 77,5 Md€ de logiciels et bases de données, dont on ne retient que les logiciels achetés,
estimés à 40 % [H], soit 31 Md€ en 2025 (0,40 × 77,5 × 1,03² = {f(0.4*77.5*1.0609)} Md€ en 2027). Croissance de 3 % par an en
euros courants [H].

**Plans actuels [D/H].** Équipements achetés en moyenne à mi-année, amortis sept ans, moitié en linéaire (1/14 la
première année, puis 1/7), moitié en dégressif (coefficient 2,25, CGI art. 39 A : 16,1 % la première année) : en moyenne
**11,6 %** du prix déduit la première année. Logiciels sur trois ans, achat à mi-année : 1/6, 1/3, 1/3, 1/6 (16,7 % la
première année).

**Part imposable [H].** Une société en perte ne peut rien déduire de plus tout de suite. On suppose que 75 % des
achats sont faits par des sociétés qui paient l'impôt ; cette part n'est mesurée nulle part en France (environ 50 % aux
États-Unis au début des années 2000).

**Formule [K].** Pour les achats $I_t$ de l'exercice $t$, la déduction supplémentaire vaut la première année
$b\\,(1 - p_0)\\,I_t$ ($b$ = 50 %, $p_0$ la première annuité du plan) et, les années suivantes, $-b\\,p_k\\,I_t$ (les annuités
qui ne seront plus déduites). Le coût en impôt de l'exercice $t$ est $0{{,}}25 \\times 0{{,}}75 \\times$ la somme de ces termes
sur toutes les générations d'achats ; il est encaissé l'année $t+1$ et divisé par $1{{,}}03^{{(t+1)-2025}}$. Premier
exercice (2028), en raccourci : $0{{,}}25 \\times 0{{,}}75 \\times 0{{,}}5 \\times [84 \\times (1 - 0{{,}}116) + 31 \\times (1 - 0{{,}}167)]
\\approx 9{{,}}4$ Md€ (en euros de 2025, avant décalage), soit **{f(-d50['2029'])} Md€** dans les recettes de 2029 une fois
ramené d'un an. C'est le maximum : dès l'année suivante, l'État récupère les annuités des achats passés.

Coût de la déduction de 50 % dès 2028, logiciels compris (Md€ de 2025, années d'encaissement ; programme is8) :

{tab(['', '2029', '2030', '2031', '2032', '2033', '2035', '2040'],
     [['Déduction 50 % dès 2028'] + [f(d50[a], 2, True) for a in ('2029','2030','2031','2032','2033','2035','2040')],
      ['Calendrier antérieur (25 % puis 50 %, logiciels en 2030)'] + [f(I8['deduction_retenue'][a], 2, True) for a in ('2029','2030','2031','2032','2033','2035','2040')]])}

Le coût ne s'annule pas : à terme ({f(-d50['2040'],2)} Md€), il reste l'avance sur la croissance des achats d'une année
sur l'autre. Démarrer à 50 % dès 2028 au lieu du calendrier antérieur coûte {f(-I8['surcout_50']['2029'],1)} Md€ de plus en
2029, rendus ensuite ({f(I8['cumul_2028_2040']['surcout_50'],2)} Md€ en cumul 2028-2040). Le programme reproduit le
calendrier antérieur à {f(I8['controle_ecart_is5'],4)} Md€ près (contrôle).

## 3.4 Les pertes revalorisées

**Mécanisme.** Une société qui perd 100 € et redevient bénéficiaire quatre ans plus tard déduit aujourd'hui 100 €, qui
valent moins qu'au départ. Revalorisés chaque année au taux de l'État (3,37 %, moyenne de l'OAT à dix ans en 2025 [D],
supposé constant [H]), les 100 € deviennent $100 \\times 1{{,}}0337^4 \\approx$ 114 € ; l'impôt baisse de 3,50 €. Une société
qui reste en perte n'en tire rien.

**Calcul [D/H/K].** 35 Md€ de pertes antérieures sont déduites chaque année (DGFiP, *Statistiques* n° 51, exercice 2025
[D]) ; âge moyen à l'imputation, quatre ans [H] : $0{{,}}25 \\times 35 \\times (1{{,}}0337^4 - 1)$ = **{f(PAL['central'],2)} Md€** par an
en régime. Seules les pertes nées à partir de 2028 sont revalorisées : la part éligible monte d'un quart par an et
l'âge pris en compte d'un à quatre ans. Sensibilité (Md€) : 25 Md€ et deux ans {f(PAL['grille']['C25_a2'],2)} ; 40 Md€ et six ans
{f(PAL['grille']['C40_a6'],2)}.

{tab(['', '2029', '2030', '2031', '2032', '2033 et après'],
     [['Coût (encaissement)'] + [f(B[a]['is_revalorisation_deficits'], 2, True) for a in ('2029','2030','2031','2032','2033')]])}

## 3.5 Les niches supprimées

**Taux réduit de 15 % [D/K].** Les petites sociétés paient 15 % sur les 42 500 premiers euros de bénéfice ; à 25 %,
elles paient au plus 4 250 € de plus par an. Coût retenu : 2,8 Md€, chiffre cité par le rapporteur général du budget en
commission des finances (Assemblée nationale, 18 octobre 2024), porté en 2025 au rythme des recettes d'impôt sur les
sociétés. Calcul direct : 30,6 Md€ de bénéfices imposés à 15 % en 2025 (DGFiP, *Statistiques* n° 51) × 10 points = 3,1
Md€. Ce n'est pas une dépense fiscale au sens budgétaire. Encaissement : {f(I5['taux_reduit']['2029'],2)} Md€ en 2029 (moitié),
{f(I5['taux_reduit']['2032'],2)} dès 2030.

**Crédit d'impôt recherche [D/C/H].** Coût publié : {f(vm('200302','r2025'),3)} Md€ réalisés en 2025,
{f(vm('200302','p2026'),3)} en 2026, **{f(vm('200302'),3)}** prévus en 2027 (code 200302). La partie III du rapport en compte
5,2 Md€ ; on compte ici le reste, moins 20 % (perte possible d'autres recettes si la recherche baisse) :
$({f(vm('200302'),3)} - 5{{,}}2) \\times 0{{,}}8$ = **{f(B['2032']['cir_tiers_restant'],2)} Md€**, à partir de 2032 seulement : jusqu'en
2031, l'État impute ou rembourse encore les crédits nés avant la réforme (report de trois ans, puis remboursement).
Cette convention est prudente : les crédits imputés dans l'année disparaissent dès 2029.

**Crédits culture [D/H].** Huit crédits (audiovisuel, cinéma, tournages étrangers, spectacle vivant, jeux vidéo,
phonographie, théâtre, édition musicale) : {f(sum(vm(c) for c in ('320129','320140','320121','320142','320135','320128','320145','320148')),3)} Md€ prévus en
2027 ; décote de 25 % (cotisations et TVA perdues si des tournages partent) : **{f(I5['culture']['2032'],2)} Md€** dès 2030 (moitié
en 2029).

**Outre-mer [D].** Trois dispositifs (codes 210325, 320136, 210322 ; réalisé 2025) :
{f(PAR['niches_1812']['outre_mer_is_Md'],3)} Md€, moitié en 2028, en entier dès 2029.

**Autres crédits sectoriels et petites niches [D].** {f(I7['totaux']['N'],3)} Md€ (prévision 2027), sans décote, moitié en 2029, en
entier dès 2030. Dont {f(I7['dont_sous_echeance'],3)} Md€ de crédits à échéance légale proche (industrie verte, agriculture
biologique, haute valeur environnementale) : le gain suppose qu'ils auraient été reconduits.

**Boîte à brevets [D/H].** Les revenus nets de brevets sont taxés à 10 % au lieu de 25 % (CGI art. 238) : coût
{f(I7['boite_brevets']['statique'],3)} Md€ prévu pour 2026 (réalisé 2025 : {f(I7['boite_brevets']['realise_2025'],3)} ; 2027 non chiffré).
Ces revenus sont mobiles : on n'en compte que la moitié [H], **{f(I8['brevets']['2032'],2)} Md€** dès 2029. Aucune évaluation
publique récente n'a été trouvée (rapport du Sénat n° 808, 2025 : régime non évalué depuis 2019) ; la recherche
empirique européenne (Gaessler, Hall et Harhoff, 2021) trouve un effet sur la localisation des brevets, pas sur la
recherche.

## 3.6 L'inventaire des 84 niches de l'impôt sur les bénéfices

Classement de toutes les dépenses fiscales des codes 20 à 32 du tome II (montant 2027, sinon dernier connu, Md€). Les {len(I7['lignes'])-sum(1 for l in I7['lignes'] if l['montant']>0)} niches sans montant chiffré ne sont pas listées.
""")
CATS = [("A", "Supprimées dans ce bloc"), ("N", "Nouvelles suppressions"), ("X", "Boîte à brevets (supprimée) et taxe au tonnage (gardée)"),
        ("P3", "Comptées dans la partie III du rapport"), ("L", "Logement, hors champ"), ("S", "Organismes et transparence, hors champ"),
        ("E", "Éteintes ou en extinction")]
for cat, titre in CATS:
    L = [l for l in sorted(I7["lignes"], key=lambda l: -l["montant"]) if l["categorie"] == cat]
    w(f"\n**{titre} : {f(I7['totaux'][cat],3)} Md€.**\n")
    w(tab(["Code", "Dépense", "Md€"], [[l["code"], (l["titre"][:95] + "…" if len(l["titre"]) > 95 else l["titre"]), f(l["montant"], 3)] for l in L if l["montant"] > 0],
          ["l", "l", "r"]))
w(f"""
Le classement suit trois règles : une niche n'est comptée qu'une fois (ici ou en partie III) ; les régimes de
transparence (SIIC, SPPICAV, organismes sans but lucratif) et le logement social sont hors champ, parce que l'impôt y
est payé ailleurs ou relève d'une autre politique ; les dispositifs éteints ne rapportent rien à supprimer. La note du
programme qui qualifie la boîte à brevets de « gardée » date d'avant la décision du 18/12 au soir : elle est supprimée
dans le chiffrage (is8).

## 3.7 Tableau annuel du bloc (Md€ de 2025)
""")
rows = [("Déduction immédiate de la moitié", lambda a: I5["deduction"][a] + B[a]["is_deduction_des_2028"]),
        ("Pertes revalorisées", lambda a: B[a]["is_revalorisation_deficits"]),
        ("Taux réduit et crédits culture", lambda a: I5["taux_reduit"][a] + I5["culture"][a]),
        ("Crédit d'impôt recherche (hors partie III)", lambda a: B[a]["cir_tiers_restant"]),
        ("Niches outre-mer", lambda a: B[a]["is_outre_mer"]),
        ("Autres crédits sectoriels", lambda a: B[a]["is_niches_sectorielles"]),
        ("Boîte à brevets", lambda a: B[a]["is_boite_brevets"]),
        ("Fin de la contribution exceptionnelle", lambda a: B[a]["is_fin_surtaxe"]),
        ("Fin de la contribution sociale de 3,3 %", lambda a: B[a]["is_fin_csb"]),
        ("**Total**", lambda a: sum(B[a][k] for k in IS_CLES))]
w(tab([""] + ANS[1:], [[lib] + [f(fn(a), 2, True) for a in ANS[1:]] for lib, fn in rows]))
w(f"""
**Sensibilités.** Si 100 % des achats étaient faits par des sociétés imposables, le coût de 2029 passerait de
{f(-d50['2029'])} à {f(-d50['2029']/0.75)} Md€. Compter le coût entier de la boîte à brevets ajouterait
{f(I8['brevets']['2032'],2)} Md€. Calculé sur le coût exécuté de 2025 (7,273), le reliquat du crédit d'impôt recherche vaudrait
{f((vm('200302','r2025')-5.2)*0.8,2)} Md€. Le taux réduit vaudrait 3,1 au lieu de 2,8 Md€ au calcul direct. Les pertes coûtent de
{f(PAL['grille']['C25_a2'],1)} à {f(PAL['grille']['C40_a6'],1)} Md€ selon le volume et l'attente.
""")

# ------------------------------------------------------------------ 4. PFU
assert not P5["livrets_dans_assiette"], "le texte de la partie 4 est écrit pour le scénario central sans les livrets"
R = P5["resultats"]["sans_livrets"]          # scénario central : livrets hors de l'assiette
RV = P5["resultats"]["lep_garde"]            # variante : livrets A, bleu, LDDS et jeune dans l'assiette, LEP gardé
VAR = P5["variante_avec_livrets"]
TV = 100 * VAR["taux"]
Ll = {l["cle"]: l for l in P5["lignes"]}
w(f"""# 4. Revenus de l'épargne : un seul taux, plus bas

## 4.1 Ce que fait la réforme

Les produits de l'assurance-vie (fin du taux de 7,5 % et de l'abattement après huit ans), les revenus et gains de
l'épargne salariale, les plans d'épargne populaire et quelques régimes résiduels passent au prélèvement forfaitaire
unique (PFU), par cinquièmes de 2028 à 2032 [C]. Ce que cela rapporte finance une baisse du taux pour tous les
épargnants, de 31,4 % à {f(TP,0)} % [C]. Les livrets réglementés (A, bleu, de développement durable, jeune) restent hors de
l'assiette dans le scénario central, dans l'attente d'un arbitrage sur l'épargne réglementée et ses emplois ; une
variante les y fait entrer et ramène le taux à {f(TV,0)} % (4.5). Gardés dans les deux cas : le livret d'épargne populaire
(LEP) ; le PEA, fusionné avec le PEA-PME en une enveloppe de 150 000 € réservée aux entreprises européennes, cotées ou
non, sans les fonds qui répliquent par contrat d'échange un indice hors d'Europe ; le plan d'épargne retraite et
l'épargne logement, inchangés. Le chiffrage antérieur au 19/12/2026 retenait 27 % avec les livrets.

## 4.2 La règle

Les avantages supprimés rapportent $\\Delta R$ au taux d'aujourd'hui. On rend $\\Delta R$ en baissant la part « impôt » du
PFU (12,8 %) de $\\Delta i = \\Delta R / B$, où $B$ est l'assiette élargie qui paiera le nouveau taux. Les prélèvements
sociaux gardent leurs taux de 2026 (18,6 % depuis la LFSS 2026 ; 17,2 % sur l'assurance-vie, l'épargne logement et le
PEP) [D]. Ne sont pas comptés comme recette nouvelle : les revenus déjà au PFU (assurance-vie de moins de huit ans,
épargne logement ouverte depuis 2018, gains des PER), les prélèvements sociaux déjà payés, l'entrée de l'intéressement
et de la participation (comptée dans la réforme de l'impôt sur le revenu, dépense 120108), la déduction des versements
sur un PER (report d'impôt).

## 4.3 Les lignes

""")
w(tab(["Ligne", "Assiette $B$", "Recette $\\Delta R$", "Statut", "Calcul"],
      [["Revenus déjà au PFU (dividendes, intérêts, plus-values)", f(P5["donnees"]["base_pfu_actuelle"], 2), "—", "D/H", "79,6 Md€ déclarés en 2024 (cases 2042) × 1,03"]]
      + [[l["libelle"], f(l["assiette"], 2), f(l["recette_taux_actuel"], 2), l["statut"], l["calcul"]] for l in P5["lignes"] if l["cle"] not in ("lep", "livrets")]
      + [["**Total du scénario central (sans les livrets)**", f(R["base"], 2), f(R["recette"], 2), "K", ""]]
      + [["Variante : " + l["libelle"], f(l["assiette"], 2), f(l["recette_taux_actuel"], 2), l["statut"], l["calcul"]] for l in P5["lignes"] if l["cle"] == "livrets"]
      + [["**Total de la variante (livrets compris, LEP gardé)**", f(RV["base"], 2), f(RV["recette"], 2), "K", ""]],
      ["l", "r", "r", "l", "l"]))
w(f"""
**Pourquoi les livrets feraient les deux tiers de la recette de la variante [D/H/K].** Encours fin 2025 (Banque de France) : livret A et
bleu {f(P5['donnees']['encours_livret_a_bleu'],0)} Md€, LDDS {f(P5['donnees']['encours_ldds'],0)} Md€. Taux du livret A :
{f(100*P5['donnees']['taux_livret_a'],1)} % depuis le 1er août 2026, supposé maintenu [H]. Intérêts : 605 × 1,7 % = 10,3 Md€ (10,4 avec
le livret jeune), qui échappent aujourd'hui à l'impôt *et* aux prélèvements sociaux : taxés à 31,4 %, ils rapporteraient
{f(Ll['livrets']['recette_taux_actuel'],2)} Md€. Le coût publié de ces exonérations n'est que de
{f(sum(vm(c) for c in ('140102','140103','140104','140106')),2)} Md€ en 2027 : il ne compte que l'impôt, au taux marginal des détenteurs.

**Assurance-vie, contrôle [D/K].** Produits des contrats de plus de huit ans déclarés en 2024 (cases 2CH, 2DH, 2UU),
portés en 2025 : {f(P5['donnees']['av_produits_plus8'],2)} Md€. S'ils n'étaient pas taxés du tout, les passer à 12,8 % rapporterait
{f(P5['av_calcul_direct'][1],2)} Md€ ; s'ils l'étaient tous à 7,5 %, {f(P5['av_calcul_direct'][0],2)}. Le coût publié,
{f(Ll['assurance_vie']['recette_taux_actuel'],2)}, est entre les deux et c'est lui qui est retenu. Les contrats de moins de huit ans
({f(P5['donnees']['av_produits_moins8'],2)} Md€) entrent dans l'assiette, sans recette nouvelle.

**Lignes tirées d'un coût [H].** Pour l'épargne salariale, le PEP et les régimes résiduels, seul le coût publié est
connu ; l'assiette est estimée par coût / 12,8 %. Avec coût / 30 %, le taux exact de la variante serait {f(P5['sensibilites']['épargne salariale, PEP, autres : assiette = coût / 30 %']['pfu'],2)} % au lieu de {f(RV['pfu'],2)} %.

**Épargne logement d'avant 2018 [H].** Rien n'est compté : l'exonération des PEL s'arrête à douze ans et tous les plans
d'avant 2018 l'atteignent en 2029 ; le CEL n'est pas isolé dans le coût publié.

## 4.4 Le résultat

**Scénario central, sans les livrets [K].** Baisse à recettes constantes : $\\Delta i$ = {f(R['recette'],2)} / {f(R['base'],2)} = {f(R['baisse_points'],2)} points, d'où
un taux exact de **{f(R['pfu'],2)} %** (part impôt {f(R['part_ir'],2)} %). Retenu : **{f(TP,0)} %** [C] ; la baisse de {f(31.4-TP)} point coûte
{f((31.4-TP)/100*R['base'],2)} Md€ sur l'assiette élargie et laisse {f(P5['marge_taux_retenu'],2)} Md€ par an. Le taux baisse au rythme où s'éteignent
les avantages :
""")
w(tab(["", "2027", "2028", "2029", "2030", "2031", "2032"],
      [["Taux du PFU (%)"] + [f(P5["pfu_par_annee"][a], 1) for a in ("2027", "2028", "2029", "2030", "2031", "2032")],
       ["Solde (Md€)"] + [f(P5["trajectoire_solde"][a], 2, True) for a in ("2027", "2028", "2029", "2030", "2031", "2032")]]))
w(f"""
**Partage entre administrations [K].** Les placements du scénario central paient déjà les prélèvements sociaux : la
recette nouvelle et la baisse du taux portent toutes deux sur la part impôt (12,8 → {f(P5['pea_avantage_points']['réforme'],1)} %), donc sur
l'État ; la sécurité sociale n'est pas touchée.

**Effets voulus ou acceptés [K].** Un bénéfice distribué paie au total $25 + 75 \\times 0{{,}}{TP:.0f}$ = {f(P5['benefice_distribue']['réforme'])} % au lieu de
$25 + 75 \\times 0{{,}}314$ = 48,6 % ({f(25+0.75*(TP+4))} % au sommet avec la contribution sur les hauts revenus). L'avantage du PEA, qui ne
porte que sur l'impôt, passe de 12,8 à {f(P5['pea_avantage_points']['réforme'],1)} points. Le recentrage du PEA sur l'Europe
n'est pas chiffré : les fonds éligibles qui répliquent un indice hors d'Europe gèrent plus de 30 Md€ toutes enveloppes
confondues (L'Agefi cité par Meilleurtaux, avril 2026, non vérifié à la source).

## 4.5 Variante : les livrets dans l'assiette, taux à {f(TV,0)} %

Si les intérêts des livrets A, bleu, de développement durable et jeune entraient dans l'assiette (LEP gardé), la recette
nouvelle passerait de {f(R['recette'],2)} à {f(RV['recette'],2)} Md€ et l'assiette de {f(R['base'],2)} à {f(RV['base'],2)} Md€ : $\\Delta i$ = {f(RV['recette'],2)} / {f(RV['base'],2)} =
{f(RV['baisse_points'],2)} points, soit un taux exact de **{f(RV['pfu'],2)} %** (part impôt {f(RV['part_ir'],2)} %). À **{f(TV,0)} %** [C], il resterait
{f(VAR['marge'],2)} Md€ par an ; garder {f(TP,0)} % avec les livrets laisserait {f(VAR['marge_au_taux_retenu'],2)} Md€. Si le LEP entrait aussi : taux exact de
{f(P5['resultats']['lep_supprime']['pfu'],2)} %. Un bénéfice distribué paierait alors {f(VAR['benefice_distribue'],1)} % ({f(25+0.75*(TV+4))} % avec la contribution sur les hauts
revenus) et l'avantage du PEA tomberait à {f(TV-18.6)} points.

**Sensibilité au taux du livret A** (taux exact de la variante) : à 1,5 %, {f(P5['sensibilites']['livret_A_1,5 %']['pfu'],2)} % ; à 2,5 %,
{f(P5['sensibilites']['livret_A_2,5 %']['pfu'],2)} % ; à 3 %, {f(P5['sensibilites']['livret_A_3 %']['pfu'],2)} %. Aucun effet de comportement n'est
chiffré : si une partie de l'épargne des livrets partait vers des placements moins taxés, l'assiette se réduirait et le
taux exact monterait.

**Partage entre administrations dans la variante [K].** La baisse porte sur l'impôt (État) ; la recette nouvelle vient
pour {f(P5['partage']['securite_sociale'],2)} Md€ des prélèvements sociaux sur les livrets (sécurité sociale). Au taux exact, l'ensemble est
neutre, mais l'État perd {f(-P5['partage']['etat'],2)} Md€ et la sécurité sociale les gagne, sauf transfert ; à {f(TV,0)} %, l'État perd
{f(P5['partage']['securite_sociale']-VAR['marge'],2)} Md€. La variante n'est pas dans le bouclage.
""")

# ------------------------------------------------------------------ 5. bouclage
w("""# 5. Le bouclage année par année

Somme des blocs (Md€ de 2025, années d'encaissement ; + = recette pour les administrations publiques). Le nouvel impôt sur
le revenu est neutre par construction ; la ligne « revenu » ne contient que les heures supplémentaires.
""")
blocs = [("Revenu (heures supplémentaires)", lambda a: B[a]["heures_sup_cotisations"] + B[a]["ir_financement_externe"]),
         ("Foncier", lambda a: B[a]["foncier_taxe_sol"] + B[a]["foncier_dmto"] + B[a]["foncier_autres"]),
         ("Impôt sur les sociétés", lambda a: sum(B[a][k] for k in IS_CLES)),
         ("Épargne", lambda a: B[a]["pfu_assiette_large"]),
         ("**Solde**", lambda a: B[a]["solde"]),
         ("Réserve plus-values au décès (hors solde)", lambda a: B[a]["reserve_plus_values"])]
w(tab([""] + ANS, [[lib] + [f(fn(a), 2, True) for a in ANS] for lib, fn in blocs]))
cal = B5["calendriers"]
w(f"""
Le foncier monte en trois marches de 2028 à 2030 ; en 2027, des acheteurs attendent la baisse des droits. La déduction
immédiate coûte surtout en 2029 : c'est l'année faible du chiffrage ({f(B['2029']['solde'],1,True)} Md€). Le retour à 25 % pour tous
(fin de la contribution exceptionnelle et de la contribution sociale) retire {f(-B['2032']['is_fin_surtaxe']-B['2032']['is_fin_csb'],1)} Md€ chaque année à partir de 2028 : sans lui, le solde serait de {f(B['2032']['solde']-B['2032']['is_fin_surtaxe']-B['2032']['is_fin_csb'],1,True)} Md€ en 2032.

**Calendriers fonciers [C].** Solde du calendrier B (dix paliers) : {f(cal['B']['annuel']['2029']['solde'],2,True)} en 2029,
{f(cal['B']['annuel']['2032']['solde'],2,True)} en 2032, {f(cal['B']['annuel']['2040']['solde'],2,True)} en 2040 ; calendrier C (vingt paliers) :
{f(cal['C']['annuel']['2029']['solde'],2,True)}, {f(cal['C']['annuel']['2032']['solde'],2,True)}, {f(cal['C']['annuel']['2040']['solde'],2,True)}. Avec 100 % des
achats faits par des sociétés imposables, le solde de 2029 du calendrier A tomberait à
{f(B['2029']['solde']+d50['2029']/0.75*0.25,1,True)} Md€.

**Réserve des plus-values au décès.** La partie III propose que les héritiers reprennent le prix d'acquisition initial
et paient l'impôt sur la plus-value à la revente. Sa recette dépend du taux du PFU : la réserve, hors solde, est réduite
dans le rapport {f(TP,0)}/31,4 ({f(B['2040']['reserve_plus_values'],2)} Md€ en 2040).
""")

# ------------------------------------------------------------------ 6. interactions
cout_liv = sum(vm(c) for c in ("140102", "140103", "140104", "140106"))
_Lp = {l["cle"]: l["recette_taux_actuel"] for l in P5["lignes"]}
cout_res = _Lp["pep"] + _Lp["autres"]
cout_ep = _Lp["assurance_vie"] + _Lp["epargne_salariale"] + cout_res + vm("140101")
w(f"""# 6. Interactions, doubles comptes et récapitulatif

## 6.1 Avec la partie III du rapport

- **Crédit d'impôt recherche** : supprimé en entier ; 5,2 Md€ comptés en partie III, le reste ici
  ({f(B['2032']['cir_tiers_restant'],2)} Md€ après décote). Pas de double compte tant que la somme reste égale au coût total.
- **Mécénat, zonages, crédit famille, Corse** : {f(I7['totaux']['P3'],3)} Md€ de niches de l'impôt sur les sociétés comptées en
  partie III ; rien ici. Un zonage créé en 2027 (code 220110, 0,013 Md€) est compté ici : à retirer si la partie III l'ajoute.
- **Plus-values au décès** : leur recette baisse d'environ {f(100*(1-TP/31.4),0)} % avec le PFU à {f(TP,0)} % ({f(TP,0)}/31,4 = {f(TP/31.4,2)}).
- **Impôts de production** : ils sont déduits du bénéfice ; les supprimer augmente le bénéfice imposable. Chaque
  milliard supprimé rend environ 0,19 Md€ d'impôt sur les sociétés (25 % × 75 % de sociétés imposables [H]). Non compté
  ici ; à compter une fois, en partie III, en net.

## 6.2 Avec la réforme de l'impôt sur le revenu

- **Épargne salariale** : l'exonération à l'entrée de l'intéressement, de la participation et de l'abondement
  ({f(vm('120108','r2025'),2)} Md€, dépense 120108) est comptée dans le nouvel impôt sur le revenu ; celle des revenus et gains des
  plans ({f(Ll['epargne_salariale']['recette_taux_actuel'],2)} Md€, dépenses 140109 et 150701), dans l'épargne.
- **Épargne retraite** : la déduction des versements est gardée (report d'impôt, la sortie est imposée).
- **Crédits communs à l'impôt sur le revenu et à l'impôt sur les sociétés** (agriculture biologique, métiers d'art…) :
  comptés en entier dans l'impôt sur les sociétés ; la liste des niches de l'impôt sur le revenu ne les reprend pas.
- **Option pour le barème** des revenus du capital : non simulée ; la part impôt du PFU ({f(P5['pea_avantage_points']['réforme'],1)} %) reste au-dessus du
  premier taux du barème (8 %).

## 6.3 Entre les blocs

- **Taxe sur le sol et impôt sur les sociétés** : la déductibilité ({f(-FO['2032']['deductibilite_is_ir'])} Md€) est déjà dans le bloc foncier.
- **Brevets et déduction** : la suppression de la boîte à brevets ({f(I8['brevets']['2032'],2)} Md€ par an comptés) finance le
  démarrage de la déduction à 50 % dès 2028, mais pas en 2029.
- **Anciens suramortissements** de 40 % : ils s'éteignent seuls ; rien n'est compté.
- **Partage entre administrations** : la baisse des droits de mutation prive les départements et les communes de la
  moitié de cette recette ; le partage du produit de la taxe sur le sol n'est pas fixé. L'épargne ne déplace rien dans le
  scénario central ; dans la variante avec les livrets, {f(P5['partage']['securite_sociale'],1)} Md€ passeraient de l'État à la sécurité sociale.

## 6.4 Récapitulatif : assiettes touchées et niches supprimées

| Impôt | Assiette avant → après | Niches supprimées : coût publié | Compté dans le solde |
|---|---|---:|---:|
| IR, CSG, CRDS | revenus après cotisations : {f(IRF['base'],0)} Md€ sans quotients ni abattements ; taux actuels {f(IRF['recette_bareme_actuel'])} Md€ → {f(besoin)} | dérogations nettes {f(IRF['recette_bareme_actuel']-besoin)} Md€ (dont emploi à domicile 6,88, abattement pensions 5,35, participation 3,08) | 0 (rendu en taux) ; heures sup. +{f(B['2032']['heures_sup_cotisations'],1)} |
| Foncier | sol {f(Ssol,0)} Md€ (→ {f(Ssol*r/(r+t),0)} après capitalisation) | moitié des droits de mutation {f(-FO['2032']['dmto'],1)} Md€ | +{f(FO['2032']['net'],1)} (2032) |
| Impôt sur les sociétés | bénéfices imposables 287 Md€ (2025) | 13,5 Md€ (CIR 7,38, taux réduit 2,8, brevets 1,55, culture 0,61, outre-mer 0,65, autres 0,51) | +7,0 à terme, moins déduction et pertes |
| Épargne | revenus au PFU {f(P5['donnees']['base_pfu_actuelle'],1)} → {f(R['base'],1)} Md€ | {f(cout_ep,2)} Md€ (assurance-vie {f(_Lp['assurance_vie'],2)}, épargne salariale {f(_Lp['epargne_salariale'],2)}, PEP et résiduels {f(cout_res,2)}, épargne logement {f(vm('140101'),2)}) ; livrets {f(cout_liv,2)} dans la variante seulement | +{f(P5['marge_taux_retenu'],1)} (recette {f(R['recette'],2)}, baisse du taux {f((31.4-TP)/100*R['base'],2)}) |
""")

# ------------------------------------------------------------------ 7. non chiffré, sources, programmes
w("""# 7. Ce qui n'est pas chiffré, sources et programmes

## 7.1 Ce qui n'est pas chiffré

Qui gagne et qui perd au nouvel impôt sur le revenu, au-delà de quelques ménages types (effort net des retraités,
couples à un seul revenu) ; le gain d'efficacité des taux marginaux plus bas ; la baisse de la recherche après la
suppression du crédit d'impôt recherche ; la reprise des ventes immobilières et la mobilité ; l'investissement
supplémentaire dû à la déduction immédiate ; le recentrage européen du PEA ; l'assurance-vie au décès (les gains d'un
contrat transmis ne paient jamais l'impôt sur le revenu ; relève des droits de succession) ; le lissage optionnel des
revenus irréguliers ; le minimum vieillesse calculé sur la pension nette du nouvel impôt.

## 7.2 Sources principales

DGFiP : IRCOM 2024 ; cases de la déclaration 2042 des revenus 2024 ; *Statistiques* n° 51 (impôt sur les sociétés,
exercice 2025) et n° 53 (impôt sur le revenu 2025). Commission des comptes de la sécurité sociale, octobre 2026.
*Voies et moyens*, tome II, PLF 2026 et PLF 2027. Insee : comptes nationaux 2025 (tableaux 3.217, 8.200, 8.212). Banque
de France : épargne réglementée 2025. Arrêté du 28/07/2026 (taux du livret A). LFSS 2026. Conseil des prélèvements
obligatoires, rapport particulier n° 2 (2024). OFGL, droits de mutation 2025. Assemblée nationale, commission des
finances, compte rendu du 18/10/2024. Sénat, rapport n° 808 (2024-2025). Bérard et Trannoy (2018). Gaessler, Hall et
Harhoff (2021).

## 7.3 Programmes

Chemins relatifs à `fiscalite/note8p/` (dépôt `Projets-annexes`), sauf `simulation_is.py`, rangé dans `fiscalite/is/`. Chaque programme se relance par `python3 note8p/<chemin>` depuis `fiscalite/`, dans l'ordre du tableau ; `bouclage5.py` relit toutes les sorties précédentes.

| Programme | Rôle | Entrées | Sorties |
|------------------------------|--------------------|-------------------|--------------------|
| ir_simple/ir_simple.py | foyers types depuis l'IRCOM, recette à trouver, niches | IRCOM, cases 2042, Voies et moyens, CCSS | `ir_simple/sorties/ir_simple.json`, `niches.csv` |
| ir_simple/ir_lisse_final.py | barème lissé : $y_{1/2}$, abattement par enfant | ir_simple | `ir_lisse_final.json` |
| ir_simple/note_report.py | chiffres du barème repris dans les textes | ir_lisse_final | `note_report.json` |
| calculs/ircsg4_modele.py | modèle IR-CSG antérieur ; le bouclage n'en lit qu'une ligne, nulle après ajustement (recette constante) | IRCOM, CPO | `sorties/ircsg4.json` |
| calculs/foncier3_calculs.py | taxe sur le sol, droits de mutation, trajectoires, calendriers | modèle communal `foncier/`, Insee, DVF | `sorties/foncier3.json` |
| ../is/simulation_is.py | modèle des achats et des plans d'amortissement | Insee 8.212 | (module) |
| calculs/is4_reforme.py, calculs/is5_variantes.py | déduction immédiate, taux réduit, culture | simulation_is, DGFiP n° 51, Voies et moyens | `sorties/is5.json` |
| calculs/pal_calculs.py | pertes revalorisées (et autres calculs de la note) | DGFiP n° 51, OAT 2025 | `sorties/pal.json` |
| calculs/is7_niches.py | inventaire des 84 niches de l'impôt sur les bénéfices | Voies et moyens PLF 2027 | `sorties/is7.json`, `is7.md` |
| calculs/is8_deduction_brevets.py | boîte à brevets et déduction à 50 % dès 2028 | simulation_is | `sorties/is8.json`, `is8.md` |
| calculs/pfu5_assiette_large.py | PFU à recettes constantes | Voies et moyens, cases 2042, Banque de France | `sorties/pfu5.json`, `pfu5.md` |
| calculs/bouclage5.py | somme des blocs, année par année, calendriers | toutes les sorties ci-dessus | `sorties/bouclage5.json`, `bouclage5.txt` |
| fiches/verif_fiches.py | refait chaque calcul des fiches et le compare aux sorties | sorties | contrôle (arrêt au premier écart) |
| annexe_az/build_annexe.py | génère cette annexe | sorties | `annexe_az/annexe_chiffrages_A_Z.md` |
""")

import re  # noqa: E402
texte = "\n".join(md) + "\n"
texte = re.sub(r"(?<=\d) (?=\d{3}(?!\d))", "\u00a0", texte)   # espaces des milliers insécables (1 807, 19 179)
(ICI / "annexe_chiffrages_A_Z.md").write_text(texte, encoding="utf-8")
print("écrit", ICI / "annexe_chiffrages_A_Z.md")
