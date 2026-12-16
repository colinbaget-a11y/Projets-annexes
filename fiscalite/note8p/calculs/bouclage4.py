"""Bouclage v4 (scénario central unique) : solde ≥ 0,5 Md€ chaque année de 2027 à 2040, sans dette.

Entrées (années de caisse) : is4.json (`is_recette_nette_bloc_is_prudent` : taux réduit prudent, niches hors CIR
prudentes, suppression du CIR prudente, déduction immédiate et réinvestissement), foncier3.json (B_E10 : taxe nationale
sur le sol, DMTO, report, déductibilité, calendrier), ircsg4.json (`annuel_final` : fusion à recette constante et
financement externe reçu), pfu4.json/pfu3.json (fin de l'effacement, prudent : réserve). Séries IS déflatées de 3 %/an
(euros de 2027 environ). Marge de sécurité : 0,5 Md€ par an. Sorties : sorties/bouclage4.json et .txt.
"""
import json
from pathlib import Path

S = Path(__file__).resolve().parent.parent / "sorties"
L = lambda n: json.loads((S / n).read_text(encoding="utf-8"))
IS, FO, IR = L("is4.json")["annuel_caisse"], L("foncier3.json")["annuel_par_scenario"][json.loads((Path(__file__).resolve().parent.parent / "parametres.json").read_text(encoding="utf-8"))["scenario_foncier"]], L("ircsg4.json")
PF = L("pfu3.json")["annuel"]
PFU30 = L("pfu_options.json")["30"]["central"]   # PFU ramené de 31,4 à 30 % (année de départ : parametres.json), Md€ de 2025
_IX = L("pal.json")["pertes"]["national"]["indexation_cout_regime_Md"]
PERTES = {int(a): v for a, v in _IX["montee_en_charge_indicative"].items()}
PERTES_REGIME = _IX["central"]
Y = [str(a) for a in range(2027, 2041)]
_P = json.loads((S.parent / "parametres.json").read_text(encoding="utf-8"))
G, AREF = _P["croissance_nominale"], _P["annee_reference"]
D = lambda y: (1 + G) ** (int(y) - AREF)
K25 = (1 + G) ** (AREF - 2025)          # niveaux 2025 (foncier, impôt sur le revenu, pertes) portés en euros de l'année de référence
_DB = _P["doublons_partie3"]
_NP = json.loads((S / "is3.json").read_text(encoding="utf-8"))["niches_paquet"]
_F = _DB["facteurs_prudents"]
PART_NICHES = (sum(_F[k] * _NP[k]["montant_2026"] for k in _DB["niches_is_conservees"])
               / sum(_F[k] * _NP[k]["montant_2026"] for k in _F))       # part des niches d'IS qui restent à cette partie
IS5 = json.loads((Path(__file__).resolve().parent.parent / "sorties" / "is5.json").read_text(encoding="utf-8"))["100" if json.loads((Path(__file__).resolve().parent.parent / "parametres.json").read_text(encoding="utf-8")).get("deduction_taux_final", 1.0) >= 1.0 else "50"]["composantes"]
res = {}
for y in Y:
    i, f, r = IS[y], FO[y], IR["annuel_final"][y]
    # doublons avec la partie III retirés : CIR (recentré en partie III) et niches mécénat, zonages, crédit famille
    # calendrier 2028 (is5.json : séries de is4 décalées, Md€ de 2025, doublons déjà retirés)
    is_net = sum(IS5[k][y] for k in ("taux_reduit", "culture", "deduction")) * K25
    ligne = {"foncier_taxe_sol": K25 * f["taxe_fonciere_nouvelle"], "foncier_dmto": K25 * f["dmto"],
             "foncier_autres": K25 * (f["net"] - f["taxe_fonciere_nouvelle"] - f["dmto"]),
             "is_net_prudent": is_net,
             "is_revalorisation_deficits": K25 * IS5["deficits"][y],
             "ir_financement_externe": K25 * (r["ircsg_total"] - (_P.get("ajustement_droit_2032", 0.0) if int(y) >= 2029 else 0.0)),   # neutre par rapport au droit de 2032
             "pfu_30": -K25 * PFU30 if int(y) >= _P.get("pfu_30_annee_depart", 2027) else 0.0,
             "reserve_plus_values": K25 * PF[y]["fin_effacement_prudent"],
             "variante_cir_tiers_restant": (2.6 * 0.8 if int(y) >= 2032 else 0.0)}   # tiers restant après le recentrage de la partie III (7,8 → 2,6 Md€), décote de 20 %
    ligne["solde"] = sum(v for k, v in ligne.items() if k not in ("reserve_plus_values", "variante_cir_tiers_restant"))
    res[y] = ligne
(S / "bouclage4.json").write_text(json.dumps({"annuel": res, "notes": __doc__}, ensure_ascii=False, indent=1),
                                  encoding="utf-8")
txt = "\n".join(f"{y} " + " ".join(f"{k}={v:+.2f}" for k, v in res[y].items()) for y in Y)
(S / "bouclage4.txt").write_text(txt + "\n", encoding="utf-8")
print(txt)
print("solde min", round(min(res[y]["solde"] for y in Y), 2))
