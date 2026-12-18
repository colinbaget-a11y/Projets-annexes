"""Bouclage v5 (orientations du 18/12/2026, soir : PFU à assiette large rendu par une baisse du taux ; niches d'IS
restantes). Diffère de bouclage4.py par trois lignes : « pfu_assiette_large » (pfu5.json) remplace « pfu_30 »,
« assurance_vie » et « livrets_epargne_logement » ; « is_niches_sectorielles » (is7.json, nouvelles suppressions,
« is_boite_brevets » et « is_deduction_des_2028 » (is8.json, décision du 18/12 au soir),
moitié en 2029, en entier dès 2030, comme les crédits culture) ; la réserve des plus-values à la succession suit le
nouveau taux du PFU (proportionnellement). Le reste est identique à bouclage4.py :

Bouclage v4 : solde public de l'ensemble des mesures, années de caisse, Md€ de 2025.

Entrées : foncier3.json (scénario central `parametres.json:scenario_foncier`, taxe nationale de 0,5 % sur le sol et
suppression des droits de mutation ; `calendriers` A, B, C), is5.json (taux réduit, crédits culture, déduction
immédiate, revalorisation des déficits ; doublons de la partie III retirés), ircsg4.json (`annuel_final` : fusion à
recette constante), pfu_options.json (PFU ramené à 30 %), pfu3.json (fin de l'effacement des plus-values : réserve non
comptée), parametres.json:niches_1812 (niches supprimées en plus le 18/12/2026 : cotisations des heures
supplémentaires, tiers restant du CIR, niches outre-mer de l'IS, assurance-vie, livrets réglementés). Après 2040, l'impôt sur les sociétés, l'impôt sur le revenu et le PFU sont en régime permanent : on prolonge
leurs valeurs de 2040 (montants constants en euros de 2025) ; le foncier suit sa propre trajectoire jusqu'en 2050.
Sorties : sorties/bouclage5.json (« annuel » : scénario central 2027-2040 ; « calendriers » : A, B, C, 2027-2050, avec
solde cumulé, déficit annuel maximal et besoin de financement cumulé maximal) et bouclage4.txt.
"""
import json
from pathlib import Path

S = Path(__file__).resolve().parent.parent / "sorties"
L = lambda n: json.loads((S / n).read_text(encoding="utf-8"))
F3 = L("foncier3.json")
FO, IR = F3["annuel_par_scenario"][json.loads((Path(__file__).resolve().parent.parent / "parametres.json").read_text(encoding="utf-8"))["scenario_foncier"]], L("ircsg4.json")
PF = L("pfu3.json")["annuel"]
P5 = L("pfu5.json")
IS7 = L("is7.json")
NICHES_IS7 = IS7["totaux"]["N"]
IS8 = L("is8.json")   # boîte à brevets supprimée (moitié du coût) ; déduction de 50 % dès l'exercice 2028, logiciels compris
_IX = L("pal.json")["pertes"]["national"]["indexation_cout_regime_Md"]
PERTES = {int(a): v for a, v in _IX["montee_en_charge_indicative"].items()}
PERTES_REGIME = _IX["central"]
Y = [str(a) for a in range(2027, 2041)]
_P = json.loads((S.parent / "parametres.json").read_text(encoding="utf-8"))
G, AREF = _P["croissance_nominale"], _P["annee_reference"]
D = lambda y: (1 + G) ** (int(y) - AREF)
K25 = (1 + G) ** (AREF - 2025)          # niveaux 2025 (foncier, impôt sur le revenu, pertes) portés en euros de l'année de référence
_N18 = _P["niches_1812"]
_ST = _P["surtaxe_is"]
SURTAXE = _ST["rendement_2027_plf_Md"] * _ST["taux_texte_493"] / _ST["taux_plf"] / (1 + G) ** (2027 - AREF)
# CIR : coût des Voies et moyens du PLF 2027 (dépense 200302, prévision 2027 : 7,382 Md€ ; réalisé 2025 : 7,273),
# moins les 5,2 Md€ comptés en partie III. Remplace l'ancien 7,8 - 5,2 = 2,6 (contrôle du 18/12/2026).
import csv as _csv
_VM = {r["code"]: r for r in _csv.DictReader(open(Path(__file__).resolve().parent.parent / "ir_simple/donnees/vm_plf2027_tome2.csv", encoding="utf-8"))}
CIR_VM_2027 = int(_VM["200302"]["p2027"]) / 1000
CIR_PARTIE_III = 5.2
CIR_RESTE = CIR_VM_2027 - CIR_PARTIE_III
_A18 = _N18["annee_depart"]
_DB = _P["doublons_partie3"]
_NP = json.loads((S / "is3.json").read_text(encoding="utf-8"))["niches_paquet"]
_F = _DB["facteurs_prudents"]
PART_NICHES = (sum(_F[k] * _NP[k]["montant_2026"] for k in _DB["niches_is_conservees"])
               / sum(_F[k] * _NP[k]["montant_2026"] for k in _F))       # part des niches d'IS qui restent à cette partie
IS5 = json.loads((Path(__file__).resolve().parent.parent / "sorties" / "is5.json").read_text(encoding="utf-8"))["100" if json.loads((Path(__file__).resolve().parent.parent / "parametres.json").read_text(encoding="utf-8")).get("deduction_taux_final", 1.0) >= 1.0 else "50"]["composantes"]
Y50 = [str(a) for a in range(2027, 2051)]
cap = lambda y: y if int(y) <= 2040 else "2040"          # régime permanent de l'IS, de l'IR et du PFU après 2040


