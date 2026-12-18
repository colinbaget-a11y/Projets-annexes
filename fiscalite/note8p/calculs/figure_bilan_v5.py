"""Figure de bilan (v5) : ce que la réforme prélève et ce qu'elle rend, mesure par mesure, en régime de croisière
(recettes de 2040, euros de 2027 environ, Md€ arrondis).

Sources : sorties/ircsg4.json (cascade_categories et cascade_brute : décomposition séquentielle, statique, du nouvel
impôt sur le revenu) ; foncier3.json (B_E10, 2040) ; is4.json (annuel_caisse 2040, lignes prudentes, déflatées de
3 %/an) ; pal.json (revalorisation des déficits reportables, régime permanent) ; bouclage4.json (solde).
Sortie : figures/figure_bilan.{pdf,png} et figure_bilan_source.tex ; sorties/bilan_v5.json.
"""
import json
import sys
from pathlib import Path

D = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(D))
from charte import AUJ, PROP, HAUSSE, ENCRE, ENCRE2, PLEINE, plt, axes, sauver, _fr  # noqa: E402

S = D / "sorties"
L = lambda n: json.loads((S / n).read_text(encoding="utf-8"))  # noqa: E731
IR = L("ircsg4.json")
K = IR["cascade_categories"]
CB = {c["etape"]: c["Md"] for c in IR["cascade_brute"]}
C = L("is4.json")["annuel_caisse"]["2040"]
F = L("foncier3.json")["annuel_par_scenario"][json.loads((Path(__file__).resolve().parent.parent / "parametres.json").read_text(encoding="utf-8"))["scenario_foncier"]]["2040"]
PX = L("pal.json")["pertes"]["national"]["indexation_cout_regime_Md"]["central"]
B = L("bouclage4.json")["annuel"]["2040"]
BA = L("bouclage4.json")["annuel"]
PAR = json.loads((Path(__file__).resolve().parent.parent / "parametres.json").read_text(encoding="utf-8"))
F3 = L("foncier3.json")
TX = F3["scenarios"][PAR["scenario_foncier"]]["taux"]
AS = F3["assiette"]
COM_SOL, COM_BATI = TX["tc_sol"] / 100 * TX["sol_apres"], TX["tc_bati"] / 100 * AS["bati"]
PART_SOL = AS["sol"] / (AS["sol"] + AS["bati"])          # convention : aujourd'hui, taux unique sur la valeur totale
TRANSFERT = COM_SOL - (COM_SOL + COM_BATI) * PART_SOL
G, AREF = PAR["croissance_nominale"], PAR["annee_reference"]
K25 = (1 + G) ** (AREF - 2025)
d = (1 + G) ** (2040 - AREF)

FA = L("foncier3.json")["annuel_par_scenario"][PAR["scenario_foncier"]]
CA = L("is4.json")["annuel_caisse"]
PXA = {int(a): v for a, v in L("pal.json")["pertes"]["national"]["indexation_cout_regime_Md"]["montee_en_charge_indicative"].items()}


# corrections issues de la vérification à la source (sorties/verification_bilan_ir.md) : Girardin éteint avant 2032 en droit
# actuel (0,894) ; abattement des personnes âgées calé sur les Voies et moyens (0,419) ; 1,33 Md€ de CSG induite par la fin de
# l'abattement de 10 % reclassés dans la ligne CSG. Le barème a été recalé d'autant (parametres.json).
GIR, AGE_VM, CSG_ABAT = 0.894, 0.419, 1.33
ND = {k: v["recette_croisiere_Md"] for k, v in IR["recette_niches_par_dispositif"]["par_dispositif"].items()}
PRINC = ("emploi_domicile", "epargne_salariale", "heures_sup", "dons", "garde", "demi_parts")
assert abs(sum(ND.values()) - K["vraies_niches"]) < 0.01
assert abs(CB["abatpen"] + CB["age"] + CB["csg_ret"] - K["alignement_pensions"]) < 0.01


_DB = PAR["doublons_partie3"]
_NP = L("is3.json")["niches_paquet"]
_F = _DB["facteurs_prudents"]
PART_NICHES = (sum(_F[k] * _NP[k]["montant_2026"] for k in _DB["niches_is_conservees"])
               / sum(_F[k] * _NP[k]["montant_2026"] for k in _F))   # CIR, mécénat, zonages, crédit famille : partie III

_NR = json.loads((D / "ir_simple/sorties/note_report.json").read_text(encoding="utf-8"))
NR, NRA = _NR["tab2"], _NR["abattement"]
IS5 = json.loads((Path(__file__).resolve().parent.parent / "sorties" / "is5.json").read_text(encoding="utf-8"))["100" if json.loads((Path(__file__).resolve().parent.parent / "parametres.json").read_text(encoding="utf-8")).get("deduction_taux_final", 1.0) >= 1.0 else "50"]["composantes"]


