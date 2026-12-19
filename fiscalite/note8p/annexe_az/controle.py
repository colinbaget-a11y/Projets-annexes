"""Contrôle de cohérence de l'annexe A-Z : refait les calculs clés du texte et vérifie qu'ils figurent dans le Markdown.

Lancer depuis fiscalite/ : python3 note8p/annexe_az/controle.py  (après build_annexe.py)
"""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
N8 = ICI.parent
md = (ICI / "annexe_chiffrages_A_Z.md").read_text(encoding="utf-8").replace("\u00a0", " ")
J = lambda p: json.loads((N8 / p).read_text(encoding="utf-8"))  # noqa: E731
B = J("sorties/bouclage5.json")["annuel"]
P5 = J("sorties/pfu5.json")
IRF = J("ir_simple/sorties/ir_lisse_final.json")
IRB = J("ir_simple/sorties/ir_simple.json")["budget"]
PAR = J("parametres.json")
F3 = J("sorties/foncier3.json")
FO = F3["annuel_par_scenario"][PAR["scenario_foncier"]]
n = 0


def ok(cond, msg):
    global n
    if not cond:
        raise SystemExit("ÉCART : " + msg)
    n += 1


def fr(x, d):
    return f"{x:,.{d}f}".replace(",", " ").replace(".", ",")


def present(txt):
    ok(txt in md, f"absent du texte : {txt!r}")


# 1. IR : chaîne de la recette
robs = IRB["IR_net"] + IRB["CSG_ccss_total"] + IRB["CRDS"]
A = IRB["RICI_kept_new"] + IRB["DP_kept"] + IRB["CEHR_bar"]
H = 0.85 * IRB["E_ext"] - 0.15 * (IRB["R_supp"] + IRB["DP_supp"] + IRB["dons_old"] - IRB["dons_new"])
ok(abs(robs + A - H - IRF["cible"]) < 0.01, f"R* = {robs + A - H:.3f} contre {IRF['cible']:.3f}")
ok(abs(IRF["cible"] + IRF["env"] - IRF["besoin"]) < 0.01, "besoin = cible + enveloppe familles")
ok(abs(IRB["RICI"] - IRB["CI_etr"] - IRB["R_supp"] - (IRB["dons_old"] - IRB["dons_new"]) - IRB["RICI_kept_new"]) < 0.01,
   "avantages gardés")
present(f"**{fr(IRF['cible'], 2)} Md€**")
present(f"**{fr(IRF['y_demi'], 0)} €**")
baisse = 1 - IRF["besoin"] / IRF["recette_bareme_actuel"]
ok(abs(baisse - 0.1875) < 0.001, f"baisse moyenne {baisse:.4f}")
present(f"**les taux baissent de {fr(100 * baisse, 1)} % en moyenne**")
TX = IRF["taux"]
ok(TX["300000"]["auj"] > 0.55 and TX["600000"]["auj"] > 0.555, "taux actuel en haut avec la CEHR")
ok(abs(45 * 0.924 + 10.7 - 100 * TX["220000"]["auj"]) < 0.1, "45 x 0,924 + 10,7")
ok(abs(1 - (100 * TX["220000"]["auj"] - 100 * TX["20000"]["auj"]) / 45 - 0.076) < 0.001, "part sortie de l'assiette : 7,6 %")
present(fr(100 * TX["300000"]["auj"], 1))
ok("52,3 | 46,9" not in md and "48 %" not in md, "ancienne valeur 52,3 à 300 000 €")
# exemple Smic
import math
y = 19179 - 500
yd = IRF["y_demi"]
T = 0.08 * y + (IRF["haut"] - 0.08) * (y - yd * math.atan(y / yd))
ok(abs(T - 1785) < 2, f"Smic : {T:.0f}")
ok("1\\,785" in md, "exemple Smic dans le texte")
TP = P5["taux_retenu"]
ok(abs(TP - 0.30) < 1e-9 and not P5["livrets_dans_assiette"], "scénario central : PFU à 30 %, livrets hors de l'assiette")
ok(abs(25 + 75 * TP - 47.5) < 1e-9 and abs(25 + 75 * 0.314 - 48.55) < 1e-9, "imposition d'un bénéfice distribué")
ok(abs(25 + 75 * (TP + 0.04) - 50.5) < 1e-9, "bénéfice distribué avec la contribution sur les hauts revenus")
present("47,5 %")
present("50,5 %")
ok("45,3" not in md and "48,3 %" not in md, "ancienne imposition d'un bénéfice distribué (PFU à 27 %)")
ok(abs(2.35 * 0.8 - B["2032"]["heures_sup_cotisations"]) < 0.01, "heures supplémentaires")

# 2. foncier
t, X = PAR["foncier"]["taux_sol_national"], PAR["foncier"]["part_dmto_supprimee"]
ok(abs(t - 0.0025) < 1e-12 and X == 0.5, "scénario central : 0,25 % du sol, droits divisés par deux")
E = t * 6655.9 * 0.03 / (0.03 + t)
ok(abs(E - 15.36) < 0.005, f"taxe sur le sol {E:.3f}")
ok(abs(E - FO["2032"]["taxe_fonciere_nouvelle"]) < 0.005, "taxe sur le sol : texte = foncier3.json")
present("**15,36 Md€**")
ok(abs(16.15 * 0.665 / 0.571 - 18.81) < 0.01, "DMTO moyen (totalité)")
ok(abs(X * 16.15 * 0.665 / 0.571 + FO["2032"]["dmto"]) < 0.01, "moitié des DMTO = foncier3.json")
present("**9,4 Md€**")
ok(abs(3000 / (0.03 + t) - 92308) < 1, "exemple terrain")
present("92 300 €")
ok(abs(100 * t / (0.03 + t) - 7.69) < 0.01, "baisse de la valeur du sol 7,7 %")
ok(abs((0.20 * 0.21 + 0.25 * 0.17) * E + FO["2032"]["deductibilite_is_ir"]) < 0.01, "déductibilité")
ok(abs(FO["2032"]["taxe_fonciere_nouvelle"] + FO["2032"]["dmto"] + FO["2032"]["report_paiement"]
       + FO["2032"]["deductibilite_is_ir"] + FO["2032"]["calendrier_ventes"] - FO["2032"]["net"]) < 0.005, "foncier net 2032")