def _part_epargne(y):
    """Part de l'avantage des livrets et de l'assurance-vie déjà supprimée : 1/5 en 2028, ..., 5/5 à partir de 2032."""
    return min(1.0, max(0.0, (int(y) - _A18 + 1) / _N18.get("epargne_extinction_annees", 1)))


def ligne_annee(y, f):
    """Une année de caisse ; f = trajectoire foncière de l'année (foncier3.json)."""
    yc = cap(y)
    r = IR["annuel_final"][yc]
    is_net = sum(IS5[k][yc] for k in ("taux_reduit", "culture", "deduction")) * K25
    ligne = {"foncier_taxe_sol": K25 * f["taxe_fonciere_nouvelle"], "foncier_dmto": K25 * f["dmto"],
             "foncier_autres": K25 * (f["net"] - f["taxe_fonciere_nouvelle"] - f["dmto"]),
             "is_net_prudent": is_net,
             "is_revalorisation_deficits": K25 * IS5["deficits"][yc],
             "ir_financement_externe": K25 * (r["ircsg_total"] - (_P.get("ajustement_droit_2032", 0.0) if int(yc) >= 2029 else 0.0)),   # neutre par rapport au droit de 2032
             "pfu_assiette_large": K25 * P5["trajectoire_solde"][yc],
             "reserve_plus_values": K25 * PF[yc]["fin_effacement_prudent"] * P5["pfu_par_annee"][yc] / 31.4,
             # niches supprimées en plus le 18/12/2026 (parametres.json:niches_1812), Md€ de 2025
             "heures_sup_cotisations": (K25 * _N18["heures_sup_cotisations_salariales_Md"]
                                        * (1 - _N18["taux_marginal_nouvel_impot_heures_sup"]) if int(y) >= _A18 else 0.0),
             "cir_tiers_restant": (CIR_RESTE * _N18["cir_tiers_restant_decote"]
                                   if int(y) >= _N18["cir_tiers_restant_annee"] else 0.0),   # 7,38 - 5,2 = 2,18 Md€, décote de 20 %
             "is_outre_mer": K25 * _N18["outre_mer_is_Md"] * (0.5 if int(y) == _A18 else (1.0 if int(y) > _A18 else 0.0)),
             "is_niches_sectorielles": K25 * NICHES_IS7 * (0.5 if int(y) == 2029 else (1.0 if int(y) >= 2030 else 0.0)),
             "is_boite_brevets": K25 * IS8["brevets"][yc],
             "is_deduction_des_2028": K25 * IS8["surcout_50"][yc],
             # retour à 25 % pour tous : la contribution exceptionnelle des grands groupes (2025-2027) n'est pas reconduite.
             # Rendement 2027 (5 Md€ au PLF, porté aux taux du texte adopté) exprimé en euros de l'année de référence.
             "is_fin_surtaxe": (-SURTAXE if int(y) >= _ST["annee_depart"] else 0.0),
             # 25 % pour tous : fin de la contribution sociale sur les bénéfices (3,3 % de l'IS des grandes sociétés)
             "is_fin_csb": (-_P["csb_is"]["rendement_Md"] if int(y) >= _P["csb_is"]["annee_depart"] else 0.0)}
    ligne["solde"] = sum(v for k, v in ligne.items() if k not in ("reserve_plus_values",))
    return ligne


res = {y: ligne_annee(y, FO[y]) for y in Y}
CAL = {}
for k, tr in F3["calendriers"].items():
    an = {y: ligne_annee(y, tr[y]) for y in Y50}
    cum, c, besoin = {}, 0.0, 0.0
    for y in Y50:
        c += an[y]["solde"]
        cum[y] = c
        besoin = min(besoin, c)
    fon = {y: an[y]["foncier_taxe_sol"] + an[y]["foncier_dmto"] + an[y]["foncier_autres"] for y in Y50}
    CAL[k] = dict(annuel=an, cumul=cum, foncier_net=fon,
                  deficit_annuel_max=min(0.0, min(an[y]["solde"] for y in Y50)),
                  annee_deficit_max=min(Y50, key=lambda y: an[y]["solde"]),
                  besoin_financement_cumule_max=besoin,
                  annee_besoin_max=min(Y50, key=lambda y: cum[y]),
                  annees_deficit=[y for y in Y50 if an[y]["solde"] < -0.005],
                  cumul_2028_2050=sum(an[y]["solde"] for y in Y50 if int(y) >= 2028))
(S / "bouclage5.json").write_text(json.dumps({"annuel": res, "calendriers": CAL, "notes": __doc__}, ensure_ascii=False,
                                             indent=1), encoding="utf-8")
txt = "\n".join(f"{y} " + " ".join(f"{k}={v:+.2f}" for k, v in res[y].items()) for y in Y)
for k, v in CAL.items():
    txt += (f"\n\n[CALENDRIER {k}] solde : " + " ; ".join(f"{y} {v['annuel'][y]['solde']:+.2f}" for y in Y50)
            + f"\n  foncier net : " + " ; ".join(f"{y} {v['foncier_net'][y]:+.2f}" for y in Y50)
            + f"\n  cumul : " + " ; ".join(f"{y} {v['cumul'][y]:+.1f}" for y in Y50)
            + f"\n  déficit annuel maximal {v['deficit_annuel_max']:+.2f} ({v['annee_deficit_max']}) ; besoin de"
              f" financement cumulé maximal {v['besoin_financement_cumule_max']:+.2f} ({v['annee_besoin_max']}) ;"
              f" années en déficit {', '.join(v['annees_deficit']) or 'aucune'}")
(S / "bouclage5.txt").write_text(txt + "\n", encoding="utf-8")
print(txt)
print("solde min", round(min(res[y]["solde"] for y in Y), 2))
