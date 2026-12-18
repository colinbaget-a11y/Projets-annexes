"""Vérification du document « Le chiffrage en cinq pages » (note8p/fiches/fiches.pdf).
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
B = J("sorties/bouclage4.json")["annuel"]
IR = J("ir_simple/sorties/ir_lisse_final.json")
NR = J("ir_simple/sorties/note_report.json")
P = J("parametres.json")
IS5 = J("sorties/is5.json")["50"]["composantes"]
PFU = J("sorties/pfu_options.json")
n = 0


def ok(nom, main, modele, tol=0.051):
    """Le chiffre écrit dans le document (ou refait à la main) doit valoir celui du modèle, à l'arrondi près."""
    global n
    n += 1
    assert abs(main - modele) <= tol, f"ÉCART {nom} : document {main} contre modèle {modele:.3f}"
    print(f"  ok  {nom:<62} {main:>9.2f}  (modèle {modele:.2f})")


print("Page 1 : l'ensemble")
bloc = lambda a: dict(                                        # noqa: E731
    hs=B[a]["heures_sup_cotisations"] + B[a]["ir_financement_externe"],
    fon=B[a]["foncier_taxe_sol"] + B[a]["foncier_dmto"] + B[a]["foncier_autres"],
    is_=B[a]["is_net_prudent"] + B[a]["is_revalorisation_deficits"] + B[a]["cir_tiers_restant"] + B[a]["is_outre_mer"],
    ep=B[a]["pfu_30"] + B[a]["assurance_vie"] + B[a]["livrets_epargne_logement"], solde=B[a]["solde"])
DOC = {  # année : (impôt sur le revenu et heures sup., foncier, sociétés, épargne, solde) tels qu'écrits page 1
    "2027": (0.0, -1.1, 0.0, 0.0, -1.1), "2028": (1.9, 2.9, 0.3, -0.9, 4.2), "2029": (1.9, 5.0, -1.1, -0.6, 5.2),
    "2030": (1.9, 7.1, -2.1, -0.2, 6.6), "2031": (1.9, 6.3, -3.3, 0.1, 5.0), "2032": (1.9, 6.4, 0.3, 0.4, 9.1),
    "2035": (1.9, 6.6, 3.5, 0.4, 12.4), "2040": (1.9, 6.8, 4.1, 0.4, 13.2)}
for a, v in DOC.items():
    b = bloc(a)
    for nom, x, y in zip(("revenu", "foncier", "sociétés", "épargne", "solde"), v, (b["hs"], b["fon"], b["is_"], b["ep"], b["solde"])):
        ok(f"{a} {nom}", x, y, 0.051)
    assert abs(b["hs"] + b["fon"] + b["is_"] + b["ep"] - b["solde"]) < 1e-9          # les quatre blocs font le solde
ok("ir : neutre", 0.0, B["2032"]["ir_financement_externe"], 0.001)

