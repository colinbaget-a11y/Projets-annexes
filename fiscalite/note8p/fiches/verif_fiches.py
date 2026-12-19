"""Vérification du document « Le chiffrage en six pages » (note8p/fiches/fiches.pdf).
Chaque calcul fait à la main dans le document est refait ici, puis comparé à la sortie des modèles.
Lancer depuis `fiscalite/` : python3 note8p/fiches/verif_fiches.py   (s'arrête à la première incohérence)
"""
import json
import math
import sys
from pathlib import Path

N = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(N / "ir_simple"), str(N)]
import ir_simple as m                                         # noqa: E402

J = lambda f: json.loads((N / f).read_text(encoding="utf-8"))  # noqa: E731
B5 = J("sorties/bouclage5.json")
B = B5["annuel"]
IR = J("ir_simple/sorties/ir_lisse_final.json")
NR = J("ir_simple/sorties/note_report.json")
P = J("parametres.json")
IS5 = J("sorties/is5.json")["50"]["composantes"]
P5 = J("sorties/pfu5.json")
I7 = J("sorties/is7.json")
I8 = J("sorties/is8.json")
F3 = J("sorties/foncier3.json")
F6 = J("sorties/foncier6.json")
n = 0


def ok(nom, main, modele, tol=0.051):
    """Le chiffre écrit dans le document (ou refait à la main) doit valoir celui du modèle, à l'arrondi près."""
    global n
    n += 1
    assert abs(main - modele) <= tol, f"ÉCART {nom} : document {main} contre modèle {modele:.3f}"
    print(f"  ok  {nom:<62} {main:>9.2f}  (modèle {modele:.2f})")


print("Page 1 : l'ensemble")
IS_CLES = ("is_net_prudent", "is_revalorisation_deficits", "cir_tiers_restant", "is_outre_mer", "is_niches_sectorielles",
           "is_boite_brevets", "is_deduction_des_2028", "is_fin_surtaxe", "is_fin_csb")
bloc = lambda a, BB=None: (lambda X: dict(                     # noqa: E731
    hs=X["heures_sup_cotisations"] + X["ir_financement_externe"],
    fon=X["foncier_taxe_sol"] + X["foncier_dmto"] + X["foncier_autres"],
    is_=sum(X[k] for k in IS_CLES), ep=X["pfu_assiette_large"], solde=X["solde"]))((BB or B)[a])
DOC = {  # année : (impôt sur le revenu et heures sup., foncier, sociétés, épargne, solde) tels qu'écrits page 1
    "2027": (0.0, -0.5, 0.0, 0.0, -0.5), "2028": (1.9, 1.8, -6.6, 0.1, -2.8), "2029": (1.9, 3.1, -12.7, 0.1, -7.5),
    "2030": (1.9, 4.8, -8.4, 0.2, -1.5), "2031": (1.9, 4.1, -6.5, 0.2, -0.3), "2032": (1.9, 4.2, -3.8, 0.3, 2.5),
    "2035": (1.9, 4.3, -2.1, 0.3, 4.3), "2040": (1.9, 4.4, -1.9, 0.3, 4.7)}
for a, v in DOC.items():
    b = bloc(a)
    for nom, x, y in zip(("revenu", "foncier", "sociétés", "épargne", "solde"), v, (b["hs"], b["fon"], b["is_"], b["ep"], b["solde"])):
        ok(f"{a} {nom}", x, y, 0.051)
    assert abs(b["hs"] + b["fon"] + b["is_"] + b["ep"] - b["solde"]) < 1e-9          # les quatre blocs font le solde
ok("ir : neutre", 0.0, B["2032"]["ir_financement_externe"], 0.001)
for a, v in (("2032", -3.2), ("2040", -0.7)):
    ok(f"déduction dès 2028, {a}", v, I8["deduction_50_des_2028"][a])
ok("outre-mer et autres crédits sectoriels", 1.2, B["2032"]["is_outre_mer"] + B["2032"]["is_niches_sectorielles"])
assert P5["livrets_dans_assiette"] is False and abs(P5["taux_retenu"] - 0.30) < 1e-9   # scénario central du 19/12
RC = P5["resultats"]["sans_livrets"]
VAR = P5["variante_avec_livrets"]
ok("épargne : recettes nouvelles (sans les livrets)", 1.7, RC["recette"])
ok("épargne : baisse du taux à 30 %", 1.4, RC["recette"] - P5["marge_taux_retenu"])
ok("épargne : marge = solde du bloc", 0.3, B["2032"]["pfu_assiette_large"])
ok("livrets dans l'assiette, taux à 28 % : gain pour le solde", 0.9, VAR["marge"] - P5["marge_taux_retenu"])
ok("livrets dans l'assiette, taux à 30 % : gain pour le solde", 3.1, VAR["marge_au_taux_retenu"] - P5["marge_taux_retenu"])
ok("droits de mutation aux ventes de 2025 : gain pour le solde", 1.3, 0.5 * (F3["dmto_total"] - F3["dmto_ventes_2025"]))
ok("fin de la contribution exceptionnelle", -5.4, B["2032"]["is_fin_surtaxe"])
ok("contribution exceptionnelle : 5 Md€ portés aux taux adoptés", 5.7, 5.0 * 35.8 / 31.4)
ok("contribution exceptionnelle en euros de 2025", 5.4, 5.0 * 35.8 / 31.4 / 1.03 ** 2)
ok("fin de la contribution sociale", -1.5, B["2032"]["is_fin_csb"])
ok("retour à 25 % pour tous", -6.9, B["2032"]["is_fin_surtaxe"] + B["2032"]["is_fin_csb"])
ok("solde 2032 sans le retour à 25 %", 9.4, B["2032"]["solde"] - B["2032"]["is_fin_surtaxe"] - B["2032"]["is_fin_csb"])
ok("solde de 2029 si 100 % des achats sont imposables", -10.6,
   B["2029"]["solde"] + I8["deduction_50_des_2028"]["2029"] / 0.75 * 0.25, 0.051)
