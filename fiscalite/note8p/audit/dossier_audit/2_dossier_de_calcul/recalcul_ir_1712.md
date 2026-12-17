# Recalcul du bloc IR-CSG après les quatre décisions du 17/12/2026

Tous les chiffres viennent de `note8p/sorties/ircsg4.json`, `ircsg4_calculs.txt`, `ircsg8.json` et `ircsg6_rapprochement.md` relancés le 17/12/2026. Md€ de 2025, statique. [H] = hypothèse des auteurs.

## 1. Ce qui a été fait

**Paramètres** : `note8p/parametres.json`, clé `ir_decisions_1712` (note datée) : `ecart_inexplique_part_retiree` 1,0 ; `fuite_emploi_domicile_taux` 0,10 ; `salaires_etrangers_imposables_bareme_Md` 13,3.

**Code modifié**

| Fichier | Changement |
|---|---|
| `ir_csg/ir_csg.py` | composante `etr` (13,3 Md€, répartie comme les salaires [H]) ajoutée à l'assiette et au revenu du travail |
| `ir_csg/bareme_v3.py`, `synthese/modele_purs.py` | `etr` dans l'assiette nette, le revenu des actifs, le salaire (forfait de 500 €) et le revenu fiscal |
| `calculs/ircsg3_cascade.py`, `ircsg3_droit.py` | droit actuel : ces salaires paient l'IR au barème (abattement de 10 %), sans CSG ni CRDS |
| `calculs/ircsg4_modele.py` | écart retiré de la recette à tenir ; fuite [H] ; écart imputé aux foyers ; clés JSON ; taux « avec forfait » pour les figures |
| `calculs/ircsg4_figures.py` | g1 et g2 tracés avec le forfait de 500 €, dit dans la note des figures ; g11 : deux barres ajoutées |
| `calculs/ircsg6_rapprochement.py` | ligne des salaires étrangers scindée (19,7 exclus, 13,3 réintégrés) ; phrase sur l'écart ; ligne « fuite [H] » |
| `calculs/figure_bilan_v5.py`, `tableaux_v7.py` | deux lignes ajoutées au bloc IR et au tableau 2 (fuite [H], écart retiré). **Non relancés.** |

