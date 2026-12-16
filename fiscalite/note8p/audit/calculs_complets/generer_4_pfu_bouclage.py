"""Génère 4_pfu_bouclage.md : toutes les valeurs viennent des JSON de sorties/ (aucun chiffre tapé à la main,
sauf ceux qui sont dans le code cité). Lecture seule ; écrit seulement le .md à côté de ce script."""
import json
from pathlib import Path
H = Path(__file__).resolve().parent
N8 = H.parent.parent
S = N8 / "sorties"
L = lambda n: json.loads((S / n).read_text(encoding="utf-8"))
P = json.loads((N8 / "parametres.json").read_text(encoding="utf-8"))
B = L("bouclage4.json")["annuel"]
PO = L("pfu_options.json")
PF3 = L("pfu3.json")["annuel"]
IX = L("pal.json")["pertes"]["national"]["indexation_cout_regime_Md"]
IS5 = L("is5.json")
Y = [str(a) for a in range(2027, 2041)]
K = list(B["2027"].keys())
o = []
w = o.append
w("# 4. PFU à 30 % et bouclage annuel (scénario central)\n")
w("Fichier généré par `audit/calculs_complets/generer_4_pfu_bouclage.py` à partir de `sorties/*.json`. "
  "Unité : Md€ de 2025 (AREF = %d, G = %.2f, K25 = (1+G)^(AREF−2025) = 1). Années = années d'encaissement.\n" % (P["annee_reference"], P["croissance_nominale"]))
w("## 4.1 PFU ramené à 30 % (`calculs/pfu_options.py`, 30 lignes)\n")
w("""Mesure : annuler la hausse de 1,4 point de CSG sur les revenus du capital votée en LFSS 2026 (PFU 31,4 %% → 30 %%).

- Assiette B = 79,6 × 1,03 = %.4f Md€ (revenus au taux forfaitaire de 12,8 %% hors assurance-vie, revenus 2024 : dividendes 50,1 + intérêts 10,4 + plus-values 18,8, totaux DGFiP 2042, `pfu/donnees/pfu_chiffres.csv` ; ×1,03 pour passer en 2025). Statut : OBS (assiette) + HYP (croissance 3 %%).
- Coût statique = 0,014 × B = %.4f Md€ (DED).
- Hausse du taux net de prélèvement = (1−0,30)/(1−0,314) − 1 = %.3f %%.
- Valeur retenue : **%.1f Md€** par an (fourchette %.1f à %.1f). Fondement cité dans le code : rendement constaté de la hausse 2026 de 1,2 à 1,3 Md€ (Sénat, rapport n° 205), 1,5 prévu. Aucune réaction favorable des contribuables n'est retenue (prudence). Statut : HYP/OBS secondaire, non revérifié sur le rapport du Sénat dans cette session.
- Nommage piégeux dans le JSON : `bas` = %.1f (coût le plus élevé) et `haut` = %.1f (coût le plus bas) ; « bas/haut » désignent le solde, pas le coût.
- Démarrage : `parametres.json` `pfu_30_annee_depart` = %d. Entrée au bouclage (`calculs/bouclage4.py`) : `pfu_30 = −K25 × central` si année ≥ départ, sinon 0. Montant constant en euros de 2025 (pas de croissance de l'assiette au-delà de 2025 dans cette convention).
""" % (79.6 * 1.03, PO["30"]["statique"], PO["30"]["hausse_taux_net_pct"], PO["30"]["central"], PO["30"]["haut"], PO["30"]["bas"],
       PO["30"]["bas"], PO["30"]["haut"], P["pfu_30_annee_depart"]))
w("Option PFU à 25 %% (non retenue, calculée seulement) : statique (0,314−0,25)×B = %.3f ; retour d'assiette = 0,25 × B × e × Δnet, Δnet = %.3f %% ; "
  "coût net : e=0,22 → %.3f ; e=0,77 → %.3f ; e=0,96 → %.3f Md€ (élasticité du revenu du capital déclaré au taux net, Lefebvre-Lehmann-Sicsic selon le code).\n"
  % (PO["25"]["statique"], PO["25"]["hausse_taux_net_pct"], PO["25"]["bas"], PO["25"]["central"], PO["25"]["haut"]))