def blocs(an):
    """Lignes du bilan pour une année de caisse (euros de 2027 environ). L'impôt sur le revenu est en régime installé
    dès 2030 (décomposition statique) : mêmes valeurs en 2032 et en 2040."""
    f, c, dd = FA[str(an)], CA[str(an)], (1 + G) ** (an - AREF)
    px = PXA.get(an, PX if an >= 2032 else 0.0)
    return [
        # barème lissé retenu le 18/12/2026 : calcul direct (ir_simple/note_report.py), plus de cascade du modèle
        ("Nouvel impôt sur le revenu", [
            ("Assiette élargie, aux taux réels d'aujourd'hui", NR["elargissement"]),
            (f"Abattement de {_fr(round(NRA, -1))} € par enfant", NR["enfants"]),
            ("Baisse des taux (nouveau barème)", NR["baisse"]),
            ("Heures supplémentaires : fin de l'exonération de cotisations salariales", BA[str(an)]["heures_sup_cotisations"]),
        ]),
        ("Fiscalité foncière", [
            ("Taxe communale sur le bâti : valeur de marché, même recette", 0.0),
            ("Taxe communale sur le sol : valeur de marché, même recette", 0.0),
            ("Taxe nationale sur la valeur du sol", K25 * (f["net"] - f["dmto"])),
            ("Droits de mutation supprimés", K25 * f["dmto"]),
        ]),
        ("Impôt sur les sociétés", [
            ("Fin du taux réduit", K25 * IS5["taux_reduit"][str(an)]),          # calendrier 2028 (is5.json)
            ("Fin des crédits d'impôt culture", K25 * IS5["culture"][str(an)]),
            ("Déduction immédiate des investissements", K25 * IS5["deduction"][str(an)]),
            ("Revalorisation des déficits reportables", K25 * IS5["deficits"][str(an)]),
            ("Fin du crédit d'impôt recherche (dernier tiers)", BA[str(an)]["cir_tiers_restant"]),
            ("Fin des niches outre-mer", BA[str(an)]["is_outre_mer"]),
        ]),
        ("Épargne", [
            ("Prélèvement forfaitaire unique : retour de 31,4 % à 30 %", BA[str(an)]["pfu_30"]),
            ("Fin des avantages de l'assurance-vie", BA[str(an)]["assurance_vie"]),
            ("Fin des exonérations des livrets (hors LEP) et de l'épargne logement", BA[str(an)]["livrets_epargne_logement"]),
        ]),
    ]


ANNEE = 2032          # année affichée (transition de la déduction immédiate en cours)
B40, B32 = blocs(2040), blocs(2032)
BLOCS = B32
V32 = {}
for t, it in B32:
    V32[t] = sum(v for _, v in it)
    for l, v in it:
        V32[l] = v
V32["Solde de l'ensemble"] = sum(v for _, it in B32 for _, v in it)
assert abs(V32["Solde de l'ensemble"] - L("bouclage4.json")["annuel"]["2032"]["solde"]) < 0.05
lignes, ytick, y = [], [], 0
for titre, items in BLOCS:
    st = sum(v for _, v in items)
    lignes.append(("titre", titre, st, y))
    y -= 1
    for lab, v in items:
        lignes.append(("item", lab, v, y))
        y -= 1
    y -= 0.4
solde = sum(v for _, it in BLOCS for _, v in it)
assert abs(solde - L("bouclage4.json")["annuel"][str(ANNEE)]["solde"]) < 0.05
lignes.append(("solde", "Solde de l'ensemble", solde, y))
# options non retenues (hors solde) : baisse du PFU (sorties/pfu_options.json, après réaction)
PO = L("pfu_options.json")
y -= 1.4
OPTS = []
for k, lib in (("25", "Option : prélèvement forfaitaire unique à 25 %"),):
    # coût au-delà du retour à 30 %, à méthode égale (les deux taux après réaction, élasticité 0,77, comme la note
    # en 3.4) : le 30 % après réaction vaut statique × (1 − 0,30 × 0,77 × hausse du taux net / 1,4 point) ≈ 0,76
    c30 = PO["30"]["statique"] * (1 - 0.30 * 0.77 * PO["30"]["hausse_taux_net_pct"] / 100 / 0.014)
    v = -(PO[k]["central"] - c30)
    OPTS.append((lib, v, y))
    V32[lib] = v
    y -= 1


def lab(v, t=""):
    if "même recette" in t:
        return "0"
    r = round(v)
    if r == 0:
        return "≈ 0"
    return ("+" if r > 0 else "−") + _fr(abs(r))


fig, ax = plt.subplots(figsize=(PLEINE, 5.0))
for typ, t, v, yy in lignes:
    if typ == "item":
        ax.barh(yy, v, color=HAUSSE if v > 0 else PROP, height=0.66, zorder=2)
        ax.text(v + (0.9 if v >= 0 else -0.9), yy, lab(v, t), va="center", ha="left" if v >= 0 else "right", fontsize=7.2,
                color=ENCRE2)
    else:
        ax.barh(yy, v, color=AUJ, height=0.66, zorder=2)
        ax.text(v + (0.9 if v >= 0 else -0.9), yy, lab(v), va="center", ha="left" if v >= 0 else "right", fontsize=7.4,
                color=ENCRE, fontweight="bold")