for cal, (v32, v29) in (("B", (0.5, -9.7)), ("C", (-0.6, -10.2))):
    ok(f"calendrier {cal} : solde 2032", v32, B5["calendriers"][cal]["annuel"]["2032"]["solde"])
    ok(f"calendrier {cal} : solde 2029", v29, B5["calendriers"][cal]["annuel"]["2029"]["solde"])

print("Page 2 : impôt sur le revenu")
ok("recette à tenir 228,7 + 10,2 - 4,3", 228.7 + 10.2 - 4.3, IR["cible"], 0.15)
ok("barème avant abattement", 251.8, IR["besoin"])
ok("+ 17,1 du quotient familial", IR["cible"] + 17.1, IR["besoin"], 0.001)
ok("taux moyen aujourd'hui sur l'assiette élargie (%)", 20.7, 100 * IR["recette_bareme_actuel"] / IR["base"])
ok("taux moyen nécessaire (%)", 16.8, 100 * IR["besoin"] / IR["base"])
ok("baisse moyenne des taux (%)", 19, 100 * (1 - IR["besoin"] / IR["recette_bareme_actuel"]), 0.5)
ok("taux réel de la tranche à 30 % (%)", 35.7, 30 * 0.9 * m.NI_W / m.Z_W + 100 * 0.097 * m.AB_CSG / m.Z_W)
ok("CSG et CRDS en % du revenu après cotisations", 10.7, 100 * 0.097 * m.AB_CSG / m.Z_W)
ok("part du revenu taxée par l'impôt sur le revenu (%)", 83, 100 * 0.9 * m.NI_W / m.Z_W, 0.5)
ok("heures supplémentaires : 2,35 x 0,8", 2.35 * 0.8, B["2032"]["heures_sup_cotisations"], 0.01)
yd, ab = IR["y_demi"], IR["abattement"]
T = lambda y: 0.08 * y + (IR["haut"] - 0.08) * (y - yd * math.atan(y / yd))  # noqa: E731
mg = lambda y: 0.08 + (IR["haut"] - 0.08) / (1 + (yd / y) ** 2)             # noqa: E731
ok("sommet du barème (%)", 50, 100 * IR["haut"])
ok("y_demi (€)", 54105, yd, 1)
ok("abattement par enfant (€)", 5060, ab, 5)
ok("impôt au Smic (€)", 1785, T(m.SMIC_Z - 500), 5)
ok("impôt actuel au Smic (€)", 2061, float(m.cas_old(m.SMIC_W)[0]), 1)
for k, v in ((1, 12.5), (2, 22), (3, 30), (5, 40)):
    ok(f"taux marginal à {k} Smic (%)", v, 100 * mg(k * m.SMIC_Z - 500), 0.5)
z3 = 3 * m.SMIC_Z
ok("3 Smic : impôt / revenu, réforme (%)", 17.5, 100 * T(z3 - 500) / z3)
ok("3 Smic : impôt / revenu, aujourd'hui (%)", 23.7, 100 * float(m.cas_old(3 * m.SMIC_W)[0]) / z3)
ok("enfant, bas du barème (€)", 400, 0.08 * ab, 6)
ok("enfant, haut du barème (€)", 2530, IR["haut"] * ab, 6)
ok("dépassement maximal du taux actuel (points)", 5, NR["exces_max"], 0.1)
ok("sommet si les revenus sont surestimés de 6 % (%)", 55, 100 * IR["plafond_base_moins_6"], 0.5)