ok(abs(FO["2032"]["net"] - 4.17) < 0.01 and abs(FO["2040"]["net"] - 4.38) < 0.01, "foncier net : 4,17 en 2032, 4,38 en 2040")
ok("28,5" not in md.split("# 2. Foncier")[1].split("# 3. Imp")[0] and "14,3" not in md, "anciens chiffres du foncier à 0,5 %")
ok("suppression des droits de mutation" not in md and "droits de mutation supprimés" not in md.lower(), "droits supprimés en entier")
ok(200 + 4 * 75 == 500 and abs(1e6 / 500e6 - 0.002) < 1e-12, "exemple commune")

# 3. IS
d = 0.25 * 0.75 * 0.5 * (84 * (1 - 0.116) + 31 * (1 - 1 / 6))
ok(abs(d - 9.4) < 0.1, f"premier exercice {d:.2f}")
ok(abs(0.25 * 35 * (1.0337 ** 4 - 1) - 1.24) < 0.01, "pertes")
ok(abs(100 * 1.0337 ** 4 - 114) < 0.5, "exemple 114 €")
ok(abs((7.382 - 5.2) * 0.8 - B["2032"]["cir_tiers_restant"]) < 0.005, "crédit d'impôt recherche")
ok(abs(0.10 * 42500 - 4250) < 1e-9, "taux réduit 4 250 €")
present("**1,75 Md€**")
# exemple machine : impôt total identique
ok(5 * 20 == 10 + 4 * 22.5, "exemple machine")

# 4. PFU
R = P5["resultats"]["sans_livrets"]                 # scénario central
ok(abs(R["recette"] / R["base"] * 100 - R["baisse_points"]) < 0.005, "Δi")
ok(abs(31.4 - R["baisse_points"] - R["pfu"]) < 0.005, "taux exact")
present("**29,71 %**")
lig = {l["cle"]: l for l in P5["lignes"]}
ok(abs(P5["donnees"]["base_pfu_actuelle"] + sum(l["assiette"] for k, l in lig.items() if k not in ("lep", "livrets")) - R["base"]) < 0.005,
   "assiette centrale = somme des lignes hors livrets")
ok(abs(sum(l["recette_taux_actuel"] for k, l in lig.items() if k not in ("lep", "livrets")) - R["recette"]) < 0.005,
   "recette centrale = somme des lignes hors livrets")
marge = R["recette"] - (0.314 - TP) * R["base"]
ok(abs(marge - P5["marge_taux_retenu"]) < 0.002 and abs(marge - 0.29) < 0.005, f"marge à 30 % : {marge:.3f}")
ok(abs(P5["trajectoire_solde"]["2032"] - B["2032"]["pfu_assiette_large"]) < 0.005, "épargne : pfu5 = bouclage")
RV, VAR = P5["resultats"]["lep_garde"], P5["variante_avec_livrets"]     # variante avec les livrets
ok(abs(31.4 - RV["baisse_points"] - RV["pfu"]) < 0.005, "variante : taux exact")
ok(abs(605 * 0.017 - 10.29) < 0.01, "intérêts des livrets")
ok(abs(RV["base"] - R["base"] - lig["livrets"]["assiette"]) < 0.005, "variante = central + livrets")
ok(abs(RV["recette"] - (0.314 - 0.28) * RV["base"] - VAR["marge"]) < 0.002 and abs(VAR["marge"] - 1.23) < 0.005, "variante : marge à 28 %")
ok(abs(RV["recette"] - (0.314 - TP) * RV["base"] - VAR["marge_au_taux_retenu"]) < 0.002, "variante : marge à 30 %")
present("**26,87 %**")
present("1,23 Md€")
ok(abs(B["2040"]["reserve_plus_values"] / (TP / 0.314) * (0.27 / 0.314) - 0.73) < 0.01, "réserve plus-values : rapport 30/31,4")

# 5. bouclage : la somme des lignes donne le solde
for a, v in B.items():
    s = sum(x for k, x in v.items() if k not in ("solde", "reserve_plus_values") and isinstance(x, (int, float)))
    ok(abs(s - v["solde"]) < 0.01, f"solde {a} : {s:.3f} contre {v['solde']:.3f}")
present("+2,52")
present("+4,67")
present("−7,52")
C = J("sorties/bouclage5.json")["calendriers"]
ok(abs(C["B"]["annuel"]["2032"]["solde"] - 0.55) < 0.01 and abs(C["C"]["annuel"]["2032"]["solde"] + 0.55) < 0.01, "calendriers B et C en 2032")
present("−9,72")
present("−10,19")
ok("+4,61" not in md and "+6,94" not in md, "ancien solde")

print(f"{n} vérifications passées")