print("Page 2 : impôt sur le revenu")
ok("recette à tenir 228,7 + 10,2 - 4,3", 228.7 + 10.2 - 4.3, IR["cible"], 0.15)
ok("barème avant abattement", 251.8, IR["besoin"])
ok("+ 17,1 du quotient familial", IR["cible"] + 17.1, IR["besoin"], 0.001)
ok("taux moyen aujourd'hui sur l'assiette élargie (%)", 20.6, 100 * IR["recette_bareme_actuel"] / IR["base"])
ok("taux moyen nécessaire (%)", 16.8, 100 * IR["besoin"] / IR["base"])
ok("baisse moyenne des taux (%)", 19, 100 * (1 - IR["besoin"] / IR["recette_bareme_actuel"]), 0.5)
ok("taux réel de la tranche à 30 % (%)", 35.7, 30 * 0.9 * m.NI_W / m.Z_W + 100 * 0.097 * m.AB_CSG / m.Z_W)
ok("CSG et CRDS en % du revenu après cotisations", 10.7, 100 * 0.097 * m.AB_CSG / m.Z_W)
ok("part du revenu taxée par l'impôt sur le revenu (%)", 83, 100 * 0.9 * m.NI_W / m.Z_W, 0.5)
ok("heures supplémentaires : 2,35 x 0,8", 2.35 * 0.8, B["2032"]["heures_sup_cotisations"], 0.01)
yd, ab = IR["y_demi"], IR["abattement"]
T = lambda y: 0.08 * y + 0.40 * (y - yd * math.atan(y / yd))  # noqa: E731
mg = lambda y: 0.08 + 0.40 / (1 + (yd / y) ** 2)              # noqa: E731
ok("y_demi (€)", 51490, yd, 5)
ok("abattement par enfant (€)", 5060, ab, 5)
ok("impôt au Smic (€)", 1800, T(m.SMIC_Z - 500), 5)
ok("impôt actuel au Smic (€)", 2061, float(m.cas_old(m.SMIC_W)[0]), 1)
for k, v in ((1, 13), (2, 22), (3, 30), (5, 39)):
    ok(f"taux marginal à {k} Smic (%)", v, 100 * mg(k * m.SMIC_Z - 500), 0.5)
z3 = 3 * m.SMIC_Z
ok("3 Smic : impôt / revenu, réforme (%)", 17.6, 100 * T(z3 - 500) / z3)
ok("3 Smic : impôt / revenu, aujourd'hui (%)", 23.7, 100 * float(m.cas_old(3 * m.SMIC_W)[0]) / z3)
ok("enfant, bas du barème (€)", 400, 0.08 * ab, 6)
ok("enfant, haut du barème (€)", 2430, 0.48 * ab, 6)
ok("dépassement maximal du taux actuel (points)", 4, NR["exces_max"], 0.1)
ok("sommet si les revenus sont surestimés de 6 % (%)", 53, 100 * IR["plafond_base_moins_6"], 0.5)

print("Page 3 : foncier")
S, r, t = 6655.9, 0.03, 0.005
ok("sol après la taxe (Md€)", 5705, S * r / (r + t), 1)
ok("recette de la taxe", 28.5, t * S * r / (r + t))
ok("recette de la taxe, modèle", 28.5, B["2032"]["foncier_taxe_sol"])
ok("recette sans baisse des prix", 33.3, t * S)
ok("droits de mutation : 16,15 x 0,665 / 0,571", 16.15 * 0.665 / 0.571, -B["2032"]["foncier_dmto"])
ok("déductibilité : 20 % x 21 % + 25 % x 17 % de la taxe", (0.20 * 0.21 + 0.25 * 0.17) * 28.53, 2.40)
ok("déductibilité + report, 2032", 2.4 + 0.9, -B["2032"]["foncier_autres"])
ok("déductibilité + report, 2040", 2.4 + 0.5, -B["2040"]["foncier_autres"])
ok("gain net 2032", 28.5 - 18.8 - 2.4 - 0.9, bloc("2032")["fon"])
ok("gain net 2040", 28.5 - 18.8 - 2.4 - 0.5, bloc("2040")["fon"])
ok("droits sur un achat de 300 000 € (€)", 17400, 300000 * 0.0581, 40)
ok("sans les terrains non bâtis", 26.1, t * (S - 565) * r / (r + t))
ok("rendement exigé de 2,5 %", 27.7, t * S * 0.025 / 0.03)
ok("rendement exigé de 4 %", 29.6, t * S * 0.04 / 0.045)
ok("taux communal sur le bâti (%)", 0.15, 100 * 45.3 / (6560 + 4 * 5705), 0.005)
ok("taux communal sur le sol (%)", 0.62, 400 * 45.3 / (6560 + 4 * 5705), 0.005)