print("Page 3 : foncier")
S, r, t = 6655.9, 0.03, 0.0025
assert abs(P["foncier"]["taux_sol_national"] - t) < 1e-12 and abs(P["foncier"]["part_dmto_supprimee"] - 0.5) < 1e-12
FA = F3["annuel_par_scenario"][P["scenario_foncier"]]
ok("sol après la taxe (Md€)", 6144, S * r / (r + t), 1)
ok("baisse de la valeur du sol (%)", 7.7, 100 * t / (r + t))
ok("recette de la taxe", 15.4, t * S * r / (r + t))
ok("recette de la taxe, modèle", 15.4, B["2032"]["foncier_taxe_sol"])
ok("recette sans baisse des prix", 16.6, t * S)
ok("terrain de 100 000 € : prix après la taxe (€)", 92000, 3000 / 0.0325, 400)
ok("droits de mutation en année moyenne : 16,15 x 0,665 / 0,571", 18.8, 16.15 * 0.665 / 0.571)
ok("moitié des droits : 18,8 / 2", 9.4, -B["2032"]["foncier_dmto"])
ok("moitié des droits, à la main", 9.4, 16.15 * 0.665 / 0.571 / 2)
ok("taux des droits après réforme (%)", 2.9, 5.81 / 2)
ok("déductibilité, sociétés : 20 % x 21 % de la taxe", 0.6, 0.20 * 0.21 * 15.36)
ok("déductibilité, bailleurs : 25 % x 17 % de la taxe", 0.7, 0.25 * 0.17 * 15.36)
ok("déductibilité, total", 1.3, -FA["2032"]["deductibilite_is_ir"])
ok("déductibilité : 20 % x 21 % + 25 % x 17 % de la taxe", (0.20 * 0.21 + 0.25 * 0.17) * 15.36, -FA["2032"]["deductibilite_is_ir"])
ok("report de paiement 2032", 0.5, -FA["2032"]["report_paiement"])
ok("report de paiement 2040", 0.3, -FA["2040"]["report_paiement"])
ok("déductibilité + report, 2032", 1.8, -B["2032"]["foncier_autres"])
ok("déductibilité + report, 2040", 1.6, -B["2040"]["foncier_autres"])
ok("déductibilité + report, 2032, à la main", 1.3 + 0.5, -B["2032"]["foncier_autres"])
ok("déductibilité + report, 2040, à la main", 1.3 + 0.3, -B["2040"]["foncier_autres"])
ok("gain net 2032", 15.4 - 9.4 - 1.3 - 0.5, bloc("2032")["fon"])
ok("gain net 2040", 15.4 - 9.4 - 1.3 - 0.3, bloc("2040")["fon"])
for a, (tx, dm, au, net) in {"2027": (0.0, 0.0, -0.5, -0.5), "2028": (5.1, -3.1, -0.2, 1.8), "2029": (10.2, -6.3, -0.8, 3.1),
                             "2030": (15.4, -9.4, -1.2, 4.8), "2031": (15.4, -9.4, -1.8, 4.1), "2032": (15.4, -9.4, -1.8, 4.2),
                             "2040": (15.4, -9.4, -1.6, 4.4)}.items():
    ok(f"foncier {a} : taxe", tx, B[a]["foncier_taxe_sol"]); ok(f"foncier {a} : droits", dm, B[a]["foncier_dmto"])
    ok(f"foncier {a} : autres", au, B[a]["foncier_autres"]); ok(f"foncier {a} : net", net, bloc(a)["fon"])
ok("ventes reportées de 2027", -0.5, FA["2027"]["calendrier_ventes"])
ok("ventes revenues en 2030", 0.3, FA["2030"]["calendrier_ventes"])
LOG = F3["scenarios"][P["scenario_foncier"]]["logements"]
ok("taxe moyenne par logement (€)", 300, LOG["moyenne"], 5)
ok("taxe du logement médian (€)", 210, LOG["pctl"]["50"], 5)
ok("droits sur un achat de 300 000 € (€)", 17400, 300000 * 0.0581, 40)
ok("droits après réforme sur 300 000 € (€)", 8700, 300000 * 0.0581 / 2, 20)
LAM = F6["devalorisation"]["lambda_quantiles"]["0.5"]
ok("part du terrain dans le prix du logement médian (%)", 36, 100 * LAM, 0.5)
ok("perte de valeur du logement médian (%)", 2.7, 100 * LAM * t / (r + t))
ok("erreur de 10 % sur la valeur du sol", 1.5, 0.1 * t * S * r / (r + t))
ok("sans les terrains non bâtis", 14.1, t * (S - 565) * r / (r + t))
ok("sans les terrains non bâtis : écart", 1.3, t * 565 * r / (r + t))
ok("rendement exigé de 2,5 %", 15.1, t * S * 0.025 / (0.025 + t))
ok("rendement exigé de 4 %", 15.7, t * S * 0.04 / (0.04 + t))
ok("rendement exigé de 2,5 %, modèle", 15.1, F6["sensibilite_recette_brute"]["taux de capitalisation 2,5 %"])
ok("rendement exigé de 4 %, modèle", 15.7, F6["sensibilite_recette_brute"]["taux de capitalisation 4 %"])
ok("ventes de 2025 : coût de la baisse des droits", 8.1, 0.5 * F3["dmto_ventes_2025"])
ok("ventes de 2025 : gain net 2032", 5.5, bloc("2032")["fon"] + 0.5 * (F3["dmto_total"] - F3["dmto_ventes_2025"]))
ok("calendrier en dix ans : net 2032", 2.2, F3["calendriers"]["B"]["2032"]["net"])
ok("calendrier en vingt ans : net 2032", 1.1, F3["calendriers"]["C"]["2032"]["net"])
ok("taux communal sur le bâti (%)", 0.15, 100 * 45.3 / (6560 + 4 * 6144), 0.005)
ok("taux communal sur le sol (%)", 0.58, 400 * 45.3 / (6560 + 4 * 6144), 0.005)
ok("taux communal sur le sol, modèle (%)", 0.58, F3["scenarios"][P["scenario_foncier"]]["taux"]["tc_sol"], 0.005)

