# Chiffrage simplifié de la fusion IR-CSG-CRDS-CEHR (décembre 2026)

Livrable : `fiche/fiche_ir_simple.pdf`, deux pages. La première porte le raisonnement budgétaire (recette à remplacer,
niches, équation de neutralité). La seconde porte la construction du barème : distribution, méthode, formule, courbes,
taux, cas types et robustesse. Code couleur : bleu pour une donnée publiée, orange pour une hypothèse, une convention ou
un choix, vert pour un calcul.

## Relancer (depuis `fiscalite/`)

    python3 note8p/ir_simple/ir_simple.py           # calcul, variantes -> sorties/
    python3 note8p/ir_simple/ir_simple_fiche.py     # chiffres et tableaux de la fiche -> fiche/valeurs.tex, tab_*.tex
    python3 note8p/ir_simple/ir_simple_figures.py   # figures -> fiche/fig_*.pdf
    cd note8p/ir_simple/fiche && pdflatex fiche_ir_simple.tex

Aucun chiffre de résultat n'est recopié à la main dans la fiche.

## Données

- `../../donnees/ircom_national_revenus2024.csv` : IRCOM 2024, 25 tranches de RFR.
- `../../donnees/ir_2042_cases_revenus2024.csv` : couples, enfants, frais réels, heures supplémentaires.
- `donnees/vm_plf2027_tome2.csv` : les 420 fiches de dépenses fiscales du tome II des *Voies et moyens* (PLF 2027),
  extraites par `donnees/lire_vm.py` du texte du PDF (budget.gouv.fr, document 34342). Colonnes : réalisé 2025,
  prévisions 2026 et 2027, en M€.
- Recettes : DGFiP *Statistiques* n° 53 (IR), CCSS octobre 2026 (CSG). CRDS 7,68 et CEHR 0,60 : modèle de la note,
  non vérifiés.

## Méthode en bref

On construit des foyers types tranche par tranche, actifs ou retraités, seuls ou en couple, avec ou sans enfants. On
y calcule l'impôt d'aujourd'hui, S0, et le nouvel impôt N(b). Un facteur kappa, recette observée sur S0, recale le
niveau. Les niches que le modèle ne voit pas entrent en euros, au coût des Voies et moyens, avec une décote de 15 %.
L'équation de neutralité est la suivante :

    kappa N(b) = R0 + C + A + Rk + d (G + D) - (1 - d) E

Le barème a un taux marginal linéaire entre 0, 20, 40, 60 et 160 k€. Le taux à 0 est fixé à 2 %. Les taux à 20, 40
et 60 k€ sont fixés pour que le taux moyen d'un salarié seul baisse d'au moins 3 points entre 1 et 3 Smic (à 2 points, le barème neutre devient un taux plat de 38,1 %
au-dessus de 60 k€ qui laisse 9,3 Md€ de trop). Le taux
du haut est le résultat de la neutralité.

## Arbitrages appliqués (décisions de l'auteur, 17-19/12/2026)

- Supprimés :
  - quotient conjugal ;
  - déduction de 10 % et frais réels, remplacés par un forfait de 500 € ;
  - abattement de 10 % sur les pensions ;
  - taux réduits de CSG des retraités ;
  - CEHR, fondue dans le barème ;
  - exonération des heures supplémentaires, de l'épargne salariale, des apprentis et stagiaires, des étudiants, des
    impatriés et détachés, des IJ ALD, des indemnités de rupture, des titres-restaurant, du transport, des
    chèques-vacances et des pourboires ;
  - crédit emploi à domicile ;
  - demi-parts vivant seul, anciens combattants et veufs.