w("## 4.2 Formule du bouclage (`calculs/bouclage4.py`)\n")
w("""Pour chaque année y de 2027 à 2040 (f = foncier3.json[scénario `%s`][y], r = ircsg4.json[annuel_final][y], IS5 = is5.json["%s"]["composantes"]) :

```
foncier_taxe_sol   = K25 · f.taxe_fonciere_nouvelle
foncier_dmto       = K25 · f.dmto
foncier_autres     = K25 · (f.net − f.taxe_fonciere_nouvelle − f.dmto)      # calendrier des ventes + report de paiement + déductibilité
is_net_prudent     = K25 · (IS5.taux_reduit[y] + IS5.culture[y] + IS5.deduction[y])
is_revalorisation_deficits = K25 · IS5.deficits[y]
ir_financement_externe = K25 · (r.ircsg_total − (ajustement_droit_2032 = %.3f si y ≥ 2029 sinon 0))
pfu_30             = −K25 · %.1f  si y ≥ %d sinon 0
reserve_plus_values, variante_cir_tiers_restant : calculés mais EXCLUS du solde
solde = somme de toutes les lignes sauf les deux exclues
```
Le choix 50 %% / 100 %% de la déduction immédiate : `parametres.json` deduction_taux_final = %s → clé "%s" de is5.json.
""" % (P["scenario_foncier"], "100" if P["deduction_taux_final"] >= 1 else "50", P["ajustement_droit_2032"], PO["30"]["central"],
       P["pfu_30_annee_depart"], P["deduction_taux_final"], "100" if P["deduction_taux_final"] >= 1 else "50"))
w("Attention : la docstring de `bouclage4.py` est périmée (elle parle de B_E10, de `is_recette_nette_bloc_is_prudent`, d'un solde ≥ 0,5 Md€ chaque année et d'euros de 2027). Le code ci-dessus fait foi.\n")
w("## 4.3 Table annuelle complète (Md€ de 2025)\n")
w("| année | " + " | ".join(K) + " |")
w("|" + "---|" * (len(K) + 1))
for y in Y:
    w(f"| {y} | " + " | ".join(f"{B[y][k]:+.3f}" for k in K) + " |")
cum = 0; cums = {}
for y in Y:
    if int(y) >= 2028: cum += B[y]["solde"]
    cums[y] = cum
w("\nSolde cumulé depuis 2028 : " + " ; ".join(f"{y} {cums[y]:+.2f}" for y in Y if int(y) >= 2028) + ".\n")
w("Contrôle : pour chaque année, |Σ lignes incluses − solde| = %.2e (max).\n" % max(abs(sum(v for k, v in B[y].items() if k not in ("solde", "reserve_plus_values", "variante_cir_tiers_restant")) - B[y]["solde"]) for y in Y))
w("Lecture de 2027 : seule la ligne `foncier_autres` est non nulle (%+.3f) : des ventes de décembre 2027 sont reportées en janvier 2028 pour bénéficier de droits de mutation plus bas (effet calendrier, voir section 2).\n" % B["2027"]["foncier_autres"])
w("## 4.4 Tableau 1 de la note (`calculs/tableaux_v7.py`)\n")
w("Colonnes « Solde 2032 » = bouclage4[2032] ; « Solde à terme » = bouclage4[2040] (CR = \"2040\", ligne 22). La ligne IR vaut 0 par construction (fusion à recette constante, neutre par rapport au droit de 2032 grâce à l'ajustement de %.3f) ; ircsg_total − ajustement en 2032 = %+.4f, en 2040 = %+.4f.\n"
  % (P["ajustement_droit_2032"], B["2032"]["ir_financement_externe"], B["2040"]["ir_financement_externe"]))