print("Page 4 : impôt sur les sociétés")
ok("machine de 100 € sur cinq ans : impôt en moins l'année 1 (€)", 10, 0.25 * ((50 + 50 / 5) - 100 / 5), 0.001)
ok("machine : impôt en plus les années 2 à 5 (€)", 2.5, 0.25 * (100 / 5 - 50 / 5), 0.001)
ok("machine : total identique (€)", 0, -10 + 4 * 2.5, 0.001)
ok("perte de 100 revalorisée quatre ans (€)", 114, 100 * 1.0337 ** 4, 0.5)
ok("perte : impôt en moins (€)", 3.5, 0.25 * (100 * 1.0337 ** 4 - 100), 0.06)
ok("taux réduit : hausse maximale par société (€)", 4250, 0.10 * 42500, 0.1)
ok("première annuité actuelle (€) : moitié linéaire, moitié dégressif, sept ans, achat à mi-année", 11.6, 0.5 * (100 / 7 / 2) + 0.5 * (100 * 2.25 / 7 / 2), 0.06)
main = 0.25 * 0.75 * 0.5 * (84 * (1 - 0.116) + 31 * (1 - 0.167))
ok("premier exercice, à la main", 9.4, main)
ok("premier exercice, en euros de 2025", 9.1, main / 1.03, 0.06)
ok("premier exercice, modèle", 9.1, -I8["deduction_50_des_2028"]["2029"])
for a, v in (("2030", 6.7), ("2031", 4.6), ("2032", 3.2), ("2035", 1.0), ("2040", 0.7)):
    ok(f"déduction {a}", v, -I8["deduction_50_des_2028"][a])
ok("déduction : contrôle du modèle contre is5 (écart)", 0.0, I8["controle_ecart_is5"], 0.01)
ok("2029 si 100 % des achats sont imposables", 12.1, -I8["deduction_50_des_2028"]["2029"] / 0.75, 0.06)
ok("pertes revalorisées", 1.2, 0.25 * 35 * (1.0337 ** 4 - 1))
ok("pertes revalorisées, modèle", 1.2, -B["2040"]["is_revalorisation_deficits"])
ok("pertes : bas de fourchette (25 Md€, 2 ans)", 0.4, 0.25 * 25 * (1.0337 ** 2 - 1), 0.06)
ok("pertes : haut de fourchette (40 Md€, 6 ans)", 2.2, 0.25 * 40 * (1.0337 ** 6 - 1), 0.06)
ok("pertes revalorisées : plein effet en 2033", B["2033"]["is_revalorisation_deficits"], B["2040"]["is_revalorisation_deficits"], 0.02)
ok("taux réduit", 2.8, IS5["taux_reduit"]["2032"])
ok("crédits culture", 0.5, IS5["culture"]["2032"])
ok("taux réduit + culture", 3.3, IS5["taux_reduit"]["2032"] + IS5["culture"]["2032"])
import csv
VM = {r["code"]: r for r in csv.DictReader(open(N / "ir_simple/donnees/vm_plf2027_tome2.csv", encoding="utf-8"))}
ok("crédit d'impôt recherche : coût 2027 (Voies et moyens)", 7.4, int(VM["200302"]["p2027"]) / 1000)
ok("crédit d'impôt recherche : réalisé 2025", 7.3, int(VM["200302"]["r2025"]) / 1000)
ok("crédit d'impôt recherche : (7,4 - 5,2) x 0,8", 1.7, (int(VM["200302"]["p2027"]) / 1000 - 5.2) * 0.8)
ok("crédit d'impôt recherche, modèle", 1.7, B["2032"]["cir_tiers_restant"])
ok("épargne salariale à l'entrée, 120108 (page 6)", 3.1, int(VM["120108"]["r2025"]) / 1000)
ok("crédit d'impôt recherche avant 2032", 0.0, B["2031"]["cir_tiers_restant"], 0.001)
ok("outre-mer", 0.65, B["2032"]["is_outre_mer"], 0.005)
ok("outre-mer, moitié en 2028", 0.65 / 2, B["2028"]["is_outre_mer"], 0.005)
ok("autres crédits sectoriels et petites niches", 0.51, I7["totaux"]["N"], 0.005)
ok("dont niches outre-mer oubliées le 18/12", 0.04, I7["outre_mer_complement"], 0.005)
ok("dont échéance légale 2027-2028", 0.32, I7["dont_sous_echeance"], 0.0051)
ok("autres crédits sectoriels, moitié en 2029", 0.51 / 2, B["2029"]["is_niches_sectorielles"], 0.0051)
ok("boîte à brevets : coût 2026", 1.55, I7["boite_brevets"]["statique"], 0.005)
ok("boîte à brevets : moitié comptée", 0.8, I8["brevets"]["2029"])
ok("boîte à brevets, modèle", 0.8, B["2032"]["is_boite_brevets"])
ok("démarrage à 50 % : surcoût de 2029", 5.7, -I8["surcout_50"]["2029"])
ok("démarrage à 50 % : cumul 2028-2040", -0.6, I8["cumul_2028_2040"]["surcout_50"])
ok("taux réduit, calcul direct : 10 points sur 30,6 Md€", 3.1, 0.10 * 30.6)
ok("inventaire : supprimées ici", 10.2, I7["totaux"]["A"] + I7["boite_brevets"]["statique"])
ok("inventaire : dont recherche", 7.4, [l["montant"] for l in I7["lignes"] if l["code"] == "200302"][0])
ok("inventaire : partie III", 2.8, I7["totaux"]["P3"])
ok("inventaire : nouvelles", 0.5, I7["totaux"]["N"])
ok("inventaire : taxe au tonnage", 0.32, I7["taxe_tonnage"]["p2027"], 0.005)
ok("inventaire : hors champ", 3.6, I7["totaux"]["L"] + I7["totaux"]["S"], 0.07)
ok("inventaire : éteintes", 0.7, I7["totaux"]["E"])
ok("inventaire : à arbitrer = brevets + tonnage", I7["totaux"]["X"], I7["boite_brevets"]["statique"] + I7["taxe_tonnage"]["p2027"], 0.001)
for a, v in (("2028", -6.6), ("2029", -12.7), ("2030", -8.4), ("2031", -6.5), ("2032", -3.8), ("2035", -2.1), ("2040", -1.9)):
    ok(f"total sociétés {a}", v, bloc(a)["is_"], 0.051)
    ok(f"ligne déduction du tableau {a}", -round(-I8["deduction_50_des_2028"][a], 1),
       IS5["deduction"][a] + B[a]["is_deduction_des_2028"], 0.051)

