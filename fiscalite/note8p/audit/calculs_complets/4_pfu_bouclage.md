# 4. PFU à 30 % et bouclage annuel (scénario central)

> **Avertissement (16 décembre 2026).** Ce fichier décrit le chiffrage du commit `a1bd33b`, c'est-à-dire l'ancien scénario foncier : taxe nationale calibrée sur 15 Md€ et droits de mutation divisés par deux. Le scénario central est désormais une taxe de 0,5 % de la valeur du sol (28,5 Md€ après capitalisation) avec suppression intégrale des droits, chiffrée selon trois calendriers. Les calculs à jour sont dans `note8p/calculs/foncier6_calendriers.py` (`sorties/foncier6.json`), `foncier3_calculs.py` et `bouclage4.py`. Le résumé, les conventions et la façon de transposer les effets de ce fichier sont dans `note8p/POUR_CORENTIN.md`. Les parties IR-CSG, IS et PFU restent valables, sauf le solde d'ensemble (+4,7 en 2032 et +8,9 à terme au lieu de +0,2 et +4,8).

Fichier généré par `audit/calculs_complets/generer_4_pfu_bouclage.py` à partir de `sorties/*.json`. Unité : Md€ de 2025 (AREF = 2025, G = 0.03, K25 = (1+G)^(AREF−2025) = 1). Années = années d'encaissement.

## 4.1 PFU ramené à 30 % (`calculs/pfu_options.py`, 30 lignes)

Mesure : annuler la hausse de 1,4 point de CSG sur les revenus du capital votée en LFSS 2026 (PFU 31,4 % → 30 %).

