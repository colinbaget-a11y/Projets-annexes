# Fusion IR-CSG : le modèle reconstruit-il la bonne assiette et les bons montants ?

Version corrigée de décembre 2026 (`IRCSG_BASE=v8`). Produit par `note8p/calculs/ircsg6_rapprochement.py`. Statuts : [E] donnée publiée, [S] calcul sur données publiées, [H] hypothèse.

## 1. L'assiette : revenus de 2024, Md€

| Catégorie | Source | Modèle | Écart | Traitement dans le modèle |
|---|---:|---:|---:|---|
| Salaires soumis à la CSG (y c. heures supplémentaires exonérées et salariés des particuliers) | 823,9 | 828,5 | +4,5 | IR au barème + CSG d'activité ; dans l'impôt fusionné |
| Rémunérations des gérants et associés (cases 1GB, 1HB) | 30,7 | 30,9 | +0,2 | idem |
| Chômage, préretraites (« autres revenus imposables », 1AP…) | 37,0 | 37,2 | +0,2 | IR au barème ; CSG au taux effectif ; dans l'impôt fusionné |
| Salaires de source étrangère exonérés ou ouvrant droit à un crédit égal à l'impôt français (1AF…) | 19,7 | exclus | | hors assiette (ni CSG française, ni IR net : crédit d'impôt) ; retirés dans la même proportion à tous les niveaux de revenu [H] |
| Salaires de source étrangère imposables au barème en France (1AG à 1DG ; réintégrés, décision du 17/12/2026) | 13,3 | 13,4 | +0,0 | IR au barème, sans CSG ni CRDS françaises ; dans l'impôt fusionné ; répartis comme les salaires [H] |
| Pensions soumises à la CSG (1AS…, invalidité 1AZ…) | 383,8 | 385,2 | +1,4 | IR au barème + CSG des pensions ; dans l'impôt fusionné |
| Autres pensions (source étrangère, pensions alimentaires reçues, rentes) | 17,0 | exclus | | hors assiette du modèle |
| Bénéfices des indépendants (BIC, BNC, BA) et revenus fonciers, nets | 113,9 | 113,9 | +0,0 | IR au barème + CSG ; dans l'impôt fusionné ; obtenus par solde (voir ci-dessous) |
| Revenus hors barème : capitaux mobiliers, plus-values | 99,8 | 99,8 | -0,0 | PFU et autres taux proportionnels ; **hors** de l'impôt fusionné |

Sources : cases des déclarations 2042 (revenus 2024) pour les salaires, gérants, chômage et pensions ; DGFiP Statistiques n° 53, tableau 1, pour les bénéfices et revenus fonciers nets (BNC 52,6, BIC 26,4, BA 6,7, fonciers 28,3) ; tableau des revenus catégoriels de la DGFiP pour les revenus hors barème (capitaux mobiliers 70,5, plus-values mobilières 26,7, plus-values professionnelles à long terme 0,9) et case 3VZ (plus-values immobilières 1,7).

**Ce que le tableau montre.**

- Salaires, gérants, chômage, pensions : le modèle part de l'IRCOM (salaires 930,5, pensions 392,8) et le répartit selon les cases 2042. Les écarts sont inférieurs à 1 %.
- Revenus hors barème : 99,8 Md€ [E]. L'ancienne version en retenait 90, en oubliant notamment les plus-values avant abattement (case 3UA, 4,7 Md€). Les 10 Md€ manquants étaient donc comptés, à tort, parmi les revenus au barème des foyers les plus aisés. Corrigé.
- Indépendants et loyers : le modèle ne les observe pas par tranche de revenu. Il les obtient par solde : revenu fiscal de référence − 90 % des salaires et pensions − revenus hors barème = 113,9 Md€, contre 113,9 Md€ déclarés nets. L'écart (+0,0) vient des charges que le revenu fiscal de référence a déjà déduites et que le solde attribue faute de mieux à ce bloc : pensions alimentaires versées 9,1, CSG déductible 3,2, déficits 4,3, déductions diverses 1,1, et la part des frais réels (35,3 Md€ déclarés) qui dépasse la déduction de 10 %. **Limite non corrigée** : ce bloc est sous-estimé d'environ 20 Md€ [S], et les frais réels sont en partie comptés deux fois (une fois dans ce solde, une fois par le modèle de frais).
- Dans ce bloc, les revenus du patrimoine imposés au barème (revenus fonciers 28,3, BIC non professionnels 12,1 dont la location meublée, BNC non professionnels 5,8) pèsent 40 % [E, n° 53]. Le modèle ne sépare pas ces loyers des bénéfices professionnels : il applique à l'ensemble une CSG de 9,2 % sur 1,15 fois le revenu (moyenne de 1,3 pour les indépendants et de 1,0 pour les loyers [H]) et suppose que 70 % de ce bloc réagit à l'impôt comme un revenu du travail [H]. Il rattache aussi tout ce bloc aux foyers d'actifs [H], alors qu'une partie des bailleurs est retraitée.