print("Page 5 : épargne")
R = P5["resultats"]["lep_garde"]                                 # variante : livrets dans l'assiette
L5 = {l["cle"]: l for l in P5["lignes"] if l["cle"] != "lep"}   # le LEP est gardé : hors assiette
LC = {c: l for c, l in L5.items() if c != "livrets"}            # scénario central : livrets hors de l'assiette
ok("déjà au prélèvement : 79,6 x 1,03", 79.6 * 1.03, P5["donnees"]["base_pfu_actuelle"], 0.06)
ok("déjà au prélèvement", 82.0, P5["donnees"]["base_pfu_actuelle"])
ok("assurance-vie : assiette", 8.0, L5["assurance_vie"]["assiette"])
ok("assurance-vie : recette", 0.57, L5["assurance_vie"]["recette_taux_actuel"], 0.006)
ok("assurance-vie : contrôle haut", 0.89, P5["av_calcul_direct"][1], 0.006)
ok("assurance-vie : contrôle bas", 0.37, P5["av_calcul_direct"][0], 0.006)
ok("assurance-vie : 6,9 x 12,8 %", 0.89, P5["donnees"]["av_produits_plus8"] * 0.128, 0.006)
ok("épargne salariale : assiette", 6.3, L5["epargne_salariale"]["assiette"])
ok("épargne salariale : recette", 0.81, L5["epargne_salariale"]["recette_taux_actuel"], 0.006)
reste = [l for c, l in L5.items() if c not in ("livrets", "assurance_vie", "epargne_salariale", "epargne_logement")]
ok("PEP et résiduels : assiette", 2.2, sum(l["assiette"] for l in reste))
ok("PEP et résiduels : recette", 0.29, sum(l["recette_taux_actuel"] for l in reste), 0.006)
ok("épargne logement : rien", 0.0, L5.get("epargne_logement", {"recette_taux_actuel": 0})["recette_taux_actuel"], 0.001)
ok("scénario central : assiette", 98.6, RC["base"])
ok("scénario central : recette", 1.67, RC["recette"], 0.006)
ok("somme des lignes = total central", RC["base"], P5["donnees"]["base_pfu_actuelle"] + sum(l["assiette"] for l in LC.values()), 0.005)
ok("somme des recettes = total central", RC["recette"], sum(l["recette_taux_actuel"] for l in LC.values()), 0.005)
ok("baisse (points)", 1.7, RC["baisse_points"])
ok("baisse : 1,67 / 98,6", 1.7, 100 * 1.67 / 98.6)
ok("taux exact (%)", 29.7, RC["pfu"])
ok("marge à 30 %", 0.3, P5["marge_taux_retenu"])
ok("marge à 30 % : (30 - 29,71) % x 98,6", P5["marge_taux_retenu"], (30 - RC["pfu"]) / 100 * RC["base"], 0.002)
ok("coût de la baisse : 1,4 % x 98,6", 1.4, 0.014 * RC["base"])
for a, v in (("2028", 31.1), ("2029", 30.8), ("2030", 30.6), ("2031", 30.3), ("2032", 30.0)):
    ok(f"taux {a}", v, P5["pfu_par_annee"][a])