ax.text(-68, lignes[0][3] + 0.9, f"Recettes de {ANNEE}", ha="left", fontsize=7.2, color=ENCRE, fontweight="bold")
for lib, v, yy in OPTS:
    ax.barh(yy, v, color="white", edgecolor=HAUSSE, hatch="////", height=0.66, zorder=2, lw=0.8)
    ax.text(v - 1.2, yy, f"−{_fr(abs(v), 1)}  (solde : +{_fr(solde + v, 1)})", va="center", ha="right", fontsize=7.2, color=HAUSSE)
lignes += [("option", lib, v, yy) for lib, v, yy in OPTS]
ax.axvline(0, color=ENCRE2, lw=0.7)
ax.set_yticks([l[3] for l in lignes])
ax.set_yticklabels([l[1] for l in lignes], fontsize=7.2)
for tl, l in zip(ax.get_yticklabels(), lignes):
    if l[0] == "option":
        tl.set_color(HAUSSE)
        tl.set_fontstyle("italic")
    elif l[0] != "item":
        tl.set_fontweight("bold")
        tl.set_color(ENCRE)
ax.set_xlim(-70, 86)
ax.set_xticks([-60, -40, -20, 0, 20, 40, 60, 80])
ax.set_xlabel(f"Milliards d'euros en {ANNEE} (+ : l'État prélève davantage ; − : il prélève moins)",
              fontsize=7)
axes(ax, grille="x")
ax.spines["left"].set_visible(False)
ax.tick_params(axis="y", length=0)
_B = L("bouclage4.json")["annuel"]
TRANS33 = f"la marge de l'ensemble est de {_fr(_B['2031']['solde'], 0)} Md€ en 2031, au plus fort de ce coût"
M40 = _fr(_B["2040"]["solde"], 0)
sauver(fig, "figure_bilan",
       "calculs des auteurs : revenus déclarés en 2024 (DGFiP, IRCOM), recettes constatées de l'impôt sur le revenu, de la"
       " CSG et de la CRDS ; quotient familial : CPO (2024) ; foncier : DVF et comptes de patrimoine (Insee) ;"
       " impôt sur les sociétés : recettes 2025 (Insee) ; annexes B à F.",
       "Recettes de 2032, en Md€ de 2025 (montants rapportés à l'économie de 2025), arrondies au milliard. Gris : total de chaque bloc. Impôt sur le revenu :"
       " avant réaction des comportements ; première ligne : ce que le barème réel d'aujourd'hui rapporterait de plus sur"
       " l'assiette du nouvel impôt (individuelle, sans quotients, pensions comme salaires, niches supprimées)."
       " L'abattement par enfant rend aux familles ce que coûte le quotient familial (17,1 Md€, CPO)."
       " Taxe foncière communale assise sur la valeur de marché, en deux parts (sol et bâti), à recette communale inchangée : le total ne change pas, mais la charge se redistribue entre logements. Taxe nationale sur le sol : 28,5 Md€ bruts, montant affiché net de sa déductibilité des bénéfices."
       " Impôt sur les sociétés : rendements prudents, après réaction des entreprises. En 2032, la déduction immédiate"
       " coûte cher parce que l'État rembourse aussi les amortissements des investissements passés ("+TRANS33+") ; une fois cette transition passée,"
       " vers 2040, la marge de l'ensemble atteint environ "+M40+" Md€. Livrets et assurance-vie : Voies et moyens du PLF 2027 ; heures supplémentaires : Commission des comptes de la sécurité sociale, octobre 2026, net de 20 % d'impôt sur le revenu. Prélèvement forfaitaire unique ramené à 30 % : annulation de la hausse de 1,4 point de CSG sur les revenus du capital de 2026, dont le rendement prévu est de 1,2 à 1,3 Md€ (Commission des comptes de la sécurité sociale, Sénat). Hachures : option non retenue, non comptée dans le solde (coût supplémentaire par rapport au retour à 30 %, les deux après réaction des"
       " contribuables ; entre parenthèses, le solde qui en résulterait). Comptés dans la partie III du rapport et retirés ici :"
       " deux premiers tiers du crédit d'impôt recherche, mécénat, zonages et crédit famille (mesure 2), fin de l'effacement des plus-values à la transmission (mesure 3).")
out = dict(blocs=[dict(titre=t, items=[dict(libelle=l, Md=v) for l, v in it], sous_total=sum(v for _, v in it))
                  for t, it in BLOCS], solde=solde, annee=ANNEE, unite="Md€ de 2025")
(S / "bilan_v5.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print([(t, round(sum(v for _, v in it), 2)) for t, it in BLOCS], round(solde, 2))