print("Page 4 : impôt sur les sociétés")
ok("une machine : impôt avancé (€)", 11, 0.25 * (50 + 5.8 - 11.6), 0.1)
ok("premier exercice, à la main", 3.5, 0.25 * 0.75 * 0.25 * 84 * (1 - 0.116))
ok("premier exercice, en euros de 2025", 3.4, 0.25 * 0.75 * 0.25 * 84 * (1 - 0.116) / 1.03, 0.06)
ok("première annuité actuelle (€) : moitié linéaire, moitié dégressif, sept ans, achat à mi-année", 11.6, 0.5 * (100 / 7 / 2) + 0.5 * (100 * 2.25 / 7 / 2), 0.06)
ok("premier exercice, modèle", 3.4, -IS5["deduction"]["2029"])
ok("pic de 2031", 7.0, -IS5["deduction"]["2031"])
ok("pic de 2031 si 100 % des achats sont imposables", 9.3, -IS5["deduction"]["2031"] / 0.75)
ok("pertes revalorisées", 1.2, 0.25 * 35 * (1.0337 ** 4 - 1))
ok("pertes revalorisées, modèle", 1.2, -B["2040"]["is_revalorisation_deficits"])
ok("taux réduit", 2.8, IS5["taux_reduit"]["2032"])
ok("crédits culture", 0.5, IS5["culture"]["2032"])
ok("crédit d'impôt recherche : 2,6 x 0,8", 2.6 * 0.8, B["2032"]["cir_tiers_restant"], 0.001)
ok("crédit d'impôt recherche : 7,8 - 5,2", 7.8 - 5.2, P["niches_1812"]["cir_tiers_restant_Md"], 0.001)
ok("crédit d'impôt recherche avant 2032", 0.0, B["2031"]["cir_tiers_restant"], 0.001)
ok("outre-mer", 0.65, B["2032"]["is_outre_mer"], 0.005)
ok("outre-mer, moitié en 2028", 0.65 / 2, B["2028"]["is_outre_mer"], 0.005)
ok("crédit d'impôt recherche sur le coût exécuté de 2025", 1.7, (7.3 - 5.2) * 0.8)
ok("taux réduit, calcul direct : 10 points sur 30,6 Md€", 3.1, 0.10 * 30.6)
ok("pertes revalorisées : plein effet en 2033", B["2033"]["is_revalorisation_deficits"], B["2040"]["is_revalorisation_deficits"], 0.02)
for a, v in (("2028", 0.3), ("2029", -1.1), ("2030", -2.1), ("2031", -3.3), ("2032", 0.3), ("2035", 3.5), ("2040", 4.1)):
    ok(f"total sociétés {a}", v, bloc(a)["is_"], 0.051)

print("Page 5 : épargne")
ok("total prélevé aujourd'hui (€)", 48.6, 25 + 75 * 0.314)
ok("total prélevé, réforme (€)", 47.5, 25 + 75 * 0.30)
ok("total prélevé à 25 % (€)", 43.8, 25 + 75 * 0.25)
ok("total avec la contribution sur les hauts revenus à 3 et 4 % (€)", 50, 25 + 75 * 0.335, 0.5)
ok("baisse à 30 % : 0,014 x 82", 0.014 * 82, PFU["30"]["statique"], 0.01)
ok("baisse à 30 %, retenu", 1.2, -B["2032"]["pfu_30"], 0.001)
ok("livrets hors LEP", 1.04, B["2032"]["livrets_epargne_logement"], 0.005)
ok("assurance-vie", 0.58, B["2032"]["assurance_vie"], 0.005)
ok("livrets + assurance-vie, 2032", 1.6, B["2032"]["livrets_epargne_logement"] + B["2032"]["assurance_vie"])
for a, v in (("2028", 0.3), ("2029", 0.6), ("2030", 1.0), ("2031", 1.3), ("2032", 1.6)):
    ok(f"livrets + assurance-vie {a} (un cinquième par an)", v, B[a]["livrets_epargne_logement"] + B[a]["assurance_vie"], 0.051)
ok("variante à 25 %, avec réaction", 3.8, PFU["25"]["central"])
ok("variante à 25 %, sans réaction", 5.2, PFU["25"]["statique"])
print(f"\n{n} vérifications passées.")