for a, v in (("2028", 0.06), ("2029", 0.12), ("2030", 0.17), ("2031", 0.23), ("2032", 0.29), ("2040", 0.29)):
    ok(f"solde épargne {a}", v, P5["trajectoire_solde"][a], 0.006)
    ok(f"solde épargne {a}, bouclage", v, B[a]["pfu_assiette_large"], 0.006)
ok("part impôt après réforme (%)", 11.4, 12.8 - (31.4 - 30))
ok("assiettes à coût / 30 % : taux exact (%)", 29.6, 31.4 - 100 * RC["recette"] / (
    P5["donnees"]["base_pfu_actuelle"] + L5["assurance_vie"]["assiette"]
    + sum(l["recette_taux_actuel"] for c, l in LC.items() if c not in ("assurance_vie", "epargne_logement")) / 0.30))
# variante : livrets dans l'assiette
ok("livrets : assiette", 10.4, L5["livrets"]["assiette"])
ok("livrets : recette", 3.26, L5["livrets"]["recette_taux_actuel"], 0.006)
ok("livrets : 605 x 1,7 %", 10.3, 605 * 0.017)
ok("livrets : 10,4 x 31,4 %", 3.3, L5["livrets"]["assiette"] * 0.314)
ok("variante : assiette", 109.0, R["base"])
ok("variante : recette", 4.93, R["recette"], 0.006)
ok("variante : assiette = centrale + livrets", R["base"], RC["base"] + L5["livrets"]["assiette"], 0.005)
ok("variante : baisse (points)", 4.5, R["baisse_points"])
ok("variante : taux exact (%)", 26.9, R["pfu"])
ok("variante : taux retenu (%)", 28, 100 * VAR["taux"], 0.001)
ok("variante : marge à 28 %", 1.2, VAR["marge"])
ok("variante : marge à 30 %", 3.4, VAR["marge_au_taux_retenu"])
for k, v in (("livret_A_1,5 %", 27.2), ("livret_A_2,5 %", 25.7), ("livret_A_3 %", 25.0)):
    ok(f"variante, sensibilité {k}", v, P5["sensibilites"][k]["pfu"])
ok("variante : prélèvements sociaux sur les livrets (sécurité sociale)", 1.9, P5["partage"]["securite_sociale"])
ok("variante à 28 % : État", -0.7, VAR["marge"] - P5["partage"]["securite_sociale"])
ok("bénéfice distribué aujourd'hui (%)", 48.6, 25 + 75 * 0.314)
ok("bénéfice distribué, réforme (%)", 47.5, P5["benefice_distribue"]["réforme"])
ok("bénéfice distribué, réforme, à la main (%)", 47.5, 25 + 75 * 0.30)
ok("bénéfice distribué au sommet, CEHR 4 % (%)", 50.5, 25 + 75 * 0.34)
ok("avantage du PEA (points)", 11.4, P5["pea_avantage_points"]["réforme"])
ok("avantage du PEA : baisse d'un dixième", 0.1, 1 - P5["pea_avantage_points"]["réforme"] / 12.8, 0.02)

print("Page 6 : interactions")
ok("plus-values au décès : 30 / 31,4", 0.96, 30 / 31.4, 0.005)
ok("plus-values au décès : baisse (%)", 4, 100 * (1 - 30 / 31.4), 0.5)
ok("réserve plus-values 2040", 0.81, B["2040"]["reserve_plus_values"], 0.006)
ok("réserve plus-values 2040, avant réforme", 0.85, B["2040"]["reserve_plus_values"] * 31.4 / 30, 0.006)
ok("impôts de production : 25 % x 75 %", 0.19, 0.25 * 0.75, 0.01)
ok("baisse du taux à la charge de l'État", 1.4, RC["recette"] - P5["marge_taux_retenu"])
ok("option pour le barème : revenu où le taux marginal atteint 11,4 % (€)", 16000, yd / math.sqrt((IR["haut"] - 0.08) / (0.114 - 0.08) - 1), 100)
ok("taxe sur le sol déduite : coût", 1.3, -FA["2032"]["deductibilite_is_ir"])
ok("moitié des droits perdue par les départements et les communes", 9.4, -B["2032"]["foncier_dmto"])
ok("2029 : retour à 25 % pour tous", -6.9, B["2029"]["is_fin_surtaxe"] + B["2029"]["is_fin_csb"])