**Programmes relancés** (dans l'ordre) : `ircsg4_modele.py`, `ircsg4_cas.py`, `ircsg6_fusion_naive.py`, `ircsg4_figures.py` (g1, g2, g3, g3b, g11), `ircsg8_variantes.py`, `ircsg6_rapprochement.py` ; `tableaux_variantes.py` pour sa seule partie IR (tab6) ; `figures_v6_trois_etats.py` pour sa seule partie g14 ; `pal_revenus.py` en lecture seule (Antoine et Béatrice, `pal.json` non réécrit).

**Sorties à jour** : `sorties/ircsg4.json`, `ircsg4_calculs.txt`, `tab_cas_types.tex`, `fusion_naive.json`, `ircsg8.json`, `ircsg8.md`, `ircsg6_rapprochement.md/.json`, `tableaux/tab6.tex`, figures g1, g2, g3, g3b, g11, g14.

**Non relancé ou non vérifié**

- `figure_bilan_v5.py` et `tableaux_v7.py` : donc `bilan_v5.json`, `figure_bilan`, `tab1.tex` et **`tab2.tex` sont périmés**. Essai dans une copie hors dépôt : les contrôles contre `bouclage4.json` échouent (foncier et IS en cours de modification) ; contrôles désactivés, le tableau 2 sort comme au § 6 et le bloc IR se solde à −0,01.
- `bouclage4.py`, programmes foncier, IS, PFU : non touchés.
- `sorties/trois_etats_v6.json` (clés `menages`, `baisse_naif_points`) : non réécrit, périmé ; la figure g14 elle-même est à jour.
- `sorties/pal.json` (partie revenus irréguliers) : non réécrit ; chiffres du § 5 calculés en mémoire.
- `ircsg7_assiette.py` : non relancé. Sa variante « etr » ferait double compte et son contrôle sur le scénario central échouerait ; `ircsg7_assiette.md` est périmé.
- `ircsg5_exceptions.py` (`exceptions5.json`, colonne « Recette / (a) » du tableau des frais) : non relancé.
- `ircsg4_openfisca.py` (python3.13) : non relancé ; il ne calcule que le droit actuel, que les décisions ne changent pas.
- Rien n'a été vérifié sur les textes de loi : les 13,3 Md€ et le rattachement aux cases 1AG-1DG sont repris de la décision.

## 2. Recette à tenir

| Terme | Avant | Après |
|---|---:|---:|
| Recette actuelle du périmètre (226,844 + CEHR 0,597 + invalidité gardée 1,027) | 228,468 | 228,468 |
| + avantages gardés ou non supprimables | 3,706 | 3,706 |
| + écart inexpliqué retenu | 7,517 | **0** |
| − niches hors modèle | −3,283 | −3,283 |
| + fuite de 10 % sur l'emploi à domicile [H] (10 % × 7,029) | — | **+0,703** |
| + ajustement de 1,045 et minimum vieillesse | 1,257 (1,045 + 0,212) | 1,217 (1,045 + 0,172) |
| **Recette à tenir** | **237,665** | **230,810** |

**Écart inexpliqué avant retrait : 10,138 Md€** (7,517 avant), dont actifs 7,57, retraités 2,56, dixième le plus aisé 7,09. Il monte de 2,6 Md€ parce que la réintégration des 13,3 Md€ relève l'impôt simulé en droit actuel (IR au barème simulé 108,9 contre 101,7 à la DGFiP ; 106,4 avant) sans changer l'impôt perçu. Résidu : 34,238 (31,602 avant).

Conséquence comptable : l'écart retiré est imputé aux foyers, point par point (colonne « écart » des moyennes), et la décomposition reçoit deux lignes, « écart retiré » +10,1 et « fuite » −0,7. Somme des variations nettes : +1,92 Md€ (1,217 + 0,703).

## 3. Barème

Points inchangés (0 ; 19 176 ; 28 765 ; 38 353 ; 67 118 ; 163 425 €).

| | 1er euro | 1 Smic | 1,5 Smic | 2 Smic | 3,5 Smic | plafond |
|---|---:|---:|---:|---:|---:|---:|
| Avant | 1,42 % | 15,42 % | 22,42 % | 28,69 % | 36,31 % | 48 % |
| Après | **0,66 %** | **14,66 %** | **21,66 %** | **27,93 %** | **35,55 %** | 48 % |

Soit −0,76 point aux cinq premiers points, effet cumulé des trois décisions (écart retiré, fuite, salaires étrangers). Sans financement (hors 1,045 et ASPA) : 0,57 / 14,57 / 21,57 / 27,84 / 35,47.

## 4. Cas-types

| | Avant | Après |
|---|---:|---:|
| Smic : nouvel impôt (forfait compris) | 1 539 € (8,0 %) | **1 397 € (7,3 %)** ; aujourd'hui 2 061 € (10,7 %) ; gain 664 €/an |
| Julie, +200 € net : gardés demain | 176 € (22 % prélevés) | 177 € (21 %) ; aujourd'hui 170 € (24 %) |
| Julie, 2 → 3 Smic (+1 608 €/mois) : gardés demain | 1 108 € (31,1 %) | **1 120 € (30,3 %)** ; aujourd'hui 1 035 € (35,7 %, 573 € prélevés) |
| 1,5 → 2 Smic : gardés demain | 597 € (25,2 %) | 603 € (24,5 %) ; aujourd'hui 579 € |
| Second conjoint, mi-temps au Smic | 9,5 → 4,0 % | 9,5 → **3,3 %** |
| ASPA : pension de 12 411 € sans la règle | 739 € | 644 € |
| ASPA : 8 000 € de pension + ASPA | 347 € | 287 € |
| ASPA : 13 000 € (règle retenue) | 802 → 589 € | 703 → 589 € |
| ASPA : 14 000 € / 16 000 € | 914 / 1 162 € | 808 / 1 040 € |
| Coût de la règle ASPA | 0,21 (0,19–0,24) | 0,17 (0,15–0,19) ; nouveaux éligibles 0,00 |

Tableau des cas-types (`sorties/tab_cas_types.tex`, régénéré), net en €/an : Smic avec heures supplémentaires −582 (−426) ; Smic −664 (−522) ; 40 000 € brut −1 097 (−831) ; Julie −998 (−797) ; couple avec garde +1 382 (+1 707) ; avec emploi à domicile +2 882 (+3 207) ; parent isolé avec garde −5 (+101) ; famille nombreuse −2 608 (−2 285) ; mono-actif −804 (−576) ; retraité 14 000 € +808 (+914) ; retraitée 30 000 € avec aide +2 196 (+2 424) ; cadres −94 (+840).

Ménages de la figure g14, €/mois (aujourd'hui → notre réforme ; ancien chiffre entre parenthèses) : couple de retraités 213 → 217 (240) ; célibataire médian 359 → 269 (287) ; couple de smicards 343 → 233 (256) ; couple, deux enfants, deux salaires 589 → 395 (425) ; un seul salaire 263 → 126 (138).

## 5. Antoine et Béatrice (note.tex:379-381)

`pal_bareme.py` lit le barème dans `ircsg4.json`, sans forfait de 500 €.

| Impôt sur 5 ans (€) | Note actuelle | Nouveau barème | Avec forfait de 500 € |
|---|---:|---:|---:|
| Antoine (5 × 50 000) | 47 000 | **45 100** | 44 300 |
| Béatrice (10, 20, 30, 70, 120 k€), annuel | 58 400 | **56 600** | 56 000 |
| Écart | 11 400 | 11 500 | 11 600 |

Béatrice par année : 431 / 1 592 / 3 483 / 15 747 / 35 323. Lissage glissant sur 3 ans : 52 635 (+7 534). Option pour 5 ans : 45 101 (431 / 1 410 / 2 936 / 11 484 / 28 840) ; profil inversé : 35 323 / 14 939 / 592 / −1 839 / −3 915. Périodes fixes de 3 ans : écart de 9 939.

## 6. Tableau 2 (à régénérer par `tableaux_v7.py`)

| Composante | Avant | Après |
|---|---:|---:|
| Suppression des niches | +19,2 | +19,2 |
| Fuite de 10 % sur le crédit emploi à domicile [H] | — | **−0,7** |
| Avantages non recensés supprimés (écart retiré) | — | **+10,1** |
| Pensions imposées comme les salaires | +15,3 | +15,2 |
| Forfait de 500 € au lieu des 10 % et des frais réels | +23,1 | +23,5 |
| Fin de la CSG déductible | +24,0 | +24,2 |
| Fin du quotient conjugal | +13,2 | +13,4 |
| Fin du quotient familial | +14,8 | +15,0 |
| Franchise de 4 700 € par enfant | −13,8 | −13,9 |
| Baisse de tous les taux | −95,1 | **−105,3** |
| Minimum vieillesse, hauts revenus | −0,8 | −0,8 |
| Solde | 0,0 | 0,0 |

## 7. Efficacité, moyennes, déciles

- Gain d'efficacité : **3,0 Md€** (1,3 à 6,5), dont heures 0,60 et participation 2,44 ; **247 000 ETP** (103 000 à 512 000). Avant : 2,4 (1,0 à 5,2) ; 208 000 (86 000 à 431 000).
- Retraités : +647 € par foyer (13,9 M de foyers), soit **9,0 Md€** (avant : +693 €, 14,1 M, 9,7 Md€). Actifs : −257 € (27,7 M), soit −6,6 Md€ (avant −308 €, −8,1).
- Couples à un seul revenu (1,4 M) : **+3 405 €** (+3 191 avant).
- Déciles, net (€/foyer) : −72, −120, +26, −12, −545, −453, −576, +78, +72, +2 019. Ils comprennent désormais l'écart imputé (−80, −38, +194, +326, −278, −113, −238, +581, +378, +1 669), d'où un profil irrégulier.
- Taux effectifs par décile, aujourd'hui → demain : D1 4,8 → 1,3 ; D5 10,1 → 8,0 ; D9 15,1 → 15,2 ; D10 21,3 → 23,0.
- Écart de taux moyen Smic–200 000 € : 28,6 points sans forfait (28,3 avant), 28,9 avec ; droit actuel 26,8.
- La note ne cite pas de part de gagnants et de perdants (non publiée).

Variantes (`tab6.tex`, régénéré) : sans franchise −16,1 Md€ et −1,15 point ; sans forfait −3,6 et −0,27 ; quotient familial en plus de la franchise +13,1 et +0,99 ; quotient à la place de la franchise +2,3 et +0,17 (soit 18,4 Md€ pour le quotient seul). **À regarder** : dans les variantes sans franchise, le taux au premier euro devient négatif (−0,5 % et −0,8 %) ; le tableau 6 ne montre pas ce point.

## 8. Chiffres du texte devenus faux

### `note8p/note.tex`

| Ligne | Texte actuel | Nouvelle valeur |
|---|---|---|
| 121-125 | élargissement « 110 Md€ » ; baisse des taux « 95 Md€ » ; franchise « 14 Md€ » | 110,5 hors écart, 120,6 avec l'écart retiré (−0,7 de fuite) ; **105 Md€** ; 14 (13,9) |
| 180 (note de bas de page) | 1,4 / 15,4 / 22,4 / 28,7 / 36,3 % | **0,7 / 14,7 / 21,7 / 27,9 / 35,5 %** |
| 180 | Julie garde « 1 108 euros » | **1 120** (1 035 aujourd'hui : inchangé) |
| 184 (note) | hausses du taux marginal « entre 65 000 et 101 500 », « entre 136 000 et 157 000 », « entre 1,6 et 1,8 SMIC » | 68 500 à 101 500 ; 138 000 à 157 000 ; 1,7 à 1,8 Smic (avec forfait). « En dessous de 1,1 SMIC » : inchangé |
| 186 | niches « 19,2 milliards » | 19,2 inchangé ; 18,5 après la fuite [H] de 0,7 |
| 186 (note) | forfait : « 11,6 milliards » | 11,8 (« plus de 11 », « près d'un point » : inchangés) |
| 188 | retraités « 9,7 milliards », « 690 euros » | **9,0 milliards, 650 euros** (647) |
| 190 | second conjoint « 4,0 % » | **3,3 %** |
| 194 | couples à un revenu « 3 200 euros » | **3 400 euros** |
| 196 | efficacité « 2 milliards » ; note « entre 1,0 et 5,2 » | **3 milliards ; entre 1,3 et 6,5** |
| 205 | « de 1 à 5 Md€ selon les élasticités » | de 1,3 à 6,5 Md€ |
| 211 | sans franchise « 16,5 Md€ », « 1,2 point » | 16,1 Md€ ; 1,2 point (1,15) |
| 212 | sans forfait « 3,6 Md€, soit 0,3 point » | inchangé (3,56 ; 0,27) |
| 214 | quotient à la place de la franchise « 18,2 Md€ », « 1,7 Md€ de plus », « 0,1 point » | **18,4 ; 2,3 ; 0,2 point** |
| 215 | quotient en plus « 12,9 Md€ », « un point » | 13,1 Md€ ; un point (0,99) |
| 380-381 | Antoine « 47 000 », Béatrice « 58 400 » | **45 100 ; 56 600** |
| tab2 (`\input`) | tableau périmé | voir § 6 |

Vérifié inchangé : 10,7 % au Smic, 55 % au sommet, 36 % et 575 euros (178) ; 62 % de la fusion sans réforme (61,7) et « allège à tous les niveaux de revenu » (182) ; 163 400 euros ; 1,4 million de foyers (194) ; « 3 Md€ par millier d'euros de franchise » (3,4) ; 9,5 % (190) ; tableau 1 (226,8).

### `note8p/annexe_technique.tex`

| Ligne | Texte actuel | Nouvelle valeur |
|---|---|---|
| 91 | « 2,4 (1,0 à 5,2) » ; « environ 208 000 ETP » | 3,0 (1,3 à 6,5) ; 247 000 ETP |

### `note8p/annexes/annexe_ircsg.tex`

| Ligne | Texte actuel | Nouvelle valeur |
|---|---|---|
| 12 | 1,42 / 15,42 / 22,42 / 28,69 / 36,31 % | 0,66 / 14,66 / 21,66 / 27,93 / 35,55 % |
| 15 | « neutre… récupère seulement 1,0 Md€ » | à compléter : écart de 10,1 Md€ retiré, fuite [H] de 0,7 |
| 21-22 | IR au barème modèle 106,4 et 89,1 | 108,9 et 91,6 |
| 24 | CSG et CRDS modèle 145,3 | 145,4 |
| 25 | foyers à 0 / 11 / 30 % : 35 / 45 / 19 | 34 / 45 / 20 |
| 26 | « surestime de 5 % et de 9 % » ; « écart inexpliqué de 7,5 Md€ (dont 5,8 au dixième le plus aisé), qui n'est pas compté comme une recette… pèse peu sur les taux (moins de 0,1 point) » | 7 % et 12 % ; **10,1 Md€ (dont 7,1)**, retiré en totalité de la recette à tenir ; la phrase sur le faible effet est fausse (les trois décisions ensemble baissent les taux de 0,76 point) |
| 26 | « les salaires de source étrangère (33 Md€) sont retirés uniformément, alors que 13 Md€… sont imposables au barème » | 13,3 Md€ réintégrés ; 19,7 restent exclus |
| 26 | CSG des retraités « 30,9 Md€ simulés » | 31,0 |
| 65, 67 | résidu « 31,6 Md€ » | 34,2 |
| 73 | résidu 31,6 / 22,2 / 9,4 / 3,9 / 16,5 | 34,2 / 24,0 / 10,3 / 4,1 / 17,8 |
| 78 | écart 7,5 / 5,8 / 1,7 / 0,3 / 5,8 | 10,1 / 7,6 / 2,6 / 0,5 / 7,1 |
| 84 | écart « aux trois quarts au dixième supérieur » ; déciles 5 à 7 « −3,0 Md€ » | 70 % ; −2,6 Md€ |
| 86 | « ni sur l'écart inexpliqué » ; « 228,5 + 3,7 + 7,5 − 3,3 + 1,3 = 237,7 » | 228,5 + 3,7 + 0 − 3,3 + 0,7 [H] + 1,2 = **230,8** |
| 90 | forfait de 10 % « environ 73 Md€ » | 74 Md€ |
| 96-106 | tableau des frais : (a) 65 / 18,0 ; recours faible 57 / 12,9 ; (b) 71 / 15,0 ; 79 / 12,1 ; 79 / 11,1 ; 44 / 12,1 ; retenu « +11,6 » | 66 / 18,2 ; 57 / 13,1 ; 72 / 15,2 ; 80 / 12,2 ; 80 / 11,2 ; 45 / 12,2 ; +11,8. Les autres cellules « Recette / (a) » et les coûts viennent de `exceptions5.json`, non relancé |
| 111 | « près de 18 millions » ; « 11,6 Md€ » ; « 0,84 point » | 18,2 millions ; 11,8 ; point non recalculé |
| 117 | résidu +31,6 ; pensions +7,3 / +0,6 / +7,6 ; conjugal +13,2 ; familial +14,8 ; CSG +24,0 ; forfait +20,6 ; franchise −13,8 ; barème −95,1 ; pensions 15,3 ; techniques 47,1 (24,0 + 23,1) ; +1,0 (14,8 − 13,8) ; ASPA et CEHR −0,8 | +34,2 ; +7,3 / +0,6 / +7,5 ; +13,4 ; +15,0 ; +24,2 ; +21,0 ; −13,9 ; **−105,3** ; 15,2 (15,4 avant reclassements) ; 47,7 (24,2 + 23,5) ; +1,1 (15,0 − 13,9) ; −0,8 ; ajouter écart retiré +10,1 et fuite −0,7 |
| 121 | « L'écart inexpliqué du modèle n'est imputé à personne. La somme des nets est égale à +1,3 Md€ » | l'écart est imputé point par point ; somme +1,9 Md€ (1,0 + 0,2 + 0,7 de fuite) |
| 127-137 | tableau des moyennes | voir ci-dessous |
| 138 | déciles +20 … +1 018 | −72, −120, +26, −12, −545, −453, −576, +78, +72, +2 019 |
| 139 | niches par décile | inchangé à l'euro près (D4 159, D5 345, D6 393, D10 1 937) |
| 143 | exemples de bénéficiaires (+363 ; +1 815 ; −951) | D5 actifs, emploi à domicile +343 ; D5 retraités +1 679 ; D5 garde −674 ; Girardin +13 600 à +15 500. Les anciens chiffres ne correspondaient déjà plus à la sortie précédente |
| 155 | Julie « 176 € », « 24 à 22 % » ; « 23,8 → 22,1 % » ; « 1 108 € (31,1 %) » ; « 597 € (27,5 → 25,2 %) » ; « 4,0 % » | 177 € ; 24 à 21 % ; 23,8 → 21,3 % ; 1 120 € (30,3 %) ; 603 € (→ 24,5 %) ; 3,3 % |
| 159 | « 739 € (62 € par mois) » ; « 347 € » | 644 € (54 €) ; 287 € |
| 161 | « 802 à 589 € » ; « +914 € » ; « +1 162 € » ; « 0,21 Md€ (0,19–0,24) » ; « 0,01 Md€ » de nouveaux éligibles | 703 à 589 € ; +808 € ; +1 040 € ; 0,17 (0,15–0,19) ; 0,00 |
| 165 | « 2,4 Md€ (1,0 à 5,2) », « 0,25 » et « 2,1 » ; « 208 000 (86 000–431 000) » | 3,0 (1,3 à 6,5), 0,60 et 2,4 ; 247 000 (103 000–512 000) |
| 167 | « entre 0,68 et 1,08 Smic (Smic : 10,7 → 15,1 % ; 0,75 Smic : 10,7 → 11,6 %) » ; « 1,1 Smic : 23,7 → 16,5 % » ; « Smic : 10,7 → 8,0 % » ; « entre 1,62 et 1,83 Smic » ; « de 65 000 à 102 000 € (39,7 % à 5 Smic) » ; « de 136 000 à 157 000 € » | entre 0,75 et 1,07 Smic (Smic 14,3 % ; 0,75 Smic 10,8 %) ; 15,7 % ; 7,3 % ; entre 1,7 et 1,8 Smic ; de 68 500 à 101 500 € (39,2 %) ; de 138 000 à 157 000 € |
| 169 | « 28,5 » (28,3 avant forfait) ; « 400 000 € : 45,5 → 42,3 % » ; « 8,0 % » ; « 827 000 € », « 2,8 Md€ », « 4,0 » ; D1 4,8 → 5,8 ; D5 10,2 → 9,8 ; D9 15,3 → 15,4 ; D10 21,5 → 22,4 | 28,9 (28,6) ; → 42,1 % ; 7,3 % ; 876 000 € ; 3,2 ; 4,4 ; D1 4,8 → 1,3 ; D5 10,1 → 8,0 ; D9 15,1 → 15,2 ; D10 21,3 → 23,0 |
| 175-177 | −1,3 / 28,3 ; 827 000 : 2,8 ; 2,94 M€ : 3,9 | −1,2 / 28,6 ; 876 000 : 3,2 ; 3,12 M€ : 4,4 |
| 179 | « 1,26 Md€ » ; « (0,21) » | 1,22 ; 0,17 |
| 184 | « actifs −8,1 Md€, retraités +9,7 » | actifs −6,6, retraités +9,0, fuite −0,7 (CEHR −0,6 inchangé) |
| 151 (`\input`) | `tab_cas_types` | régénéré |

Tableau des moyennes (lignes 127-137), € par foyer : foyers (M) / nouveau système / niches / écart imputé / net.

| Catégorie | Foyers | Système | Niches | Écart | Net |
|---|---:|---:|---:|---:|---:|
| Actifs | 27,7 | −1 023 | +493 | +273 | −257 |
| seuls sans enfant | 13,9 | −889 | +270 | +288 | −331 |
| couples sans enfant | 3,8 | −894 | +716 | +533 | +355 |
| couples, 1 enfant | 2,4 | −1 248 | +932 | +236 | −80 |
| couples, 2 enfants | 2,2 | −1 607 | +920 | +265 | −421 |
| couples, 3 enfants ou plus | 1,0 | −1 505 | +895 | +317 | −293 |
| couples à un seul revenu | 1,4 | +2 076 | +839 | +490 | +3 405 |
| déclarants seuls avec enfants | 4,4 | −1 035 | +461 | +21 | −553 |
| Retraités | 13,9 | +1 | +462 | +184 | +647 |
| seuls | 10,3 | −81 | +357 | +212 | +487 |
| couples | 3,7 | +231 | +759 | +107 | +1 097 |

### `note8p/annexes/annexe_pal.tex`

| Ligne | Texte actuel | Nouvelle valeur |
|---|---|---|
| 103-104 | barème 2,12 / 16,12 / 23,12 / 29,38 / 37,01 % (déjà périmé avant ce recalcul) | 0,66 / 14,66 / 21,66 / 27,93 / 35,55 % |
| 112-116 | A 9 748 par an, 48 739 ; B annuel 60 008 (+11 268) ; glissant 56 268 (+7 528) ; option 5 ans 48 739 | A 9 020 par an, 45 101 ; B 56 577 (+11 476) ; 52 635 (+7 534) ; 45 101 ; détail au § 5 |
| 118 | périodes fixes : « 9 826 € » | 9 939 € |

Les autres annexes (`annexe_foncier`, `annexe_is`, `annexe_pfu`, `annexe_bouclage`) n'ont pas été relues pour ce recalcul.