## 2. L'impôt sur le revenu, Md€

| | Revenus 2024 | Revenus 2025 | Source |
|---|---:|---:|---|
| Impôt au barème, avant réductions et crédits | 98,88 | 101,70 | n° 53, tableau 2 et graphique 1 |
| − Réductions et crédits d'impôt | 19,47 | 19,61 | n° 53, tableau 3 |
| = Impôt au barème net | 79,41 | 82,09 | [S] |
| Impôt hors barème (PFU, taux proportionnels) | 10,25 | 8,43 | n° 53, tableau 2 |
| Contribution exceptionnelle sur les hauts revenus | 1,94 | 1,39 | n° 53, tableau 2 |
| Contribution différentielle (depuis 2025) | 0,00 | 0,62 | n° 53, tableau 2 |
| Autres impositions | 0,12 | 0,10 | solde [S] |
| **Impôt total net** | 91,72 | 92,64 | n° 53 ; IRCOM pour 2024 |
| Modèle, ancienne version : IR du périmètre | 80,20 | 86,55 | 12,8 % × 90 Md€ retirés ; 2025 = 2024 × 1,079 |
| **Modèle corrigé : IR du périmètre** | **79,41** | **82,09** | impôt au barème net mesuré |

**Deux erreurs corrigées.** (1) L'ancienne version retirait de l'impôt total 12,8 % des revenus au PFU (11,5 Md€) et laissait la CEHR dans l'impôt « au barème », alors même qu'elle la rajoutait ensuite à la recette à remplacer ; la DGFiP mesure 10,25 Md€ d'impôt hors barème et 1,94 Md€ de CEHR en 2024. (2) Pour passer à 2025, elle appliquait la hausse de l'impôt des comptes nationaux (+7,9 %), qui est celle de l'impôt encaissé dans l'année et comprend le solde de l'impôt sur les revenus financiers exceptionnels de 2024 ; l'impôt au barème net sur les revenus de 2025 n'a augmenté que de 3,4 %. L'ancienne cible de 2025 était trop haute de 4,5 Md€.

**Répartition de l'impôt hors barème.** Elle n'est pas publiée par tranche de RFR. Le modèle la répartit comme les revenus hors barème (convention « mixte »). Contrôle : part dans les 10 %, 1 % et 0,1 % de foyers les plus aisés.

| | 10 % | 1 % | 0,1 % |
|---|---:|---:|---:|
| DGFiP n° 53, tableau 2 (impôt hors barème, 2025, déciles de RFR par part) | 90 % | 72 % | 44 % |
| Modèle (revenus hors barème, tranches de RFR) | 86 % | 68 % | 39 % |

**Le modèle retrouve-t-il l'impôt quand on applique le droit actuel à son assiette ?** Revenus de 2025, Md€.

| | DGFiP [E] | Modèle [S] | Écart |
|---|---:|---:|---:|
| Impôt au barème avant réductions et crédits | 101,7 | 108,9 | +7,2 |
| Réductions et crédits d'impôt | 19,6 | 17,4 | -2,3 |
| Impôt au barème net | 82,1 | 91,6 | +9,5 |

Lecture : le modèle simule 115,7 Md€ d'impôt sans aucune niche ; il en retire les frais réels au-delà du forfait (2,5), l'exonération des heures supplémentaires (2,2) et les demi-parts (2,0) pour obtenir l'impôt au barème, puis les réductions et crédits, dispositif par dispositif (coûts des Voies et moyens). Il **surestime l'impôt au barème net de 9,5 Md€ (12 %)**. Cet écart est entièrement dans le dixième le plus aisé (7,1 Md€). Depuis la décision du 17/12/2026, l'écart inexpliqué (10,1 Md€) est retiré en totalité de la recette à tenir : on suppose qu'il correspond à des avantages réels du droit actuel, que la réforme supprime, et non à une erreur du modèle [H]. La recette à tenir est donc l'impôt perçu, augmenté des avantages gardés ou non supprimables et diminué des revenus exonérés qui entrent dans l'assiette.