print("Récapitulatif (recap.pdf)")
import pandas as pd
NI = pd.read_csv(N / "ir_simple/sorties/niches.csv", dtype={"code": str}).set_index("code")
vm = lambda c, k="r2025": int(VM[c][k]) / 1000                 # noqa: E731
ok("IR : dérogations nettes 309,9 - 251,8", 58.1, IR["recette_bareme_actuel"] - IR["besoin"], 0.06)
ok("IR : taux actuels sur l'assiette élargie", 309.9, IR["recette_bareme_actuel"])
ok("IR : assiette (Md€)", 1499, IR["base"], 0.6)
for c, v in (("120401", 5.35), ("120146", 2.21), ("110110", 0.93), ("110246", 6.88), ("120108", 3.08)):
    ok(f"IR : {c}", v, NI.loc[c, "r2025"], 0.0051)
autres_E = NI[(NI.traitement == "E") & (NI.index != "120108")].r2025
ok("IR : autres revenus exonérés", 3.47, autres_E.sum(), 0.0051)
ok("IR : IJ ALD salariés + indépendants", 0.58, NI.loc["120204", "r2025"] + NI.loc["190212", "r2025"], 0.0051)
ok("IR : nombre d'autres revenus exonérés (lignes)", 11, len(autres_E), 0)
ok("IR : demi-parts", 1.36, NI[NI.traitement == "D"].r2025.sum(), 0.0051)
ok("IR : dons 66 -> 50 %", 0.53, NI.loc["110201", "r2025"] * (1 - 50 / 66), 0.0051)
ok("IR : éteintes", 2.71, NI[NI.traitement == "X"].r2025.sum(), 0.0051)
ok("IR : non tranchés", 2.2, NI[NI.traitement == "A"].r2025.sum())
ok("IR : garde", 1.79, NI.loc["110203", "r2025"], 0.0051)
ok("foncier : valeur du sol", 6656, S, 0.6)
ok("foncier : valeur du sol après la taxe", 6144, S * r / (r + t), 1)
ok("IS : bénéfices imposables 2025", 287, 30.6 + 256.8, 0.6)
CULT = ("320129", "320140", "320121", "320142", "320135", "320128", "320145", "320148")
ok("IS : crédits culture (8, 2027)", 0.61, sum(vm(c, "p2027") for c in CULT), 0.0051)
ok("IS : outre-mer 2025", 0.65, sum(vm(c) for c in ("210325", "320136", "210322")), 0.0051)
ok("IS : boîte à brevets 2026", 1.55, vm("210326", "p2026"), 0.0051)
tot_pub = vm("200302", "p2027") + 2.8 + vm("210326", "p2026") + sum(vm(c, "p2027") for c in CULT) + 0.649 + I7["totaux"]["N"]
ok("IS : total coût publié", 13.5, tot_pub)
tot_cpt = sum(B["2040"][k] for k in ("cir_tiers_restant", "is_outre_mer", "is_niches_sectorielles", "is_boite_brevets")) \
    + IS5["taux_reduit"]["2040"] + IS5["culture"]["2040"]
ok("IS : total compté (à terme)", 7.0, tot_cpt)
ok("IS : hors champ", 3.7, I7["totaux"]["L"] + I7["totaux"]["S"])
liv = sum(vm(c, "p2027") for c in ("140102", "140103", "140104", "140106"))
ok("épargne : livrets, coût publié 2027", 0.88, liv, 0.0051)
ok("épargne : épargne logement 2027", 0.16, vm("140101", "p2027"), 0.0051)
ok("épargne : assiette ajoutée (sans les livrets)", 16.6, sum(l["assiette"] for l in LC.values()))
ok("épargne : assiette après réforme", 98.6, RC["base"])
ok("épargne : coûts publiés (sans les livrets)", 1.83, vm("140119", "p2027") + L5["epargne_salariale"]["recette_taux_actuel"]
   + sum(l["recette_taux_actuel"] for l in reste) + vm("140101", "p2027"), 0.0051)
ok("IS : retour à 25 % pour tous", -6.9, B["2040"]["is_fin_surtaxe"] + B["2040"]["is_fin_csb"])
ok("épargne : PEA dividendes 2026", 0.53, vm("140117", "p2026"), 0.0051)
ok("épargne : PEA gains 2026", 0.12, vm("150708", "p2026"), 0.0051)