for y in ("2032", "2040"):
    b = B[y]
    w(f"- {y} : foncier {b['foncier_taxe_sol']+b['foncier_dmto']+b['foncier_autres']:+.2f} (taxe {b['foncier_taxe_sol']:+.2f}, DMTO {b['foncier_dmto']:+.2f}, autres {b['foncier_autres']:+.2f}) ; IS {b['is_net_prudent']+b['is_revalorisation_deficits']:+.2f} (dont déficits {b['is_revalorisation_deficits']:+.2f}) ; PFU {b['pfu_30']:+.2f} ; IR {b['ir_financement_externe']:+.3f} ; solde {b['solde']:+.2f}.")
w("\n## 4.5 Lignes hors solde\n")
w("- `reserve_plus_values` = pfu3.json[annuel][y][fin_effacement_prudent] (fin de l'effacement des plus-values latentes au décès, estimation prudente), par exemple 2030 : %.3f ; fourchette dans pfu3 : bas %.3f, central %.3f, haut %.3f. Réserve non comptée." % (PF3["2030"]["fin_effacement_prudent"], PF3["2030"]["fin_effacement_bas"], PF3["2030"]["fin_effacement_central"], PF3["2030"]["fin_effacement_haut"]))
w("- `variante_cir_tiers_restant` = 2,6 × 0,8 = 2,08 à partir de 2032 : suppression du tiers du CIR restant après le recentrage de la partie III (7,8 → 2,6 Md€), décote 20 %. Variante seulement.\n")
w("## 4.6 Revalorisation des déficits reportables (entre dans l'IS)\n")
w("Source : `sorties/pal.json` → pertes.national.indexation_cout_regime_Md (programme `calculs/pal_pertes.py`). Formule : coût = τ · C · ((1+i)^a − 1), τ = 25 %%, C = déficits imputés par an, a = âge moyen à l'imputation, i = OAT 10 ans 2025. Central C=32, a=4 → %.4f Md€/an. Grille : " % IX["central"] + ", ".join(f"{k} {v:.3f}" for k, v in IX["grille"].items()) + ". Hypothèses (texte du JSON) : « " + IX["hypotheses"] + " ». Montée en charge (année → coût) : " + ", ".join(f"{k} {v:.4f}" for k, v in IX["montee_en_charge_indicative"].items()) + ". is5 l'utilise avec signe négatif : " + ", ".join(f"{y} {IS5['50']['composantes']['deficits'][y]:+.3f}" for y in Y) + ".\n")
w("## 4.7 Ordre d'exécution (pipeline complet)\n")
w("""```
# foncier
python3 calculs/foncier_calculs.py        # constantes DMTO, assiettes (sorties/foncier.json)
python3 calculs/foncier3_calculs.py       # scénarios A/B, trajectoires (sorties/foncier3.json) ; départ = parametres.json annee_depart_reformes
python3 calculs/foncier5_variantes.py     # DMTO −50 à −100 %, taxe qui finance, taxe communale (sorties/foncier5.json/.md)
# IS
python3 calculs/is3_reforme.py            # sorties/is3.json
python3 calculs/is4_reforme.py            # sorties/is4.json (lit DEDUCTION_TAUX_FINAL si présent)
python3 calculs/is5_variantes.py          # relance is4 à 50 % et 100 %, décale au calendrier 2028, sorties/is5.json/.md
# IR (chaîne ir_csg/ → synthese/ → note8p/calculs/ircsg*_*.py ; voir section 1)
python3 calculs/ircsg4_modele.py ; python3 calculs/ircsg4_cas.py ; python3 calculs/ircsg8_variantes.py
# PFU, pertes
python3 calculs/pfu_options.py ; python3 calculs/pal_pertes.py
# assemblage
python3 calculs/bouclage4.py ; python3 calculs/figure_bilan_v5.py ; python3 calculs/tableaux_v7.py
python3 calculs/annexe_bouclage4.py ; python3 calculs/tableaux_variantes.py
pdflatex note.tex (×2) ; python3 tex2docx8p.py
```
""")
(H / "4_pfu_bouclage.md").write_text("\n".join(o) + "\n", encoding="utf-8")
print("ok", len(o))