- Assiette B = 79,6 × 1,03 = 81.9880 Md€ (revenus au taux forfaitaire de 12,8 % hors assurance-vie, revenus 2024 : dividendes 50,1 + intérêts 10,4 + plus-values 18,8, totaux DGFiP 2042, `pfu/donnees/pfu_chiffres.csv` ; ×1,03 pour passer en 2025). Statut : OBS (assiette) + HYP (croissance 3 %).
- Coût statique = 0,014 × B = 1.1478 Md€ (DED).
- Hausse du taux net de prélèvement = (1−0,30)/(1−0,314) − 1 = 2.041 %.
- Valeur retenue : **1.2 Md€** par an (fourchette 1.1 à 1.3). Fondement cité dans le code : rendement constaté de la hausse 2026 de 1,2 à 1,3 Md€ (Sénat, rapport n° 205), 1,5 prévu. Aucune réaction favorable des contribuables n'est retenue (prudence). Statut : HYP/OBS secondaire, non revérifié sur le rapport du Sénat dans cette session.
- Nommage piégeux dans le JSON : `bas` = 1.3 (coût le plus élevé) et `haut` = 1.1 (coût le plus bas) ; « bas/haut » désignent le solde, pas le coût.
- Démarrage : `parametres.json` `pfu_30_annee_depart` = 2028. Entrée au bouclage (`calculs/bouclage4.py`) : `pfu_30 = −K25 × central` si année ≥ départ, sinon 0. Montant constant en euros de 2025 (pas de croissance de l'assiette au-delà de 2025 dans cette convention).

Option PFU à 25 % (non retenue, calculée seulement) : statique (0,314−0,25)×B = 5.247 ; retour d'assiette = 0,25 × B × e × Δnet, Δnet = 9.329 % ; coût net : e=0,22 → 4.827 ; e=0,77 → 3.775 ; e=0,96 → 3.411 Md€ (élasticité du revenu du capital déclaré au taux net, Lefebvre-Lehmann-Sicsic selon le code).

## 4.2 Formule du bouclage (`calculs/bouclage4.py`)

Pour chaque année y de 2027 à 2040 (f = foncier3.json[scénario `B_E15`][y], r = ircsg4.json[annuel_final][y], IS5 = is5.json["50"]["composantes"]) :

```
foncier_taxe_sol   = K25 · f.taxe_fonciere_nouvelle
foncier_dmto       = K25 · f.dmto
foncier_autres     = K25 · (f.net − f.taxe_fonciere_nouvelle − f.dmto)      # calendrier des ventes + report de paiement + déductibilité
is_net_prudent     = K25 · (IS5.taux_reduit[y] + IS5.culture[y] + IS5.deduction[y])
is_revalorisation_deficits = K25 · IS5.deficits[y]
ir_financement_externe = K25 · (r.ircsg_total − (ajustement_droit_2032 = 1.045 si y ≥ 2029 sinon 0))
pfu_30             = −K25 · 1.2  si y ≥ 2028 sinon 0
reserve_plus_values, variante_cir_tiers_restant : calculés mais EXCLUS du solde
solde = somme de toutes les lignes sauf les deux exclues
```
Le choix 50 % / 100 % de la déduction immédiate : `parametres.json` deduction_taux_final = 0.5 → clé "50" de is5.json.

Attention : la docstring de `bouclage4.py` est périmée (elle parle de B_E10, de `is_recette_nette_bloc_is_prudent`, d'un solde ≥ 0,5 Md€ chaque année et d'euros de 2027). Le code ci-dessus fait foi.

## 4.3 Table annuelle complète (Md€ de 2025)

| année | foncier_taxe_sol | foncier_dmto | foncier_autres | is_net_prudent | is_revalorisation_deficits | ir_financement_externe | pfu_30 | reserve_plus_values | variante_cir_tiers_restant | solde |
|---|---|---|---|---|---|---|---|---|---|---|
| 2027 | +0.000 | -0.000 | -0.469 | +0.000 | -0.000 | +0.000 | +0.000 | +0.000 | +0.000 | -0.469 |
| 2028 | +5.000 | -2.692 | -0.196 | +0.000 | -0.000 | +0.000 | -1.200 | +0.000 | +0.000 | +0.912 |
| 2029 | +10.000 | -5.383 | -0.800 | -2.065 | -0.067 | +0.000 | -1.200 | +0.000 | +0.000 | +0.485 |
| 2030 | +15.000 | -8.075 | -1.155 | -3.615 | -0.274 | +0.000 | -1.200 | +0.195 | +0.000 | +0.681 |
| 2031 | +15.000 | -8.075 | -1.770 | -4.598 | -0.627 | +0.000 | -1.200 | +0.440 | +0.000 | -1.270 |
| 2032 | +15.000 | -8.075 | -1.733 | -2.616 | -1.133 | +0.000 | -1.200 | +0.488 | +2.080 | +0.243 |
| 2033 | +15.000 | -8.075 | -1.697 | -0.856 | -1.133 | +0.000 | -1.200 | +0.536 | +2.080 | +2.039 |
| 2034 | +15.000 | -8.075 | -1.662 | +0.361 | -1.133 | +0.000 | -1.200 | +0.583 | +2.080 | +3.291 |
| 2035 | +15.000 | -8.075 | -1.629 | +1.125 | -1.133 | +0.000 | -1.200 | +0.629 | +2.080 | +4.088 |
| 2036 | +15.000 | -8.075 | -1.597 | +1.621 | -1.133 | +0.000 | -1.200 | +0.674 | +2.080 | +4.616 |
| 2037 | +15.000 | -8.075 | -1.566 | +1.731 | -1.133 | +0.000 | -1.200 | +0.719 | +2.080 | +4.757 |
| 2038 | +15.000 | -8.075 | -1.536 | +1.732 | -1.133 | +0.000 | -1.200 | +0.762 | +2.080 | +4.788 |
| 2039 | +15.000 | -8.075 | -1.508 | +1.731 | -1.133 | +0.000 | -1.200 | +0.804 | +2.080 | +4.815 |
| 2040 | +15.000 | -8.075 | -1.481 | +1.731 | -1.133 | +0.000 | -1.200 | +0.846 | +2.080 | +4.842 |

Solde cumulé depuis 2028 : 2028 +0.91 ; 2029 +1.40 ; 2030 +2.08 ; 2031 +0.81 ; 2032 +1.05 ; 2033 +3.09 ; 2034 +6.38 ; 2035 +10.47 ; 2036 +15.09 ; 2037 +19.84 ; 2038 +24.63 ; 2039 +29.45 ; 2040 +34.29.

Contrôle : pour chaque année, |Σ lignes incluses − solde| = 0.00e+00 (max).

Lecture de 2027 : seule la ligne `foncier_autres` est non nulle (-0.469) : des ventes de décembre 2027 sont reportées en janvier 2028 pour bénéficier de droits de mutation plus bas (effet calendrier, voir section 2).

## 4.4 Tableau 1 de la note (`calculs/tableaux_v7.py`)

Colonnes « Solde 2032 » = bouclage4[2032] ; « Solde à terme » = bouclage4[2040] (CR = "2040", ligne 22). La ligne IR vaut 0 par construction (fusion à recette constante, neutre par rapport au droit de 2032 grâce à l'ajustement de 1.045) ; ircsg_total − ajustement en 2032 = +0.0000, en 2040 = +0.0000.

- 2032 : foncier +5.19 (taxe +15.00, DMTO -8.07, autres -1.73) ; IS -3.75 (dont déficits -1.13) ; PFU -1.20 ; IR +0.000 ; solde +0.24.
- 2040 : foncier +5.44 (taxe +15.00, DMTO -8.07, autres -1.48) ; IS +0.60 (dont déficits -1.13) ; PFU -1.20 ; IR +0.000 ; solde +4.84.

## 4.5 Lignes hors solde

- `reserve_plus_values` = pfu3.json[annuel][y][fin_effacement_prudent] (fin de l'effacement des plus-values latentes au décès, estimation prudente), par exemple 2030 : 0.195 ; fourchette dans pfu3 : bas 0.488, central 2.011, haut 6.019. Réserve non comptée.
- `variante_cir_tiers_restant` = 2,6 × 0,8 = 2,08 à partir de 2032 : suppression du tiers du CIR restant après le recentrage de la partie III (7,8 → 2,6 Md€), décote 20 %. Variante seulement.

## 4.6 Revalorisation des déficits reportables (entre dans l'IS)

Source : `sorties/pal.json` → pertes.national.indexation_cout_regime_Md (programme `calculs/pal_pertes.py`). Formule : coût = τ · C · ((1+i)^a − 1), τ = 25 %, C = déficits imputés par an, a = âge moyen à l'imputation, i = OAT 10 ans 2025. Central C=32, a=4 → 1.1327 Md€/an. Grille : C25_a2 0.428, C25_a4 0.885, C25_a6 1.373, C32_a2 0.548, C32_a4 1.133, C32_a6 1.758, C40_a2 0.685, C40_a4 1.416, C40_a6 2.197. Hypothèses (texte du JSON) : « C = déficits imputés par an (25 Md€ en 2007-2010, portés à 32 Md€ au centre, 40 en haut) ; a = âge moyen à l'imputation (2 à 6 ans) [H] ; τ = 25 % ; nouveaux déficits seulement ». Montée en charge (année → coût) : 2028 0.0000, 2029 0.0673, 2030 0.2738, 2031 0.6265, 2032 1.1327, 2033 1.1327, 2034 1.1327, 2035 1.1327, 2036 1.1327. is5 l'utilise avec signe négatif : 2027 -0.000, 2028 -0.000, 2029 -0.067, 2030 -0.274, 2031 -0.627, 2032 -1.133, 2033 -1.133, 2034 -1.133, 2035 -1.133, 2036 -1.133, 2037 -1.133, 2038 -1.133, 2039 -1.133, 2040 -1.133.

## 4.7 Ordre d'exécution (pipeline complet)

```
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