- Dons : réduction ramenée de 66 à 50 %.
- Enfants (remplace le quotient à une part par enfant) : quotients conjugal et familial
  supprimés, demi-part des parents isolés comprise. Chaque enfant ouvre un abattement de 3 030 € sur le revenu du
  parent qui gagne le plus (le reste passe sur l'autre), calé pour coûter au barème final autant que le quotient
  familial actuel dans le modèle (11,2 Md€). Calé sur la CPO (15,0 Md€ hors demi-parts sans enfant), il vaudrait
  4 100 € et le taux du haut 53,3 %. L'Insee (André et Sireyjol, document de travail G2019/10, annexe A.5) n'a pas
  simulé d'abattement mais un crédit d'impôt de 1 021 € par personne à charge, quotient conjugal gardé, droit 2017.
- Gardés :
  - frais de garde ;
  - dépendance ;
  - invalidité ;
  - rentes AT-MP ;
  - prestations sociales et familiales, qui restent exonérées ;
  - épargne retraite et pension alimentaire, non simulées.
- Immobilier : extinction, engagements tenus, gain non compté.
- Non tranchés, gardés dans le chiffrage : outre-mer, assistants maternels, scolarité, retraite en capital, syndicats,
  réservistes et pompiers.
- Bloc capital, à part : livrets hors LEP et assurance-vie, par cinquièmes de 2028 à 2032 ; LEP et PEA gardés.
  Reporté dans le bouclage (`../calculs/bouclage4.py`, `../parametres.json`) le 18/12.

## Résultat central

Taux marginal 2,0 / 13,8 / 32,9 / 33,9 / 47,9 % à 0 / 20 / 40 / 60 / 160 k€. Aucun salarié seul sans enfant ne perd.
Perdent : les parents isolés dès 2 Smic (−1 520 € à 3 Smic avec un enfant), les familles aisées, les retraités
modestes. Taux du haut : 45,3 à 50,7 % selon la distribution, 45,6 à 50,1 % selon la décote ; 58,0 % avec le quotient
familial actuel, 71,2 % avec une part par enfant jusqu'au 3e.

## Limites connues

- Le modèle surestime l'IR d'environ 19 %, ce qui donne kappa = 0,94. La forme de l'erreur reste : trop de foyers à
  30 % (8,9 M contre 6,9 M).
- La répartition des couples par tranche est l'hypothèse la plus influente. La pente 3 est rejetée par la répartition
  des foyers par taux marginal.
- Heures supplémentaires : le modèle trouve 3,9 Md€, les Voies et moyens 2,2 Md€ (« ordre de grandeur »).

## Version retenue le 18/12/2026 : barème lissé, calcul direct

`ir_lisse_final.py` remplace le barème à nœuds ci-dessus. Trois ingrédients : la distribution des revenus individuels
(IRCOM, foyers découpés en adultes), la recette à trouver (comptes publiés, 234,7 Md€, plus 17,1 Md€ rendus aux
familles) et une courbe sans marche, m(y) = m0 + (M − m0) / (1 + (y½/y)²), avec m0 = 8 %, M = 48 % et y½ = 51 490 €
calculé. Abattement par enfant : 5 060 €. Pas de simulation du droit actuel ni de coefficient de recalage.
`ir_lisse.py` porte les fonctions communes ; `ir_lisse_choix.py`, `ir_simple_distrib.py` et `ir_simple_schema.py`
produisent les graphiques de discussion. L'explication à jour est la page 2 de `../fiches/fiches.pdf` (« Le chiffrage en cinq pages », source
`../fiches/fiche_ir.tex`, chiffres recalculés par `../fiches/verif_fiches.py`). `note_report.py` reporte ce barème dans la note : exemples chiffrés, tableaux 2 et 6, figures g2 et g14, et les
trois lignes du bloc « impôt sur le revenu » de la figure de bilan (`../calculs/figure_bilan_v5.py`). La note
(`../note.tex`), l'annexe B (`../annexes/annexe_ircsg.tex`) et l'exemple des revenus irréguliers (annexe G) sont à jour.
Restent sur l'ancien barème à nœuds : la fiche deux pages `fiche/fiche_ir_simple.pdf` et son script
`ir_simple_fiche.py` (qui ne tourne plus), `../note.docx` et `../document_travail.tex`.
Non recalculés pour le barème retenu, et dits comme tels dans la note : effort net des retraités, perte des couples
à un seul revenu, gain d'efficacité, taux marginaux cumulés avec le retrait des prestations.
