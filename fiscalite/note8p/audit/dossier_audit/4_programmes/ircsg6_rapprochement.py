"""Bloc IR-CSG v8 (décembre 2026) : rapprochement de l'assiette et des recettes du modèle avec les sources.

Question posée (relecture du coauteur) : le modèle reconstruit-il la bonne base taxable, et retombe-t-il sur les bons
montants d'IR et de CSG ? Lancer depuis fiscalite/ :
    python3 note8p/calculs/ircsg6_rapprochement.py
Sortie : note8p/sorties/ircsg6_rapprochement.md (et .json).

Sources (toutes lues dans les documents, rien de mémoire) :
- DGFiP, tableaux statistiques de l'impôt sur le revenu (impots.gouv.fr/impot-sur-le-revenu) : « répartition des
  revenus catégoriels déclarés entre imposés et non imposés », revenus 2024 (donnees/dgfip_revenus_categoriels_2024.csv)
  et « nombre de foyers et montant de l'impôt net par taux marginal », revenus 2024
  (donnees/dgfip_foyers_par_taux_marginal_2024.csv) ;
- DGFiP Statistiques n° 53, « L'impôt sur le revenu 2025 », novembre 2026, tableaux 1 à 3 et graphique 1
  (donnees/dgfip_stat53_*.csv) ;
- Commission des comptes de la sécurité sociale, rapport d'octobre 2026, fiche 1.3 (tableaux 1 à 3) et fiche 1.5
  (tableau 3) : recopiés ci-dessous (CCSS) ;
- totaux par case des déclarations 2042, revenus 2024 (donnees/ir_2042_cases_revenus2024.csv) ; IRCOM 2024.
Statuts : [E] donnée publiée ; [S] calcul sur données publiées ; [H] hypothèse.
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ircsg3_modele as N  # noqa: E402
import ircsg3_droit as DR  # noqa: E402
import ircsg3_cascade as C  # noqa: E402

M = N.M
m, x, v = M.m, M.x, M.v
RACINE = Path(__file__).resolve().parents[2]
OUT = N.SORTIES
assert m.BASE_V8, "ce rapprochement porte sur la version corrigée (IRCSG_BASE=v8)"

# ------------------------------------------------------------------ sources
CAT = pd.read_csv(RACINE / "donnees/dgfip_revenus_categoriels_2024.csv").fillna("")
CASES = pd.read_csv(RACINE / "donnees/ir_2042_cases_revenus2024.csv").set_index("case").montant_eur / 1e9
TMI = pd.read_csv(RACINE / "donnees/dgfip_foyers_par_taux_marginal_2024.csv")


def cat(c, s=None):
    d = CAT[CAT.categorie.str.startswith(c)]
    if s is not None:
        d = d[d.sous_categorie.str.startswith(s)]
    return float(d.montant_Md.sum())


def cases(*prefixes):
    return float(sum(CASES.get(k, 0.0) for k in prefixes))


# DGFiP Statistiques n° 53 [E] : niveaux de 2025 (tableaux 2 et 3), variations de 2025 (graphique 1)
IR25 = dict(bareme=101.704, hors_bareme=8.43, cehr=1.39, cdhr=0.623, rici=19.609)
VAR25 = dict(total=0.921, bareme=2.827, hors_bareme=-1.822, cehr=-0.548, autres=-0.014, rici=0.144)
TOTAL24 = float(x.ir.sum())                                   # IRCOM 2024 = impôt total net de la DGFiP (91,719)
IR24 = dict(bareme=IR25["bareme"] - VAR25["bareme"], hors_bareme=IR25["hors_bareme"] - VAR25["hors_bareme"],
            cehr=IR25["cehr"] - VAR25["cehr"], cdhr=0.0, rici=IR25["rici"] - VAR25["rici"])
IR24["autres"] = TOTAL24 - IR24["bareme"] - IR24["hors_bareme"] - IR24["cehr"] + IR24["rici"]
IR25["autres"] = IR24["autres"] + VAR25["autres"]
for d in (IR24, IR25):
    d["total"] = d["bareme"] + d["hors_bareme"] + d["cehr"] + d["cdhr"] + d["autres"] - d["rici"]
    d["bareme_net"] = d["bareme"] - d["rici"]
# revenus déclarés nets par catégorie, DGFiP Statistiques n° 53, tableau 1 [E] (2024, 2025)
T1 = {"Traitements et salaires": (934.294, 949.081), "Pensions et rentes": (401.179, 414.228),
      "Revenus de capitaux mobiliers": (69.932, 60.933), "Bénéfices non commerciaux": (52.603, 54.802),
      "Revenus fonciers": (28.259, 25.899), "Bénéfices industriels et commerciaux": (26.361, 25.964),
      "Revenus divers (dont plus-values)": (23.704, 17.457), "Bénéfices agricoles": (6.682, 5.126)}
# CCSS, octobre 2026 [E] : CSG brute par assiette, tous affectataires (M€) : 2024, 2025
CCSS = {"activite": (108175, 110670), "prive": (72183, 73673), "public": (19833, 19998), "independants": (12189, 12756),
        "autres_activite": (3970, 4243), "remplacement": (27353, 28259), "retraites": (24812, 25439),
        "chomage": (561, 560), "capital": (17627, 17590), "patrimoine": (6899, 7438), "placement": (10728, 10153)}
CRDS_2025_CN = 9.270                                           # CRDS totale, comptes nationaux 2025 (Insee) [E]

L, J = [], {}


def p(s=""):
    L.append(re.sub(r"(?<=\d)\.(?=\d)", ",", s))        # virgule décimale


def f1(a):
    return f"{a:,.1f}".replace(",", " ")


def f2(a):
    return f"{a:+,.1f}".replace(",", " ")


# ================================================================== 1. assiette (revenus 2024)
etr_sal = float(x.sal_ircom.sum() - x.sal.sum() - x.ger.sum() - x.cho.sum())
etr_pens = float(x.pens_ircom.sum() - x.pens.sum())
nets = {k: T1[k][0] for k in T1}
ind_src = nets["Bénéfices non commerciaux"] + nets["Bénéfices industriels et commerciaux"] + nets["Bénéfices agricoles"]
loy_src = nets["Revenus fonciers"]
hb_src = cat("REVENUS DE CAPITAUX") + cat("PLUS-VALUES", "plus et moins-values (autres") + cat("PLUS-VALUES", "plus et moins-values professionnelles à long") + cases("3VZ")
charges = dict(pensions_alimentaires=cases("6EL", "6EM", "6GP", "6GU", "6GI", "6GJ"), csg_deductible=cases("6DE"),
               deductions_diverses=cases("6DD"), deficits_globaux=cases("6FA", "6FB", "6FC", "6FD", "6FE", "6FL"),
               deficit_foncier_revenu_global=cases("4BC"))
frais_reels = cases("1AK", "1BK", "1CK", "1DK")
p("# Fusion IR-CSG : le modèle reconstruit-il la bonne assiette et les bons montants ?")
p()
p("Version corrigée de décembre 2026 (`IRCSG_BASE=v8`). Produit par `note8p/calculs/ircsg6_rapprochement.py`. "
  "Statuts : [E] donnée publiée, [S] calcul sur données publiées, [H] hypothèse.")
p()
p("## 1. L'assiette : revenus de 2024, Md€")
p()
p("| Catégorie | Source | Modèle | Écart | Traitement dans le modèle |")
p("|---|---:|---:|---:|---|")
rows = [
    ("Salaires soumis à la CSG (y c. heures supplémentaires exonérées et salariés des particuliers)",
     cases("1AJ", "1BJ", "1CJ", "1DJ") + cases("1GH", "1HH", "1IH", "1JH") + cases("1AA", "1BA", "1CA", "1DA"), float(x.sal.sum()),
     "IR au barème + CSG d'activité ; dans l'impôt fusionné"),
    ("Rémunérations des gérants et associés (cases 1GB, 1HB)", cases("1GB", "1HB", "1IB", "1JB"), float(x.ger.sum()), "idem"),
    ("Chômage, préretraites (« autres revenus imposables », 1AP…)", cases("1AP", "1BP", "1CP", "1DP"), float(x.cho.sum()),
     "IR au barème ; CSG au taux effectif ; dans l'impôt fusionné"),
    ("Salaires de source étrangère exonérés ou ouvrant droit à un crédit égal à l'impôt français (1AF…)",
     cases("1AF", "1BF", "1CF", "1DF"), etr_sal - float(x.etr.sum()),
     "hors assiette (ni CSG française, ni IR net : crédit d'impôt) ; retirés dans la même proportion à tous les niveaux de revenu [H]"),
    ("Salaires de source étrangère imposables au barème en France (1AG à 1DG ; réintégrés, décision du 17/12/2026)",
     cases("1AG", "1BG", "1CG", "1DG"), float(x.etr.sum()),
     "IR au barème, sans CSG ni CRDS françaises ; dans l'impôt fusionné ; répartis comme les salaires [H]"),
    ("Pensions soumises à la CSG (1AS…, invalidité 1AZ…)", cases("1AS", "1BS", "1CS", "1DS", "1AZ", "1BZ", "1CZ", "1DZ"), float(x.pens.sum()),
     "IR au barème + CSG des pensions ; dans l'impôt fusionné"),
    ("Autres pensions (source étrangère, pensions alimentaires reçues, rentes)", cat("PENSIONS") - cases("1AS", "1BS", "1CS", "1DS", "1AZ", "1BZ", "1CZ", "1DZ"), etr_pens, "hors assiette du modèle"),
    ("Bénéfices des indépendants (BIC, BNC, BA) et revenus fonciers, nets", ind_src + loy_src, float(x.ind.sum()),
     "IR au barème + CSG ; dans l'impôt fusionné ; obtenus par solde (voir ci-dessous)"),
    ("Revenus hors barème : capitaux mobiliers, plus-values", hb_src, float(x.capital.sum()),
     "PFU et autres taux proportionnels ; **hors** de l'impôt fusionné"),
]
for lib, s_, mo, tr in rows:
    if tr.startswith("hors assiette"):
        p(f"| {lib} | {f1(s_)} | exclus | | {tr} |")
    else:
        p(f"| {lib} | {f1(s_)} | {f1(mo)} | {f2(mo - s_)} | {tr} |")
J["assiette_2024"] = [dict(categorie=a, source=b, modele=c) for a, b, c, d in rows]
p()
p(f"Sources : cases des déclarations 2042 (revenus 2024) pour les salaires, gérants, chômage et pensions ; DGFiP "
  f"Statistiques n° 53, tableau 1, pour les bénéfices et revenus fonciers nets (BNC {f1(nets['Bénéfices non commerciaux'])}, "
  f"BIC {f1(nets['Bénéfices industriels et commerciaux'])}, BA {f1(nets['Bénéfices agricoles'])}, fonciers {f1(loy_src)}) ; tableau "
  f"des revenus catégoriels de la DGFiP pour les revenus hors barème (capitaux mobiliers {f1(cat('REVENUS DE CAPITAUX'))}, "
  f"plus-values mobilières {f1(cat('PLUS-VALUES', 'plus et moins-values (autres'))}, plus-values professionnelles à long terme "
  f"{f1(cat('PLUS-VALUES', 'plus et moins-values professionnelles à long'))}) et case 3VZ (plus-values immobilières {f1(cases('3VZ'))}).")
p()
p("**Ce que le tableau montre.**")
p()
p(f"- Salaires, gérants, chômage, pensions : le modèle part de l'IRCOM (salaires {f1(float(x.sal_ircom.sum()))}, pensions "
  f"{f1(float(x.pens_ircom.sum()))}) et le répartit selon les cases 2042. Les écarts sont inférieurs à 1 %.")
p(f"- Revenus hors barème : {f1(hb_src)} Md€ [E]. L'ancienne version en retenait 90, en oubliant notamment les plus-values "
  f"avant abattement (case 3UA, {f1(cases('3UA'))} Md€). Les 10 Md€ manquants étaient donc comptés, à tort, parmi les revenus "
  f"au barème des foyers les plus aisés. Corrigé.")
p(f"- Indépendants et loyers : le modèle ne les observe pas par tranche de revenu. Il les obtient par solde : revenu fiscal "
  f"de référence − 90 % des salaires et pensions − revenus hors barème = {f1(float(x.ind.sum()))} Md€, contre "
  f"{f1(ind_src + loy_src)} Md€ déclarés nets. L'écart ({f2(float(x.ind.sum()) - ind_src - loy_src)}) vient des charges que le "
  f"revenu fiscal de référence a déjà déduites et que le solde attribue faute de mieux à ce bloc : pensions alimentaires "
  f"versées {f1(charges['pensions_alimentaires'])}, CSG déductible {f1(charges['csg_deductible'])}, déficits "
  f"{f1(charges['deficits_globaux'] + charges['deficit_foncier_revenu_global'])}, déductions diverses "
  f"{f1(charges['deductions_diverses'])}, et la part des frais réels ({f1(frais_reels)} Md€ déclarés) qui dépasse la déduction "
  f"de 10 %. **Limite non corrigée** : ce bloc est sous-estimé d'environ 20 Md€ [S], et les frais réels sont en partie "
  f"comptés deux fois (une fois dans ce solde, une fois par le modèle de frais).")
part_loy = (loy_src + T1["Bénéfices non commerciaux"][0] * 0 + 12.052 + 5.801) / (ind_src + loy_src)
p(f"- Dans ce bloc, les revenus du patrimoine imposés au barème (revenus fonciers {f1(loy_src)}, BIC non professionnels "
  f"12,1 dont la location meublée, BNC non professionnels 5,8) pèsent {100 * part_loy:.0f} % [E, n° 53]. Le modèle ne sépare pas "
  f"ces loyers des bénéfices professionnels : il applique à l'ensemble une CSG de 9,2 % sur 1,15 fois le revenu (moyenne de "
  f"1,3 pour les indépendants et de 1,0 pour les loyers [H]) et suppose que 70 % de ce bloc réagit à l'impôt comme un revenu "
  f"du travail [H]. Il rattache aussi tout ce bloc aux foyers d'actifs [H], alors qu'une partie des bailleurs est retraitée.")
p()

# ================================================================== 2. impôt sur le revenu
R24, R25 = M.RECETTES["2024"], M.RECETTES["2025"]
V7 = json.loads((OUT / "ircsg4_v7.json").read_text(encoding="utf-8"))
V8 = json.loads((OUT / "ircsg4.json").read_text(encoding="utf-8"))
p("## 2. L'impôt sur le revenu, Md€")
p()
p("| | Revenus 2024 | Revenus 2025 | Source |")
p("|---|---:|---:|---|")
for lib, k, src in (("Impôt au barème, avant réductions et crédits", "bareme", "n° 53, tableau 2 et graphique 1"),
                    ("− Réductions et crédits d'impôt", "rici", "n° 53, tableau 3"),
                    ("= Impôt au barème net", "bareme_net", "[S]"),
                    ("Impôt hors barème (PFU, taux proportionnels)", "hors_bareme", "n° 53, tableau 2"),
                    ("Contribution exceptionnelle sur les hauts revenus", "cehr", "n° 53, tableau 2"),
                    ("Contribution différentielle (depuis 2025)", "cdhr", "n° 53, tableau 2"),
                    ("Autres impositions", "autres", "solde [S]"),
                    ("**Impôt total net**", "total", "n° 53 ; IRCOM pour 2024")):
    p(f"| {lib} | {IR24[k]:.2f} | {IR25[k]:.2f} | {src} |")
p(f"| Modèle, ancienne version : IR du périmètre | 80,20 | 86,55 | 12,8 % × 90 Md€ retirés ; 2025 = 2024 × 1,079 |")
p(f"| **Modèle corrigé : IR du périmètre** | **{R24['ir']:.2f}** | **{R25['ir']:.2f}** | impôt au barème net mesuré |")
p()
p("**Deux erreurs corrigées.** (1) L'ancienne version retirait de l'impôt total 12,8 % des revenus au PFU (11,5 Md€) et "
  "laissait la CEHR dans l'impôt « au barème », alors même qu'elle la rajoutait ensuite à la recette à remplacer ; la DGFiP "
  f"mesure {IR24['hors_bareme']:.2f} Md€ d'impôt hors barème et {IR24['cehr']:.2f} Md€ de CEHR en 2024. (2) Pour passer à 2025, "
  "elle appliquait la hausse de l'impôt des comptes nationaux (+7,9 %), qui est celle de l'impôt encaissé dans l'année et "
  "comprend le solde de l'impôt sur les revenus financiers exceptionnels de 2024 ; l'impôt au barème net sur les revenus de "
  f"2025 n'a augmenté que de {100 * (IR25['bareme_net'] / IR24['bareme_net'] - 1):.1f} %. L'ancienne cible de 2025 était trop "
  f"haute de {86.55 - IR25['bareme_net']:.1f} Md€.")
p()
p("**Répartition de l'impôt hors barème.** Elle n'est pas publiée par tranche de RFR. Le modèle la répartit comme les revenus "
  "hors barème (convention « mixte »). Contrôle : part dans les 10 %, 1 % et 0,1 % de foyers les plus aisés.")
p()
f_, c_ = x.foyers.values, x.capital.values


def part_haut(q):
    need, acc, cap = q * f_.sum(), 0.0, 0.0
    for i in reversed(range(len(x))):
        if acc + f_[i] <= need:
            acc, cap = acc + f_[i], cap + c_[i]
        else:
            return (cap + c_[i] * (need - acc) / f_[i]) / c_.sum()
    return 1.0


p("| | 10 % | 1 % | 0,1 % |")
p("|---|---:|---:|---:|")
p(f"| DGFiP n° 53, tableau 2 (impôt hors barème, 2025, déciles de RFR par part) | {100 * 7.57 / 8.43:.0f} % | {100 * 6.03 / 8.43:.0f} % | {100 * 3.73 / 8.43:.0f} % |")
p(f"| Modèle (revenus hors barème, tranches de RFR) | {100 * part_haut(0.1):.0f} % | {100 * part_haut(0.01):.0f} % | {100 * part_haut(0.001):.0f} % |")
p()
# impôt simulé par le modèle (droit 2025) et répartition par taux marginal
ir = np.zeros(len(M.Q)); wt = np.zeros(len(M.Q)); csgA = csgR = 0.0
tm_cnt = np.zeros(5); tm_ir = np.zeros(5)
for nom, g, fam, w, parts, kids in M.TYPES:
    ad, fr, per = C._foyer(g, parts, {})
    isole = nom.startswith("parent_isole")
    ch = DR.charge(ad, kids, isole, {}, frais_reels=fr, deduc=per)
    ir += w * ch["ir"]; wt += w
    if g == "A":
        csgA += (w * ch["csg"]).sum() / 1e9
    else:
        csgR += (w * ch["csg"]).sum() / 1e9
    nb = (2.0 if len(parts) == 2 else 1.0) + DR.parts_enfants(kids) + (0.5 if (isole and kids >= 1) else 0.0)
    q = ch["rni"] / nb
    b = np.clip(np.searchsorted(DR.SEUILS_IR, q, side="right") - 1, 0, 4)
    for i in range(5):
        tm_cnt[i] += (w * (b == i)).sum(); tm_ir[i] += (w * ch["ir"] * (b == i)).sum()
IRSIM = ir.sum() / 1e9
D = V8["decomposition_residu"]
base_niches = D["frais_reels_au_dela_du_forfait"]["Md"]
nd = V8["niches_reparties"]
hs, dp, dpi = nd["heures_sup"]["Md"], nd["demi_parts"]["Md"], nd["demi_part_invalides"]["Md"]
rici_mod = D["niches_supprimees"]["Md"] - hs - dp + D["gardees_invalidite_dependance"]["Md"] - dpi + D["non_supprimables_ou_stock"]["Md"]
bar_mod = IRSIM - base_niches - hs - dp - dpi
OBS_CC = R25["csg"] + R25["crds"]
ecart_csg = csgA + csgR - OBS_CC
ecart_ir = D["ecart_inexplique"]["Md"] - ecart_csg
p("**Le modèle retrouve-t-il l'impôt quand on applique le droit actuel à son assiette ?** Revenus de 2025, Md€.")
p()
p("| | DGFiP [E] | Modèle [S] | Écart |")
p("|---|---:|---:|---:|")
p(f"| Impôt au barème avant réductions et crédits | {IR25['bareme']:.1f} | {bar_mod:.1f} | {bar_mod - IR25['bareme']:+.1f} |")
p(f"| Réductions et crédits d'impôt | {IR25['rici']:.1f} | {rici_mod:.1f} | {rici_mod - IR25['rici']:+.1f} |")
p(f"| Impôt au barème net | {IR25['bareme_net']:.1f} | {bar_mod - rici_mod:.1f} | {bar_mod - rici_mod - IR25['bareme_net']:+.1f} |")
p()
p(f"Lecture : le modèle simule {IRSIM:.1f} Md€ d'impôt sans aucune niche ; il en retire les frais réels au-delà du forfait "
  f"({base_niches:.1f}), l'exonération des heures supplémentaires ({hs:.1f}) et les demi-parts ({dp + dpi:.1f}) pour obtenir "
  f"l'impôt au barème, puis les réductions et crédits, dispositif par dispositif (coûts des Voies et moyens). Il "
  f"**surestime l'impôt au barème net de {bar_mod - rici_mod - IR25['bareme_net']:.1f} Md€ "
  f"({100 * (bar_mod - rici_mod) / IR25['bareme_net'] - 100:.0f} %)**. Cet écart est entièrement dans le dixième le plus aisé "
  f"({V8['decomposition_residu']['ecart_inexplique']['deciles_Md'][-1]:.1f} Md€). Depuis la décision du 17/12/2026, l'écart "
  f"inexpliqué ({V8['recette_a_tenir'].get('ecart_inexplique', float('nan')):.1f} Md€) est retiré en totalité de la recette à "
  f"tenir : on suppose qu'il correspond à des avantages réels du droit actuel, que la réforme supprime, et non à une erreur du "
  f"modèle [H]. La recette à tenir est donc l'impôt perçu, augmenté des avantages gardés ou non supprimables et diminué des "
  f"revenus exonérés qui entrent dans l'assiette.")
p()
_FU = V8["recette_a_tenir"].get("fuite_emploi_domicile", {})
p(f"Fuite sur l'emploi à domicile [H] : la suppression du crédit d'impôt (coût {_FU.get('cout_vm_2025_Md', float('nan')):.2f} Md€, "
  f"Voies et moyens, PLF 2026) est comptée avec une fuite de {100 * _FU.get('taux', 0):.0f} % (retour au travail non déclaré), "
  f"soit {_FU.get('Md', float('nan')):.2f} Md€ de recette en moins, repris sur le barème. Hypothèse des auteurs, sans source "
  f"(décision du 17/12/2026).")
p()
p("L'écart sur les réductions et crédits tient presque entièrement à la réduction pour revenus de source étrangère "
  f"({IR25['rici'] - 15.82:.1f} Md€ en 2025, n° 53, tableau 3) : ces revenus sont hors de l'assiette du modèle, qui ne retient "
  "que la moitié de la réduction [H].")
p()
p("Causes probables de l'écart restant, non corrigées faute de données par tranche : (a) les revenus de source étrangère "
  f"({f1(cases('1AF', '1BF', '1AG', '1BG'))} Md€ de salaires), retirés dans la même proportion à tous les niveaux de revenu alors "
  "qu'ils sont concentrés en haut (89 % des réductions d'impôt pour revenus étrangers vont au dixième le plus aisé, CPO 2026) ; "
  "(b) la représentation des très hauts revenus par un foyer moyen par tranche ; (c) les revenus exonérés compris dans le "
  "revenu fiscal de référence (impatriés, abattements sur plus-values).")
p()
p("**Foyers par taux marginal d'imposition.** DGFiP, revenus 2024 (41,4 M de foyers au barème) ; modèle, droit et revenus de "
  "2025, sans frais réels ni demi-parts.")
p()
p("| Taux marginal | 0 % | 11 % | 30 % | 41 % | 45 % |")
p("|---|---:|---:|---:|---:|---:|")
p("| DGFiP, part des foyers | " + " | ".join(f"{100 * a / TMI.foyers_milliers.sum():.1f} %" for a in TMI.foyers_milliers) + " |")
p("| Modèle, part des foyers | " + " | ".join(f"{100 * a / tm_cnt.sum():.1f} %" for a in tm_cnt) + " |")
p()
p("Le modèle place trop de foyers à 0 % et à 30 %, pas assez à 11 % : il représente chaque tranche de revenu par quelques "
  "foyers types (personne seule, couple, avec ou sans enfant) et ignore les frais réels et les demi-parts dans ce calcul. "
  "Le total de l'impôt au barème est juste à 1 % près, sa répartition entre foyers l'est moins.")
p()
J["ir"] = dict(dgfip_2024=IR24, dgfip_2025=IR25, modele_2024=R24["ir"], modele_2025=R25["ir"], simule_sans_niche=IRSIM,
               simule_bareme=bar_mod, simule_rici=rici_mod, ecart_ir=ecart_ir, ecart_csg=ecart_csg,
               foyers_par_taux_dgfip=list(TMI.foyers_milliers / TMI.foyers_milliers.sum()), foyers_par_taux_modele=list(tm_cnt / tm_cnt.sum()))

# ================================================================== 3. CSG et CRDS
g = M.G_ACT
c_sal, c_ger, c_ind = (m.T_CSG_ACT * m.F_SAL * x.sal.sum() * g, m.T_CSG_ACT * m.F_GER * x.ger.sum() * g,
                       m.T_CSG_ACT * m.F_AUT * x.ind.sum() * g)
loy_csg = 0.092 * (T1["Revenus fonciers"][1] + 11.735 + 5.831) * 0.0    # non utilisé : pas de source pour la part des loyers
p("## 3. La CSG et la CRDS, Md€")
p()
p("| Assiette | CCSS 2024 | CCSS 2025 | Modèle 2025 | Remarque |")
p("|---|---:|---:|---:|---|")


def cc(k, i):
    return CCSS[k][i] / 1e3


p(f"| Revenus d'activité, salariés (privé + public) | {cc('prive', 0) + cc('public', 0):.1f} | {cc('prive', 1) + cc('public', 1):.1f} | {c_sal:.1f} | modèle : 9,2 % × 1,20 × salaires imposables |")
p(f"| Travailleurs indépendants | {cc('independants', 0):.1f} | {cc('independants', 1):.1f} | {c_ger + c_ind:.1f} | modèle : gérants ({c_ger:.1f}) + indépendants **et loyers** ({c_ind:.1f}) |")
p(f"| Autres revenus d'activité (agricoles, secteurs spécifiques) | {cc('autres_activite', 0):.1f} | {cc('autres_activite', 1):.1f} | — | salariés et exploitants agricoles : dans les lignes du modèle ci-dessus |")
p(f"| **Total activité** | **{cc('activite', 0):.1f}** | **{cc('activite', 1):.1f}** | **{R25['csg_activite']:.1f}** | |")
p(f"| Pensions de retraite | {cc('retraites', 0):.1f} | {cc('retraites', 1):.1f} | {R25['csg_pensions']:.1f} | modèle : retraites et un tiers de la ligne invalidité-IJ [H] |")
p(f"| Chômage, activité partielle | {cc('chomage', 0):.2f} | {cc('chomage', 1):.2f} | {R25['csg_chomage']:.2f} | calé sur la CCSS |")
p(f"| Autres revenus de remplacement (invalidité, indemnités journalières, préretraites) | {cc('remplacement', 0) - cc('retraites', 0) - cc('chomage', 0):.1f} | {cc('remplacement', 1) - cc('retraites', 1) - cc('chomage', 1):.1f} | — | hors modèle pour l'essentiel |")
p(f"| **Total remplacement** | **{cc('remplacement', 0):.1f}** | **{cc('remplacement', 1):.1f}** | **{R25['csg_pensions'] + R25['csg_chomage']:.1f}** | |")
p(f"| Revenus du patrimoine (loyers, plus-values mobilières…) | {cc('patrimoine', 0):.1f} | {cc('patrimoine', 1):.1f} | (dans « indépendants ») | la part des loyers n'est pas publiée |")
p(f"| Produits de placement | {cc('placement', 0):.1f} | {cc('placement', 1):.1f} | hors périmètre | |")
p(f"| **CSG du périmètre du modèle** | | | **{R25['csg']:.1f}** | activité + remplacement de la CCSS : {cc('activite', 1) + cc('remplacement', 1):.1f} |")
p(f"| CRDS du périmètre | | | {R25['crds']:.1f} | CRDS totale {CRDS_2025_CN:.2f} (comptes nationaux) |")
p()
tot_ccss = cc("activite", 1) + cc("remplacement", 1)
p(f"**Lecture.** Le modèle ne connaît que les revenus qui figurent dans la déclaration d'impôt. Sa CSG ({R25['csg']:.1f} Md€) "
  f"est inférieure de {tot_ccss - R25['csg']:.1f} Md€ à la CSG d'activité et de remplacement de la CCSS ({tot_ccss:.1f}), alors "
  f"même qu'elle comprend la CSG des loyers, que la CCSS classe avec le capital. L'écart correspond aux assiettes de CSG "
  f"absentes de la déclaration (épargne salariale, contributions patronales de prévoyance, indemnités journalières, "
  f"préretraites) : montants non vérifiés poste par poste. **Convention du modèle [H]** : ces assiettes paient après la "
  f"réforme ce qu'elles paient aujourd'hui ; elles ne sont ni dans la recette à remplacer ni dans la recette simulée.")
p()
p(f"**CSG simulée contre CSG du périmètre.** En appliquant le droit actuel à son assiette, le modèle simule "
  f"{csgA + csgR:.1f} Md€ de CSG et de CRDS (actifs {csgA:.1f}, retraités {csgR:.1f}), pour {OBS_CC:.1f} Md€ dans son "
  f"périmètre : écart {ecart_csg:+.1f}. L'ancienne version simulait 146,7 Md€, parce qu'elle appliquait aux allocations "
  f"chômage les 9,7 % des salaires, alors qu'elles sont pour la plupart exonérées ({cc('chomage', 1):.2f} Md€ de CSG pour "
  f"{C.CHO_BRUT_MD:.0f} Md€ d'allocations et de préretraites, soit {100 * C.T_CHO:.1f} % avec la CRDS). Corrigé : la réforme "
  f"fait bien payer environ 3 Md€ de plus sur ces revenus, et cette hausse apparaît désormais dans les résultats au lieu "
  f"d'être noyée dans l'écart inexpliqué.")
p()
p("**Prélèvement de solidarité.** Les loyers paient aujourd'hui 17,2 % de prélèvements sociaux : CSG 9,2 %, CRDS 0,5 % et "
  "prélèvement de solidarité 7,5 %. Le modèle ne fusionne que la CSG et la CRDS. **Hypothèse implicite [H]** : le prélèvement "
  "de solidarité de 7,5 % sur les loyers est maintenu à côté du nouvel impôt.")
p()
J["csg"] = dict(ccss=CCSS, modele_2025=dict(salaires=c_sal, gerants=c_ger, independants_et_loyers=c_ind, activite=R25["csg_activite"],
                                              pensions=R25["csg_pensions"], chomage=R25["csg_chomage"], csg=R25["csg"], crds=R25["crds"]),
                simule=dict(actifs=csgA, retraites=csgR), taux_effectif_chomage=C.T_CHO, chomage_brut_Md=C.CHO_BRUT_MD)

# ================================================================== 4. recette à remplacer et barème
p("## 4. Ce que les corrections changent")
p()
ra7, ra8 = V7["recette_a_tenir"], V8["recette_a_tenir"]
d7, d8 = V7["decomposition_residu"], V8["decomposition_residu"]
p("| Md€ de 2025 | Ancienne version | Version corrigée |")
p("|---|---:|---:|")
for lib, a, b in (("IR au barème net du périmètre", 86.55, R25["ir"]), ("CSG du périmètre", 135.75, R25["csg"]),
                  ("CRDS du périmètre", 7.61, R25["crds"]), ("Recette actuelle du périmètre", 229.92, R25["total"]),
                  ("Droit actuel simulé sans niche − recette actuelle", d7["residu"]["Md"], d8["residu"]["Md"]),
                  ("dont niches supprimées", d7["niches_supprimees"]["Md"], d8["niches_supprimees"]["Md"]),
                  ("dont écart inexpliqué", d7["ecart_inexplique"]["Md"], d8["ecart_inexplique"]["Md"]),
                  ("Recette que le nouvel impôt doit dégager dans le modèle", ra7["cible_finale"], ra8["cible_finale"])):
    p(f"| {lib} | {a:.1f} | {b:.1f} |")
p()
p("| Taux marginal du nouvel impôt (%) | " + " | ".join(f"{z:,.0f} €".replace(",", " ") for z in V8["bareme"]["points"]) + " |")
p("|---|" + "---:|" * len(V8["bareme"]["points"]))
p("| Ancienne version | " + " | ".join(f"{100 * t:.2f}" for t in V7["bareme"]["taux"]) + " |")
p("| Version corrigée | " + " | ".join(f"{100 * t:.2f}" for t in V8["bareme"]["taux"]) + " |")
p()
p("| € par foyer et par an (net des niches supprimées) | Ancienne version | Version corrigée |")
p("|---|---:|---:|")
for c_ in V8["moyennes_categories"]:
    p(f"| {c_} ({V8['moyennes_categories'][c_]['foyers_M']:.1f} M) | {V7['moyennes_categories'][c_]['net']:+.0f} | {V8['moyennes_categories'][c_]['net']:+.0f} |")
for a, b in zip(V7["deciles"], V8["deciles"]):
    p(f"| Dixième {a['decile']} | {a['net']:+.0f} | {b['net']:+.0f} |")
p()
e7, e8 = V7["efficacite"]["jeux"], V8["efficacite"]["jeux"]
p(f"Gain d'efficacité (jeu central) : {e7['central']['gain_Md']:.1f} → {e8['central']['gain_Md']:.1f} Md€ (fourchette "
  f"{e8['bas']['gain_Md']:.1f} à {e8['haut']['gain_Md']:.1f}).")
J["avant_apres"] = dict(recette_a_tenir_v7=ra7, recette_a_tenir_v8=ra8, bareme_v7=V7["bareme"]["taux"], bareme_v8=V8["bareme"]["taux"])

(OUT / "ircsg6_rapprochement.md").write_text("\n".join(L) + "\n", encoding="utf-8")
json.dump(J, open(OUT / "ircsg6_rapprochement.json", "w"), ensure_ascii=False, indent=1, default=float)
print("\n".join(L))