print("Version définitive (vdef/fiches et vdef/note)")
BU = J("ir_simple/sorties/ir_simple.json")["budget"]
ok("IR brut 2025", 101.7, BU["IR_brut"]); ok("réductions et crédits", 19.6, BU["RICI"]); ok("IR net", 82.1, BU["IR_net"])
ok("CSG activité", 110.7, BU["CSG_ccss"]["activite"]); ok("CSG pensions", 25.4, BU["CSG_ccss"]["retraites"])
ok("CSG chômage, IJ, autres", 2.8, BU["CSG_ccss"]["chomage"] + BU["CSG_ccss"]["invalidite_ij"] + BU["CSG_ccss"]["autres_rempl"])
ok("CRDS", 7.7, BU["CRDS"])
ok("recette de départ", 228.7, BU["IR_net"] + BU["CSG_ccss_total"] + BU["CRDS"])
ok("crédit revenus étrangers", 3.8, BU["CI_etr"]); ok("emploi à domicile", 6.9, BU["R_supp"])
ok("baisse dons", 0.5, BU["dons_old"] - BU["dons_new"]); ok("réductions gardées", 8.4, BU["RICI_kept_new"])
ok("âge et invalidité", 1.2, BU["DP_kept"]); ok("contribution hauts revenus", 0.6, BU["CEHR_bar"])
ok("+10,2", 10.2, BU["RICI_kept_new"] + BU["DP_kept"] + BU["CEHR_bar"])
gB = BU["R_supp"] + BU["dons_old"] - BU["dons_new"] + BU["DP_supp"]
ok("groupe A", 6.6, BU["E_ext"]); ok("0,85 x A", 5.6, 0.85 * BU["E_ext"]); ok("groupe B", 8.8, gB); ok("0,15 x B", 1.3, 0.15 * gB)
ok("correction nette", -4.3, -0.85 * BU["E_ext"] + 0.15 * gB)
ok("sans perte : écart de cible", 2.3, (BU["E_ext"] - 0.85 * BU["E_ext"]) + 0.15 * gB)
ok("perte 30 % : écart de cible", 2.3, (0.85 - 0.70) * BU["E_ext"] + 0.15 * gB)
for y, a_, n_ in ((10000, 10.7, 9.4), (20000, 10.7, 13.0), (30000, 24.0, 17.9), (40000, 35.7, 22.8), (60000, 35.7, 31.2), (100000, 35.7, 40.5), (220000, 52.3, 47.6), (300000, 55.1, 48.7), (600000, 56.0, 49.7)):
    ok(f"taux marginal aujourd'hui {y}", a_, 100 * IR["taux"][str(y)]["auj"]); ok(f"taux marginal réforme {y}", n_, 100 * IR["taux"][str(y)]["nouveau"])
ok("parent seul : base après abattement (abattement arrondi à 5 060)", 14940, 20000 - ab, 2)
ok("parent seul : baisse d'impôt", 606, T(20000) - T(20000 - ab), 1)
ok("note : 12 % au Smic", 12, 100 * mg(m.SMIC_Z - 500), 0.5)
ok("foncier : sol sous bâti", 6091, S - 565, 1)
ok("foncier : terrain de 100 000 €", 92000, 3000 / 0.0325, 400)
ok("foncier : commune, base pondérée", 500, 200 + 4 * 75, 0); ok("foncier : taux bâti (%)", 0.2, 100 / 500, 0.001)
ok("foncier : recette bâti (€)", 400000, 0.002 * 200e6, 1); ok("foncier : recette sol (€)", 600000, 0.008 * 75e6, 1)
ok("IS : logiciels achetés", 31, 0.40 * 77.5, 0.06); ok("IS : déduction 2033", 2.5, -I8["deduction_50_des_2028"]["2033"])
ok("IS : seconde machine (€)", 7.5, 10 - 2.5, 0.001)
ok("note : 11 050 € sur 100 000 €", 11050, 0.25 * (50000 + 5800 - 11600), 1)
ok("note : droits sur 350 000 €", 20325, 350000 * 0.05807, 5)
# taux marginal actuel en haut, à la main (par euro de revenu après cotisations)
ok("tranche à 45 % : 45 x 0,92 + 10,7", 52.3, 45 * 0.82 / 0.887 + 9.7 * 0.9825 / 0.887, 0.06)
ok("avec CEHR 3 %", 55.1, (45 + 3) * 0.82 / 0.887 + 9.7 * 0.9825 / 0.887, 0.06)
ok("avec CEHR 4 %", 56.0, (45 + 4) * 0.82 / 0.887 + 9.7 * 0.9825 / 0.887, 0.06)
ok("somme naïve 45 + 9,7 + 4", 58.7, 45 + 9.7 + 4)

# note vdef : graphiques 1 et 2 (lissage seul contre réforme), vdef/note/fig_note_taux.json
FN = json.loads((Path(__file__).resolve().parents[1] / "vdef/note/fig_note_taux.json").read_text())
P40, P100 = FN["points"]["40000"], FN["points"]["100000"]
ok("lissage seul : recette brute = barème actuel sur l'assiette élargie", IR["recette_bareme_actuel"], FN["cible_lissage"], 0.01)
ok("note : lissage seul, taux marginal à 40 000 €", 31, P40["marginal"][1], 0.5)
ok("note : lissage seul, taux marginal à 100 000 €", 45, P100["marginal"][1], 0.5)
ok("note : réforme, taux marginal à 40 000 €", 23, P40["marginal"][2], 0.5)
ok("note : réforme, taux marginal à 100 000 €", 40, P100["marginal"][2], 0.5)
ok("note : taux moyen à 40 000 €, aujourd'hui", 18.5, P40["moyen"][0], 0.05)
ok("note : taux moyen à 40 000 €, réforme", 13.5, P40["moyen"][2], 0.05)
print(f"\n{n} vérifications passées.")