Fuite sur l'emploi à domicile [H] : la suppression du crédit d'impôt (coût 7,03 Md€, Voies et moyens, PLF 2026) est comptée avec une fuite de 10 % (retour au travail non déclaré), soit 0,70 Md€ de recette en moins, repris sur le barème. Hypothèse des auteurs, sans source (décision du 17/12/2026).

L'écart sur les réductions et crédits tient presque entièrement à la réduction pour revenus de source étrangère (3,8 Md€ en 2025, n° 53, tableau 3) : ces revenus sont hors de l'assiette du modèle, qui ne retient que la moitié de la réduction [H].

Causes probables de l'écart restant, non corrigées faute de données par tranche : (a) les revenus de source étrangère (33,0 Md€ de salaires), retirés dans la même proportion à tous les niveaux de revenu alors qu'ils sont concentrés en haut (89 % des réductions d'impôt pour revenus étrangers vont au dixième le plus aisé, CPO 2026) ; (b) la représentation des très hauts revenus par un foyer moyen par tranche ; (c) les revenus exonérés compris dans le revenu fiscal de référence (impatriés, abattements sur plus-values).

**Foyers par taux marginal d'imposition.** DGFiP, revenus 2024 (41,4 M de foyers au barème) ; modèle, droit et revenus de 2025, sans frais réels ni demi-parts.

| Taux marginal | 0 % | 11 % | 30 % | 41 % | 45 % |
|---|---:|---:|---:|---:|---:|
| DGFiP, part des foyers | 31,7 % | 50,5 % | 16,6 % | 1,0 % | 0,1 % |
| Modèle, part des foyers | 34,4 % | 45,0 % | 19,7 % | 0,9 % | 0,1 % |

Le modèle place trop de foyers à 0 % et à 30 %, pas assez à 11 % : il représente chaque tranche de revenu par quelques foyers types (personne seule, couple, avec ou sans enfant) et ignore les frais réels et les demi-parts dans ce calcul. Le total de l'impôt au barème est juste à 1 % près, sa répartition entre foyers l'est moins.

## 3. La CSG et la CRDS, Md€

| Assiette | CCSS 2024 | CCSS 2025 | Modèle 2025 | Remarque |
|---|---:|---:|---:|---|
| Revenus d'activité, salariés (privé + public) | 92,0 | 93,7 | 93,6 | modèle : 9,2 % × 1,20 × salaires imposables |
| Travailleurs indépendants | 12,2 | 12,8 | 16,3 | modèle : gérants (3,9) + indépendants **et loyers** (12,3) |
| Autres revenus d'activité (agricoles, secteurs spécifiques) | 4,0 | 4,2 | — | salariés et exploitants agricoles : dans les lignes du modèle ci-dessus |
| **Total activité** | **108,2** | **110,7** | **109,8** | |
| Pensions de retraite | 24,8 | 25,4 | 26,7 | modèle : retraites et un tiers de la ligne invalidité-IJ [H] |
| Chômage, activité partielle | 0,56 | 0,56 | 0,58 | calé sur la CCSS |
| Autres revenus de remplacement (invalidité, indemnités journalières, préretraites) | 2,0 | 2,3 | — | hors modèle pour l'essentiel |
| **Total remplacement** | **27,4** | **28,3** | **27,3** | |
| Revenus du patrimoine (loyers, plus-values mobilières…) | 6,9 | 7,4 | (dans « indépendants ») | la part des loyers n'est pas publiée |
| Produits de placement | 10,7 | 10,2 | hors périmètre | |
| **CSG du périmètre du modèle** | | | **137,1** | activité + remplacement de la CCSS : 138,9 |
| CRDS du périmètre | | | 7,7 | CRDS totale 9,27 (comptes nationaux) |

**Lecture.** Le modèle ne connaît que les revenus qui figurent dans la déclaration d'impôt. Sa CSG (137,1 Md€) est inférieure de 1,9 Md€ à la CSG d'activité et de remplacement de la CCSS (138,9), alors même qu'elle comprend la CSG des loyers, que la CCSS classe avec le capital. L'écart correspond aux assiettes de CSG absentes de la déclaration (épargne salariale, contributions patronales de prévoyance, indemnités journalières, préretraites) : montants non vérifiés poste par poste. **Convention du modèle [H]** : ces assiettes paient après la réforme ce qu'elles paient aujourd'hui ; elles ne sont ni dans la recette à remplacer ni dans la recette simulée.

**CSG simulée contre CSG du périmètre.** En appliquant le droit actuel à son assiette, le modèle simule 145,4 Md€ de CSG et de CRDS (actifs 114,4, retraités 31,0), pour 144,8 Md€ dans son périmètre : écart +0,6. L'ancienne version simulait 146,7 Md€, parce qu'elle appliquait aux allocations chômage les 9,7 % des salaires, alors qu'elles sont pour la plupart exonérées (0,56 Md€ de CSG pour 40 Md€ d'allocations et de préretraites, soit 1,5 % avec la CRDS). Corrigé : la réforme fait bien payer environ 3 Md€ de plus sur ces revenus, et cette hausse apparaît désormais dans les résultats au lieu d'être noyée dans l'écart inexpliqué.

**Prélèvement de solidarité.** Les loyers paient aujourd'hui 17,2 % de prélèvements sociaux : CSG 9,2 %, CRDS 0,5 % et prélèvement de solidarité 7,5 %. Le modèle ne fusionne que la CSG et la CRDS. **Hypothèse implicite [H]** : le prélèvement de solidarité de 7,5 % sur les loyers est maintenu à côté du nouvel impôt.

## 4. Ce que les corrections changent

| Md€ de 2025 | Ancienne version | Version corrigée |
|---|---:|---:|
| IR au barème net du périmètre | 86,5 | 82,1 |
| CSG du périmètre | 135,8 | 137,1 |
| CRDS du périmètre | 7,6 | 7,7 |
| Recette actuelle du périmètre | 229,9 | 226,8 |
| Droit actuel simulé sans niche − recette actuelle | 27,1 | 34,2 |
| dont niches supprimées | 16,8 | 16,8 |
| dont écart inexpliqué | 2,7 | 10,1 |
| Recette que le nouvel impôt doit dégager dans le modèle | 236,0 | 239,6 |

| Taux marginal du nouvel impôt (%) | 0 € | 19 176 € | 28 765 € | 38 353 € | 67 118 € | 163 425 € |
|---|---:|---:|---:|---:|---:|---:|
| Ancienne version | 1,45 | 15,45 | 22,45 | 28,71 | 36,33 | 48,00 |
| Version corrigée | 1,29 | 15,29 | 22,29 | 28,56 | 36,18 | 48,00 |

| € par foyer et par an (net des niches supprimées) | Ancienne version | Version corrigée |
|---|---:|---:|
| Tous les foyers (41,6 M) | +31 | +47 |
| Actifs (27,7 M) | -327 | -257 |
| Retraités (13,9 M) | +701 | +651 |
| Actifs seuls sans enfant (13,9 M) | -459 | -413 |
| Couples d'actifs sans enfant (3,8 M) | +269 | +275 |
| Couples, 1 enfant (2,4 M) | +66 | +110 |
| Couples, 2 enfants (2,2 M) | -352 | -289 |
| Couples, 3 enfants ou plus (1,0 M) | -347 | -246 |
| Couples à un seul revenu (avec ou sans enfant) (1,4 M) | +3004 | +3317 |
| Parents isolés (4,4 M) | -272 | -413 |
| Retraités seuls (10,3 M) | +465 | +419 |
| Couples de retraités (3,7 M) | +1378 | +1304 |
| Dixième 1 | +21 | +20 |
| Dixième 2 | -17 | -33 |
| Dixième 3 | -8 | -60 |
| Dixième 4 | -152 | -193 |
| Dixième 5 | -123 | -94 |
| Dixième 6 | -189 | -134 |
| Dixième 7 | -214 | -86 |
| Dixième 8 | -303 | -184 |
| Dixième 9 | -54 | +118 |
| Dixième 10 | +1320 | +1088 |

Gain d'efficacité (jeu central) : 2,3 → 2,4 Md€ (fourchette 1,0 à 5,2).
