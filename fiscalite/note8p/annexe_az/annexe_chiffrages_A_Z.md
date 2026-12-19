---
title: "Taxer mieux plutôt que davantage — les chiffrages de A à Z"
subtitle: "Annexe de méthode : données, hypothèses, calculs et résultats de chaque réforme"
author: "Fondation Robert de Sorbon — décembre 2026"
lang: fr
geometry: margin=2.2cm
fontsize: 10pt
toc: true
toc-depth: 2
---

Cette annexe explique, réforme par réforme, d'où vient chaque chiffre du chiffrage : la donnée de départ et sa
source, les hypothèses, l'enchaînement des calculs et le résultat, année par année. Elle est écrite pour être lue
sans accès aux programmes : un lecteur, ou un assistant d'intelligence artificielle, doit pouvoir refaire chaque
calcul à la main ou dans un tableur. Elle est moins précise que les programmes sur un point : elle arrondit et
présente parfois une formule simplifiée là où le programme suit chaque génération d'achats ou chaque foyer ; quand
c'est le cas, elle le dit et donne le résultat exact du programme.

Les étiquettes suivantes disent de quoi relève chaque élément :

- **[D] donnée** publiée, avec sa source ;
- **[H] hypothèse** des auteurs, que les données ne tranchent pas ;
- **[C] choix** de réforme ou convention de chiffrage ;
- **[K] calcul** des auteurs à partir des éléments précédents.

# 0. Conventions communes

**Calendrier [C].** Toutes les réformes démarrent le 1er janvier 2028. Les résultats sont donnés pour 2032, première
année où toutes les mesures portent leur plein effet ou presque, et « à terme », c'est-à-dire en 2040. Après 2040,
l'impôt sur le revenu, l'impôt sur les sociétés et le prélèvement forfaitaire sont supposés en régime permanent ; seul
le foncier a sa propre trajectoire jusqu'en 2050.

**Unité [C].** Milliards d'euros de 2025 (Md€), par année d'encaissement. Un montant encaissé l'année $a$ en euros
courants est divisé par $1{,}03^{a-2025}$ : la croissance nominale est fixée à 3 % par an.
L'impôt sur les sociétés d'un exercice est encaissé l'année suivante : la déduction des achats de 2028 réduit les
recettes de 2029.

**Neutralité [C].** Le nouvel impôt sur le revenu est calculé à recette constante : tout ce que rapporte la suppression
des avantages est rendu en baisse de taux ; une erreur sur son assiette déplace ses taux, pas le solde. La réforme de
l'épargne l'est presque : le taux retenu, 30 %, est arrondi au-dessus du taux exact et laisse 0,3 Md€ par an.
Le solde de l'ensemble n'est affecté à rien : c'est la marge de sécurité du chiffrage.

**Comportements [C].** Aucune réaction favorable n'est comptée (plus de travail, plus de ventes immobilières, plus
d'investissement). Les réactions défavorables sont couvertes par des décotes forfaitaires, sans modèle : 15 % sur les
niches de l'impôt sur le revenu qui entrent en euros, 20 % sur le reliquat du crédit d'impôt recherche, 25 % sur les
crédits culture, 50 % sur la boîte à brevets.

**Coût d'une niche et recette [D/K].** Le coût publié d'une dépense fiscale (tome II des *Voies et moyens* annexé au
projet de loi de finances pour 2027, colonnes « réalisé 2025 », « prévision 2026 », « prévision 2027 ») est calculé niche
par niche, à comportements inchangés. Ce n'est pas une recette certaine : supprimer plusieurs niches à la fois, ou
une niche dont les bénéficiaires changent de comportement, ne rapporte pas la somme des coûts. Les 420 fiches de ce
document ont été extraites automatiquement du PDF officiel ; seuls les montants du crédit d'impôt recherche ont été
recoupés avec d'autres sources (rapports du Sénat sur le PLF 2027).

# 1. Impôt sur le revenu, CSG et CRDS fusionnés

## 1.1 Ce que fait la réforme

Un impôt individuel, prélevé à la source, remplace l'impôt sur le revenu, la CSG et la CRDS sur les salaires, pensions,
allocations de chômage, bénéfices des indépendants et loyers, ainsi que la contribution exceptionnelle sur les hauts
revenus pour la part qui porte sur ces revenus [C]. Les revenus financiers restent au prélèvement forfaitaire (partie 4).
Sont supprimés : le quotient conjugal ; le quotient familial, remplacé par un abattement par enfant ; la déduction de
10 % des salariés et les frais réels, remplacés par un forfait de 500 € ; l'abattement de 10 % et la CSG réduite des
retraités ; l'exonération des heures supplémentaires ; une trentaine de niches (tableau 1.5). Sont gardés : la garde
des jeunes enfants, les dons (réduction ramenée de 66 à 50 %), l'épargne retraite, les pensions alimentaires, les
dispositions liées au handicap et à la dépendance ; les prestations sociales restent exonérées.

## 1.2 Ce que le nouvel impôt doit rapporter

**Recettes remplacées [D].** Impôt sur le revenu au barème net des réductions et crédits : 82,1 Md€
(impôt brut 101,7 moins réductions et crédits 19,6 ; DGFiP, *Statistiques* n° 53, revenus 2025).
CSG sur ces revenus : 138,9 Md€ (activité 110,67, retraites
25,44, chômage 0,56, invalidité et indemnités journalières
2,04, autres 0,22 ; Commission des comptes de la sécurité
sociale, octobre 2026). CRDS : 7,68 Md€ (montant du modèle de la note, non vérifié à la source).
Total : $R_{obs}$ = 228,7 Md€.

**Avantages gardés [K].** Le modèle calcule l'impôt avant les réductions et crédits conservés ; si le barème rapporte
100 € et que le ménage a ensuite droit à un crédit de 10 €, l'État n'encaisse que 90 €. Il faut donc demander au
barème le coût des avantages gardés : réductions et crédits d'aujourd'hui (19,6) moins le crédit sur
revenus étrangers, hors champ (3,79), moins les avantages supprimés (emploi à domicile
6,88 et baisse de la réduction pour dons 0,53) : 8,41 Md€ ;
plus les avantages liés à l'invalidité et à l'âge que le modèle ne simule pas (1,22) ; plus la
contribution sur les hauts revenus que le barème absorbe (0,60). Total : $A$ = 10,2 Md€.

**Revenus nouvellement imposés [H/K].** Les exonérations supprimées font entrer dans l'assiette des revenus absents
des données fiscales (épargne salariale, titres-restaurant, apprentis, indemnités…). Leur coût publié est de
6,55 Md€ (tableau 1.5, traitement « E ») ; on en compte 85 %, soit 5,57 Md€ que le barème n'a pas à
fournir. Symétriquement, le modèle retire en entier les réductions, crédits et demi-parts supprimés ; la même
prudence de 15 % sur leur gain (8,76 Md€) ajoute
1,31 Md€ à trouver. Net : $H$ = 4,25 Md€.

**Recette à trouver [K].** $R^* = R_{obs} + A - H$ = 228,71 + 10,23 − 4,25 = **234,68 Md€**, à obtenir
après l'abattement pour enfants. S'y ajoute l'enveloppe rendue aux familles, $F$ = 17,1 Md€ [D] : le gain
que le quotient familial procure aux foyers avec enfants (Conseil des prélèvements obligatoires, rapport particulier
n° 2, 2024, revenus 2023). Avant abattement, le barème doit rapporter **251,8 Md€**.

## 1.3 L'assiette : des foyers aux adultes

**Données [D].** La DGFiP publie les revenus déclarés en 2024 par tranche de revenu fiscal de référence (IRCOM, 25
tranches, 41 millions de foyers) et le nombre de couples, d'enfants, de frais réels et d'heures supplémentaires
(cases de la déclaration 2042). Ces données ne disent pas comment les revenus se partagent entre conjoints.

**Reconstitution [H].** Dans chaque tranche, on construit des foyers types (actifs ou retraités, seuls ou en couple,
avec ou sans enfants). Les revenus sont portés en 2025 (+2,3 % pour les salaires et revenus d'activité, +3,3 % pour les
pensions). Le partage des revenus d'un couple est réglé pour que le coût du quotient conjugal ainsi reconstitué égale
celui que publie le Conseil des prélèvements obligatoires, 12,5 Md€ : c'est la principale hypothèse du calcul. Pour
un salarié, le revenu retenu est le salaire après cotisations, avant CSG et CRDS, moins 500 € de frais ; les pensions
sont retenues avant prélèvements sociaux.

**Résultat [K].** 54,7 millions d'adultes, 1 499 Md€ de revenus après cotisations. Deux recoupements :
la CSG et la CRDS recalculées sur cette base donnent 143,1 Md€ pour 146,6 constatés (2 % d'écart) ; les taux
d'aujourd'hui appliqués à cette assiette, sans niches ni quotients, rapporteraient 309,9 Md€,
soit 20,7 % des revenus. Il en faut 251,8, soit
16,8 % : **les taux baissent de 18,8 % en moyenne**
($1 - 251,8/309,9$). Les 58,1 Md€ d'écart mesurent ce que
valent, nets, les quotients, abattements et niches supprimés, une fois les 17,1 Md€ rendus aux familles.

**Taux d'aujourd'hui, en taux réels [K].** Les taux affichés ne s'additionnent pas. Pour un salarié « dans la tranche à
30 % », la CSG et la CRDS (9,7 % de 98,25 % du brut) prennent 10,7 % du revenu après cotisations ; l'impôt sur le revenu
ne porte que sur 83 % de ce revenu (déduction de 10 %, CSG en partie déductible). Il perd $30 \times 0{,}83 + 10{,}7
= 35{,}7$ % d'un euro de plus, et non 40 %. C'est à ces taux réels que le nouveau barème est comparé.

## 1.4 Le barème

**Forme [C].** Sur le revenu $y$ d'un adulte (après cotisations, moins 500 €, moins l'abattement pour enfants), le
taux marginal et l'impôt valent

$$m(y) = m_0 + \frac{M-m_0}{1+(y_{1/2}/y)^2}, \qquad T(y) = m_0\,y + (M-m_0)\left[y - y_{1/2}\arctan\frac{y}{y_{1/2}}\right]$$

avec $m_0$ = 8 % au premier euro et $M$ = 50 % vers lequel la courbe tend [C]. L'exposant 2 fixe la forme : la courbe
part à plat, monte le plus vite vers 30 000 € et s'aplatit en haut. Le taux ne saute nulle part.

**Calibrage [K].** $y_{1/2}$, le revenu où le taux est à mi-chemin (28 %), est le seul nombre calculé : on additionne
les impôts de tous les adultes, pondérés, et on ajuste $y_{1/2}$ jusqu'à obtenir 251,8 Md€ (recherche par
dichotomie). Résultat : $y_{1/2}$ = **54 105 €**. Puis l'abattement par enfant, imputé sur
le revenu du parent le mieux payé (le reliquat sur l'autre), est relevé jusqu'à ce que le produit descende à
234,7 Md€ : **5 059 €**, arrondi à 5 060 €. Chaque millier d'euros d'abattement en plus coûte
2,9 Md€. L'abattement vaut 405 € d'impôt par enfant en bas du barème (8 % ×
5 060) et 2 529 € tout en haut (50 % × 5 060) ; le quotient familial actuel est plafonné à 1 807 € par
demi-part.

**Exemple [K].** Salarié au Smic sans enfant : revenu après cotisations 19 179 €, $y$ = 18 679 € ;
$T = 0{,}08 \times 18\,679 + 0{,}42 \times (18\,679 - 54\,105 \times \arctan 0{,}345) \approx 1\,494 + 291 \approx 1\,785$ €,
contre 2 061 € aujourd'hui.

Taux marginal d'un salarié seul sans enfant (%), revenu après cotisations en milliers d'euros [K] :

|  | 10 | 20 | 30 | 40 | 60 | 100 | 160 | 220 | 300 | 600 |
| ---------------------------------------------- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Aujourd’hui (IR, CSG, CRDS, contribution hauts revenus) | 10,7 | 10,7 | 24,0 | 35,7 | 35,7 | 35,7 | 48,6 | 52,3 | 55,1 | 56,0 |
| Nouvel impôt | 9,4 | 13,0 | 17,9 | 22,8 | 31,2 | 40,5 | 45,7 | 47,6 | 48,7 | 49,7 |

En haut de l'échelle, le taux actuel se lit ainsi, par euro de revenu après cotisations : la déduction de 10 % est
plafonnée, seule la CSG déductible (6,8 points, soit 7,6 % de ce revenu) sort de l'assiette, donc 92,4 % de l'euro
supplémentaire est imposé, auquel s'ajoutent 10,7 % de CSG et de CRDS : $45 \times 0{,}924 + 10{,}7 \approx 52{,}3$ % dans la
tranche à 45 % (à partir d'environ 212 000 €), 55,1 % avec la contribution sur les hauts revenus à 3 %
(à partir d'environ 285 000 €), 56,0 % avec la contribution à 4 % (au-delà d'environ 556 000 €). La réforme
les ramène à 48-50 %.

**Lissage seul, pour comparaison (graphique de la note sur l'impôt sur le revenu) [K].** Même forme de barème (8 % au premier euro,
50 % en haut), mais niches et quotients conservés : le barème doit alors rapporter autant que les taux actuels sur
l'assiette élargie, 309,9 Md€, la valeur des niches étant supposée ne pas dépendre du barème. On trouve
$y_{1/2}$ = 36 275 € au lieu de 54 105 €. À 40 000 € de revenu après cotisations, le taux marginal
est de 35,7 % aujourd'hui, 30,8 % avec le lissage seul et 22,6 % avec la réforme ; à 100 000 €,
35,7, 45,1 et 40,4 %. Programme : `vdef/note/fig_note_taux.py`.

Le taux moyen d'un salarié seul baisse à tous les niveaux : de 10,7 à 9,3 % au Smic, de 17,7 à 13,2 % à 2 Smic,
de 23,7 à 17,5 % à 3 Smic, de 28,5 à 24,7 % à 5 Smic, de 39,3 à 36,7 % à 12 Smic. La courbe dépasse le taux marginal actuel de
4,9 points au plus entre 76 000 et 101 000 € de revenu après cotisations, juste avant l'entrée dans la tranche à 41 % ; de 2,3 points au plus entre 15 000 et 20 000 €, juste avant la tranche à 30 % ; de moins d'un point entre 148 000 et 157 000 €, juste avant que la déduction de 10 % soit plafonnée.
Le sommet de 50 % est voisin de l'imposition totale d'un bénéfice distribué après réforme : 25 % d'impôt sur les
sociétés puis 30 % de prélèvement forfaitaire sur les 75 restants, soit $25 + 75 \times 0{,}30 = 47{,}5$ % (50,5 %
avec la contribution sur les hauts revenus de 4 %).

## 1.5 Les niches, une par une

Coûts publiés (Voies et moyens, PLF 2027 ; réalisé 2025 et prévision 2027, Md€). Traitement : **S** simulée dans le
modèle de foyers ; **E** exonération supprimée, le revenu entre en euros avec une décote de 15 % ; **R** réduction ou
crédit supprimé ; **D** demi-part supprimée ; **M** modifiée ; **K** gardée ; **X** en extinction, engagements tenus,
gain non compté ; **A** non tranchée, gardée dans le chiffrage ; **P** prestation, reste exonérée ; **C** revenu du
capital, traité dans la partie 4.

| Code | Niche | Traitement | 2025 | 2027 |
| ----- | ------------------------------------------- | ----------------------- | ----: | ----: |
| 120146 | Heures supplémentaires (IR) | S (simulée) | 2,212 | 2,273 |
| 120108 | Participation, intéressement, abondement | E (exonération supprimée) | 3,077 | 3,077 |
| 120109 | Apprentis et stagiaires | E (exonération supprimée) | 0,696 | 0,717 |
| 120132 | Salaires des étudiants | E (exonération supprimée) | 0,338 | 0,358 |
| 120131 | Impatriés | E (exonération supprimée) | 0,444 | 0,347 |
| 120124 | Salariés détachés à l'étranger | E (exonération supprimée) | 0,069 | 0,000 |
| 120204 | Indemnités journalières ALD | E (exonération supprimée) | 0,535 | 0,295 |
| 190212 | IJ ALD des indépendants | E (exonération supprimée) | 0,043 | 0,024 |
| 120138 | Indemnités de rupture (lissage par le quotient) | E (exonération supprimée) | 0,338 | 0,888 |
| 120111 | Titres-restaurant | E (exonération supprimée) | 0,496 | 0,528 |
| 120113 | Transport domicile-travail | E (exonération supprimée) | 0,227 | 0,243 |
| 120112 | Chèques-vacances | E (exonération supprimée) | 0,088 | 0,088 |
| 120148 | Pourboires | E (exonération supprimée) | 0,200 | 0,200 |
| 110246 | Emploi à domicile | R (supprimée) | 6,879 | 7,117 |
| 110102 | Demi-part des personnes vivant seules | D (supprimée) | 0,738 | 0,772 |
| 110103 | Demi-part des anciens combattants | D (supprimée) | 0,495 | 0,476 |
| 110107 | Quotient conjugal des veufs avec enfants | D (supprimée) | 0,123 | 0,122 |
| 110201 | Dons (66 % ramené à 50 %) | M (modifiée) | 2,171 | 2,249 |
| 120401 | Abattement de 10 % sur les pensions | S (simulée) | 5,347 | 4,715 |
| 110110 | Demi-part des parents isolés | S (simulée) | 0,927 | 0,914 |
| 110203 | Garde des jeunes enfants | K (gardée) | 1,791 | 1,767 |
| 110213 | Dépendance, hébergement | K (gardée) | 0,306 | 0,332 |
| 110104 | Demi-part des invalides | K (gardée) | 0,596 | 0,652 |
| 110109 | Part des enfants invalides | K (gardée) | 0,191 | 0,209 |
| 100201 | Abattement âgés ou invalides modestes | K (gardée) | 0,429 | 0,466 |
| 120117 | Rentes AT-MP | K (gardée) | 0,565 | 0,242 |
| 120126 | Pensions militaires d'invalidité | K (gardée) | 0,087 | 0,077 |
| 110223 | Prestation compensatoire | K (gardée) | 0,051 | 0,049 |
| 130201 | Travaux des bailleurs (frais réels) | K (gardée) | 2,090 | 2,290 |
| 110261 | Pinel, Duflot | X (extinction) | 1,493 | 1,199 |
| 110252 | Scellier | X (extinction) | 0,222 | 0,167 |
| 110224 | Girardin productif | X (extinction) | 0,741 | 0,800 |
| 110211 | Frais de comptabilité (CGA) | X (extinction) | 0,146 | 0,000 |
| 130302 | Déficits fonciers (Malraux, MH) | X (extinction) | 0,064 | 0,070 |
| 130215 | Cosse | X (extinction) | 0,047 | 0,045 |
| 110302 | Réduction outre-mer (30 à 40 %) | A (non tranchée, gardée) | 0,462 | 0,462 |
| 120501 | Assistants maternels | A (non tranchée, gardée) | 0,464 | 0,464 |
| 120508 | Retraite en capital (7,5 %) | A (non tranchée, gardée) | 0,405 | 0,448 |
| 110215 | Scolarité, secondaire | A (non tranchée, gardée) | 0,226 | 0,229 |
| 110242 | Scolarité, supérieur | A (non tranchée, gardée) | 0,225 | 0,228 |
| 110202 | Cotisations syndicales | A (non tranchée, gardée) | 0,155 | 0,158 |
| 120127 | Réservistes | A (non tranchée, gardée) | 0,113 | 0,110 |
| 120123 | Sapeurs-pompiers volontaires | A (non tranchée, gardée) | 0,084 | 0,084 |
| 120134 | Aide de l'employeur aux services à la personne | A (non tranchée, gardée) | 0,043 | 0,043 |
| 120202 | Prestations familiales, AAH | P (prestation, gardée) | 1,577 | 1,598 |
| 120203 | Minima, prime d'activité | P (prestation, gardée) | 0,131 | 0,131 |
| 120205 | APA | P (prestation, gardée) | 0,139 | 0,139 |
| 120206 | PCH | P (prestation, gardée) | 0,102 | 0,120 |
| 120201 | Aides au logement | P (prestation, gardée) | 0,060 | 0,062 |
| 140102 | Livret A | C (partie 4) | 1,045 | 0,584 |
| 140103 | Livret bleu | C (partie 4) | 0,085 | 0,045 |
| 140104 | LDDS | C (partie 4) | 0,427 | 0,243 |
| 140106 | Livret jeune | C (partie 4) | 0,012 | 0,009 |
| 140101 | Épargne logement | C (partie 4) | 0,331 | 0,158 |
| 140119 | Assurance-vie | C (partie 4) | 0,584 | 0,574 |
| 140105 | LEP (maintenu) | C (partie 4) | 0,149 | 0,088 |
| 140117 | PEA (maintenu) | C (partie 4) | 0,488 | 0,000 |
| 140123 | PEP | C (partie 4) | 0,147 | 0,122 |
| 140109 | Épargne salariale (revenus) | C (partie 4) | 0,698 | 0,698 |

Totaux (réalisé 2025) : exonérations supprimées (E) 6,55 Md€, dont participation et intéressement
3,08 ; réductions et crédits supprimés (R) 6,88 ; demi-parts supprimées (D)
1,36 ; dons 2,17 ramenés à 1,64 ; en extinction (X) 2,71 ; non tranchées
(A) 2,18. Ne figurent pas dans ce tableau, parce qu'ils ne sont pas des dépenses fiscales au sens
budgétaire, les quotients conjugal et familial, la déduction de 10 % des salariés et la CSG réduite des retraités :
leur effet est simulé dans le modèle de foyers et compris dans l'écart entre 309,9 et
228,7 Md€. Aucun coût publié de la déduction de 10 % n'a été trouvé.

## 1.6 Heures supplémentaires : la seule recette nette de ce bloc

La réduction de cotisations salariales sur les heures supplémentaires a coûté
2,35 Md€ en 2025 [D, CCSS octobre 2026]. Sa suppression
rapporte ces cotisations ; le revenu imposable baisse d'autant et le nouvel impôt en reperd 20 % (taux marginal moyen
supposé [H]) : $2{,}35 \times 0{,}8$ = **1,88 Md€** par an dès 2028. L'exonération
d'impôt sur le revenu de ces heures (2,21 Md€) est, elle, simulée dans le barème et rendue en baisse de taux.

## 1.7 Limites

Le calcul donne la recette et le barème, pas la distribution des gains et des pertes : un salarié seul sans niche
gagne à tous les niveaux ; la baisse est financée par les couples aux revenus inégaux, les retraités et les
utilisateurs des niches supprimées, dont l'effort net n'est pas chiffré. Si les revenus étaient surestimés de 6 %, il
faudrait 55 % en haut au lieu de 50 % pour la même recette. Les taux marginaux cumulés avec la prime d'activité et les
aides au logement ne sont pas calculés. Le lissage optionnel sur cinq ans des revenus professionnels n'est pas chiffré.

# 2. Foncier : une taxe sur le sol contre la moitié des droits de mutation

## 2.1 Ce que fait la réforme

Les droits de mutation à titre onéreux (DMTO), payés à chaque achat immobilier, sont divisés par deux dans un premier
temps, en trois paliers (2028, 2029, 2030 : taux de 5,81 → 4,84 → 3,87 → 2,90 %) [C]. En contrepartie, une taxe nationale
de 0,25 % par an porte sur la seule valeur du sol, hors constructions [C]. La taxe foncière communale demeure, sur une
base où chaque euro de sol compte pour quatre euros de bâti [C], le conseil municipal votant le taux. Le chiffrage
antérieur au 19/12/2026 portait sur une taxe de 0,5 % et la suppression complète des droits ; aller plus loin que la
moitié n'est pas chiffré ici.

## 2.2 L'assiette : la valeur du sol

**Donnée [D].** Comptes de patrimoine de l'Insee (tableau 8.200, fin 2025) : terrains des ménages, des sociétés et des
associations, hors terres agricoles et biens publics : 6 656 Md€, dont 565 de terrains non bâtis ; bâti 6 560 Md€.

**Capitalisation [H/K].** Une taxe annuelle permanente fait baisser le prix du sol : un terrain qui rapporte 3 000 € de
loyer par an vaut 100 000 € si l'acheteur exige 3 % ; s'il doit payer 0,25 % de taxe et veut encore 3 % net, les
3 000 € doivent représenter 3,25 % du prix, qui tombe à 3 000 / 0,0325 ≈ 92 300 €. Appliqué à tout le sol, avec un
rendement exigé $r$ = 3 % [H] : valeur après réforme $S\,r/(r+t)$ = 6 656 × 3/3,25 = 6 144 Md€
(soit −7,7 %), et taxe $E = t\,S\,r/(r+t)$ = 0,25 % × 6 144 = **15,36 Md€** (16,6 sans baisse des prix).
Sensibilité : 15,1 Md€ si $r$ = 2,5 %, 15,7 Md€ si $r$ = 4 %. Sans les terrains non bâtis : 14,1 Md€. On
suppose que la baisse des droits ne fait pas remonter le prix du sol [H] ; si elle le faisait, la recette atteindrait
15,7 à 16,1 Md€.

## 2.3 Les droits de mutation divisés par deux

**Donnée et correction [D/K].** Les droits ont rapporté 16,15 Md€ sur les ventes de 2025, une fois retirée la hausse
temporaire de taux (montant reconstitué par les auteurs à partir de l'OFGL et des fichiers de ventes DVF). Les ventes de
2025 sont basses : les droits représentent 0,571 % du PIB en 2025 contre 0,665 % en moyenne de 2016 à 2025. Pour retirer
un niveau moyen et non un creux, on multiplie par le rapport des deux : 16,15 × 0,665 / 0,571 = 18,8 Md€ pour
la totalité des droits ; la moitié supprimée coûte donc **9,4 Md€** [K]. L'Insee indique 17,7 Md€ de droits en
2025 contre 16,7 pour l'OFGL ; l'écart de périmètre n'est pas expliqué. Sur les seules ventes de 2025, le solde gagnerait
1,3 Md€ par an.

## 2.4 Ce que la taxe coûte ailleurs

**Déductibilité [D/H].** La taxe est déductible du bénéfice des sociétés et des revenus fonciers des bailleurs (droit en
vigueur). Les auteurs estiment qu'environ 21 % de la taxe est payée par des sociétés et 17 % par des bailleurs, avec des
taux effectifs d'économie de 20 % et 25 % [H] : $(0{,}20 \times 21~\% + 0{,}25 \times 17~\%) \times 15{,}36 \approx$
**1,3 Md€** par an, encaissés l'année suivante.

**Report de paiement [C/H].** Les propriétaires occupants modestes peuvent différer la hausse jusqu'à la vente ou la
succession. Provision : 25 % des hausses des propriétaires occupants sont dues par des ménages éligibles, la moitié
choisit le report, intérêt de 3 %, 1/15 du stock remboursé chaque année. Coût net : 0,5 Md€ en 2032,
0,3 en 2040.

**Achats différés [H].** En 2027, une partie des acheteurs attend la baisse des droits : 3 % des ventes annuelles
décalées de décembre à janvier par point de baisse annoncée (calé sur Bérard et Trannoy, 2018) : −0,5 Md€.

## 2.5 Taxe communale à deux taux

Pour simuler la bascule, chaque commune garde sa recette [C] : base sol + bâti/4, taux $t_c$ = recette / base. Exemple
fictif : une commune lève 1 M€ sur 200 M€ de bâti et 75 M€ de sol ; base pondérée $200 + 4 \times 75$ = 500 M€ ; taux du
bâti 0,2 %, du sol 0,8 % ; le bâti paie 400 000 €, le sol 600 000 €. Taux communal moyen obtenu : 0,582 % du sol et
0,146 % du bâti.

## 2.6 Trajectoire (calendrier A, Md€ de 2025)

|  | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2035 | 2040 |
| -------------------------- | -----: | -----: | ------: | ------: | ------: | ------: | ------: | ------: |
| Taxe sur le sol | +0,0 | +5,1 | +10,2 | +15,4 | +15,4 | +15,4 | +15,4 | +15,4 |
| Droits de mutation | +0,0 | −3,1 | −6,3 | −9,4 | −9,4 | −9,4 | −9,4 | −9,4 |
| Achats différés | −0,5 | +0,0 | +0,0 | +0,3 | +0,0 | +0,0 | +0,0 | +0,0 |
| Report de paiement | +0,0 | −0,2 | −0,4 | −0,6 | −0,5 | −0,5 | −0,4 | −0,3 |
| Déductibilité | +0,0 | +0,0 | −0,4 | −0,9 | −1,3 | −1,3 | −1,3 | −1,3 |
| **Net** | −0,5 | +1,8 | +3,1 | +4,8 | +4,1 | +4,2 | +4,3 | +4,4 |

Calendriers B et C [C] : la bascule se fait en dix ou vingt paliers au lieu de trois. Le foncier dégage alors
2,2 et
1,1 Md€ en 2032 (au lieu de 4,2) ;
le niveau final est voisin.

## 2.7 Limites

Valeurs du sol des sociétés sans géographie ; contenu mal connu des terrains non bâtis (8,5 % de la recette) ; taxe
répartie au prorata de la valeur dans chaque commune ; rotation des logements mesurée sur une seule année de ventes ;
calendrier d'évaluation des terrains ambitieux. La reprise durable des ventes, la mobilité et la construction
supplémentaire ne sont pas chiffrées. Le partage du produit entre l'État et les collectivités n'est pas fixé.

# 3. Impôt sur les sociétés

## 3.1 Ce que fait la réforme

Le taux revient à 25 % pour toutes les sociétés [C]. La contribution exceptionnelle sur les bénéfices des grands
groupes, créée pour 2025 et reconduite en 2026 puis en 2027, n'est pas reconduite en 2028. Le Gouvernement en attend
5 Md€ en 2027 aux taux du projet de loi (15,7 et 31,4 % de l'impôt, soit un taux global de 29,75 et 33,68 %) [D] ; le
texte adopté retient 17,9 et 35,8 % (30,30 et 34,78 %), non vérifié sur le texte définitif. On porte le rendement au
prorata, $5{,}0 \times 35{,}8/31{,}4 = 5{,}7$ Md€ de 2027 [H], soit **5,37 Md€ de 2025** par an dès 2028 (elle
est payée par acompte en décembre). En droit, elle s'éteint d'elle-même fin 2027 : mesurée contre le droit en vigueur,
sa fin ne coûte rien ; on la compte parce que les recettes de 2027 la contiennent. La contribution sociale sur les
bénéfices (3,3 % de l'impôt au-delà de 763 000 €, qui porte le taux des grandes sociétés à 25,8 %) est supprimée elle
aussi : 1,52 Md€ en 2024 (Voies et moyens, PLF 2026) [D] ; les comptes nationaux donnent 1,15 Md€ en 2025 ; on retient la
valeur haute [C], soit **1,52 Md€** par an dès 2028. Les sociétés déduisent tout de suite la moitié du prix de leurs équipements et de
leurs logiciels achetés, dès l'exercice 2028 ; l'autre moitié suit l'amortissement habituel. Les pertes reportées
sont revalorisées chaque année au taux d'emprunt de l'État. En contrepartie disparaissent le taux réduit de 15 % des
petites sociétés, le crédit d'impôt recherche, la boîte à brevets, les crédits culture, les niches de l'outre-mer et
les autres crédits sectoriels. La taxe au tonnage des armateurs est gardée.

## 3.2 La déduction immédiate : un exemple

Une société gagne 100 € par an avant le coût de sa machine ; elle l'achète 100 € et l'utilise cinq ans ; son bénéfice
est taxé à 25 % (exemple fictif). Sans réforme, elle déduit 20 € par an : 80 € imposables, 20 € d'impôt chaque année.
Avec la réforme, elle déduit 50 € tout de suite et 10 € par an sur l'autre moitié : 60 € la première année (impôt
$0{,}25 \times 40$ = 10 €), puis 10 € par an (impôt $0{,}25 \times 90$ = 22,50 €).

| Année | 1 | 2 | 3 | 4 | 5 | Total |
|---|---:|---:|---:|---:|---:|---:|
| Impôt sans réforme | 20 | 20 | 20 | 20 | 20 | 100 |
| Impôt avec réforme | 10 | 22,5 | 22,5 | 22,5 | 22,5 | 100 |

L'impôt total est le même : l'État avance 10 € la première année et les récupère par 2,50 € pendant quatre ans. La
société emprunte 10 € de moins l'année de l'achat et économise les intérêts : c'est ce qui rend l'investissement plus
rentable. Pour l'État, le coût d'une année est l'avance accordée sur les achats de l'année moins ce qu'il récupère sur
les achats passés : si une seconde machine est achetée l'année suivante, il avance 10 € et récupère déjà 2,50 €, d'où un
coût de 7,50 €.

## 3.3 La déduction immédiate : le calcul national

**Achats [D/H].** Investissement des sociétés non financières en 2025 (Insee, comptes nationaux, tableau 8.212) :
84 Md€ d'équipements retenus ; 77,5 Md€ de logiciels et bases de données, dont on ne retient que les logiciels achetés,
estimés à 40 % [H], soit 31 Md€ en 2025 (0,40 × 77,5 × 1,03² = 32,9 Md€ en 2027). Croissance de 3 % par an en
euros courants [H].

**Plans actuels [D/H].** Équipements achetés en moyenne à mi-année, amortis sept ans, moitié en linéaire (1/14 la
première année, puis 1/7), moitié en dégressif (coefficient 2,25, CGI art. 39 A : 16,1 % la première année) : en moyenne
**11,6 %** du prix déduit la première année. Logiciels sur trois ans, achat à mi-année : 1/6, 1/3, 1/3, 1/6 (16,7 % la
première année).

**Part imposable [H].** Une société en perte ne peut rien déduire de plus tout de suite. On suppose que 75 % des
achats sont faits par des sociétés qui paient l'impôt ; cette part n'est mesurée nulle part en France (environ 50 % aux
États-Unis au début des années 2000).

**Formule [K].** Pour les achats $I_t$ de l'exercice $t$, la déduction supplémentaire vaut la première année
$b\,(1 - p_0)\,I_t$ ($b$ = 50 %, $p_0$ la première annuité du plan) et, les années suivantes, $-b\,p_k\,I_t$ (les annuités
qui ne seront plus déduites). Le coût en impôt de l'exercice $t$ est $0{,}25 \times 0{,}75 \times$ la somme de ces termes
sur toutes les générations d'achats ; il est encaissé l'année $t+1$ et divisé par $1{,}03^{(t+1)-2025}$. Premier
exercice (2028), en raccourci : $0{,}25 \times 0{,}75 \times 0{,}5 \times [84 \times (1 - 0{,}116) + 31 \times (1 - 0{,}167)]
\approx 9{,}4$ Md€ (en euros de 2025, avant décalage), soit **9,1 Md€** dans les recettes de 2029 une fois
ramené d'un an. C'est le maximum : dès l'année suivante, l'État récupère les annuités des achats passés.

Coût de la déduction de 50 % dès 2028, logiciels compris (Md€ de 2025, années d'encaissement ; programme is8) :

|  | 2029 | 2030 | 2031 | 2032 | 2033 | 2035 | 2040 |
| ------------------------------------------------- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Déduction 50 % dès 2028 | −9,11 | −6,66 | −4,60 | −3,24 | −2,46 | −0,96 | −0,74 |
| Calendrier antérieur (25 % puis 50 %, logiciels en 2030) | −3,38 | −5,99 | −6,99 | −5,02 | −3,28 | −1,33 | −0,74 |

Le coût ne s'annule pas : à terme (0,74 Md€), il reste l'avance sur la croissance des achats d'une année
sur l'autre. Démarrer à 50 % dès 2028 au lieu du calendrier antérieur coûte 5,7 Md€ de plus en
2029, rendus ensuite (−0,55 Md€ en cumul 2028-2040). Le programme reproduit le
calendrier antérieur à 0,0006 Md€ près (contrôle).

## 3.4 Les pertes revalorisées

**Mécanisme.** Une société qui perd 100 € et redevient bénéficiaire quatre ans plus tard déduit aujourd'hui 100 €, qui
valent moins qu'au départ. Revalorisés chaque année au taux de l'État (3,37 %, moyenne de l'OAT à dix ans en 2025 [D],
supposé constant [H]), les 100 € deviennent $100 \times 1{,}0337^4 \approx$ 114 € ; l'impôt baisse de 3,50 €. Une société
qui reste en perte n'en tire rien.

**Calcul [D/H/K].** 35 Md€ de pertes antérieures sont déduites chaque année (DGFiP, *Statistiques* n° 51, exercice 2025
[D]) ; âge moyen à l'imputation, quatre ans [H] : $0{,}25 \times 35 \times (1{,}0337^4 - 1)$ = **1,24 Md€** par an
en régime. Seules les pertes nées à partir de 2028 sont revalorisées : la part éligible monte d'un quart par an et
l'âge pris en compte d'un à quatre ans. Sensibilité (Md€) : 25 Md€ et deux ans 0,43 ; 40 Md€ et six ans
2,20.

|  | 2029 | 2030 | 2031 | 2032 | 2033 et après |
| ----------------------------- | -------: | -------: | -------: | -------: | -------------------: |
| Coût (encaissement) | +0,00 | −0,07 | −0,30 | −0,69 | −1,24 |

## 3.5 Les niches supprimées

**Taux réduit de 15 % [D/K].** Les petites sociétés paient 15 % sur les 42 500 premiers euros de bénéfice ; à 25 %,
elles paient au plus 4 250 € de plus par an. Coût retenu : 2,8 Md€, chiffre cité par le rapporteur général du budget en
commission des finances (Assemblée nationale, 18 octobre 2024), porté en 2025 au rythme des recettes d'impôt sur les
sociétés. Calcul direct : 30,6 Md€ de bénéfices imposés à 15 % en 2025 (DGFiP, *Statistiques* n° 51) × 10 points = 3,1
Md€. Ce n'est pas une dépense fiscale au sens budgétaire. Encaissement : 1,41 Md€ en 2029 (moitié),
2,82 dès 2030.

**Crédit d'impôt recherche [D/C/H].** Coût publié : 7,273 Md€ réalisés en 2025,
7,067 en 2026, **7,382** prévus en 2027 (code 200302). La partie III du rapport en compte
5,2 Md€ ; on compte ici le reste, moins 20 % (perte possible d'autres recettes si la recherche baisse) :
$(7,382 - 5{,}2) \times 0{,}8$ = **1,75 Md€**, à partir de 2032 seulement : jusqu'en
2031, l'État impute ou rembourse encore les crédits nés avant la réforme (report de trois ans, puis remboursement).
Cette convention est prudente : les crédits imputés dans l'année disparaissent dès 2029.

**Crédits culture [D/H].** Huit crédits (audiovisuel, cinéma, tournages étrangers, spectacle vivant, jeux vidéo,
phonographie, théâtre, édition musicale) : 0,613 Md€ prévus en
2027 ; décote de 25 % (cotisations et TVA perdues si des tournages partent) : **0,50 Md€** dès 2030 (moitié
en 2029).

**Outre-mer [D].** Trois dispositifs (codes 210325, 320136, 210322 ; réalisé 2025) :
0,649 Md€, moitié en 2028, en entier dès 2029.

**Autres crédits sectoriels et petites niches [D].** 0,508 Md€ (prévision 2027), sans décote, moitié en 2029, en
entier dès 2030. Dont 0,315 Md€ de crédits à échéance légale proche (industrie verte, agriculture
biologique, haute valeur environnementale) : le gain suppose qu'ils auraient été reconduits.

**Boîte à brevets [D/H].** Les revenus nets de brevets sont taxés à 10 % au lieu de 25 % (CGI art. 238) : coût
1,554 Md€ prévu pour 2026 (réalisé 2025 : 1,232 ; 2027 non chiffré).
Ces revenus sont mobiles : on n'en compte que la moitié [H], **0,78 Md€** dès 2029. Aucune évaluation
publique récente n'a été trouvée (rapport du Sénat n° 808, 2025 : régime non évalué depuis 2019) ; la recherche
empirique européenne (Gaessler, Hall et Harhoff, 2021) trouve un effet sur la localisation des brevets, pas sur la
recherche.

## 3.6 L'inventaire des 84 niches de l'impôt sur les bénéfices

Classement de toutes les dépenses fiscales des codes 20 à 32 du tome II (montant 2027, sinon dernier connu, Md€). Les 14 niches sans montant chiffré ne sont pas listées.


**Supprimées dans ce bloc : 8,647 Md€.**

| Code | Dépense | Md€ |
| ------ | --------------------------------------------------------------------- | ----: |
| 200302 | Crédit d’impôt en faveur de la recherche | 7,382 |
| 210325 | Crédit d’impôt à raison des investissements productifs réalisés dans les départements d’outre-m… | 0,347 |
| 320129 | Crédit d’impôt pour dépenses de production d’œuvres audiovisuelles | 0,169 |
| 320136 | Crédit d’impôt à raison des investissements effectués dans le secteur du logement social dans l… | 0,168 |
| 320140 | Crédit d’impôt pour dépenses de production exécutive d’œuvres cinématographiques et audiovisuel… | 0,149 |
| 320121 | Crédit d’impôt pour dépenses de production déléguée d’œuvres cinématographiques ou audiovisuell… | 0,145 |
| 210322 | Abattement applicable aux bénéfices des entreprises provenant d’exploitations situées dans les … | 0,137 |
| 320142 | Crédit d’impôt pour dépenses de production de spectacles vivants | 0,057 |
| 320135 | Crédit d’impôt pour les entreprises de création de jeux vidéo | 0,053 |
| 320128 | Crédit d’impôt pour la production phonographique | 0,034 |
| 320145 | Crédit d’impôt en faveur des représentations théâtrales d’œuvres dramatiques ou de cirques | 0,005 |
| 320148 | Crédit d’impôt pour dépenses d’édition d’œuvres musicales | 0,001 |

**Nouvelles suppressions : 0,508 Md€.**

| Code | Dépense | Md€ |
| ------ | --------------------------------------------------------------------- | ----: |
| 210316 | Crédit d’impôt en faveur des entreprises agricoles utilisant le mode de production biologique | 0,191 |
| 210333 | Crédit d’impôt au titre des investissements dans l’industrie verte (C3IV) | 0,116 |
| 210318 | Crédit d’impôt en faveur des métiers d’art | 0,042 |
| 200311 | Crédit d’impôt en faveur de la recherche collaborative | 0,032 |
| 250301 | Crédit d’impôt au titre des dépenses de mécanisation collective | 0,030 |
| 320146 | Réduction d’impôt sur les sociétés à raison des investissements productifs neufs et des investi… | 0,024 |
| 320113 | Déduction des investissements productifs réalisés dans les départements et collectivités d’outr… | 0,019 |
| 220110 | Exonération d’impôt sur les bénéfices pour les activités commerciales, artisanales ou de santé … | 0,013 |
| 210330 | Crédit d’impôt en faveur des entreprises agricoles disposant d’une certification d’exploitation… | 0,008 |
| 230604 | Exonération totale ou partielle des bénéfices réalisés par les jeunes entreprises innovantes à … | 0,007 |
| 320143 | Réduction d’impôt pour mise à disposition d’une flotte de vélos | 0,006 |
| 210203 | Déduction sur cinq ans du prix d’acquisition des œuvres originales d’artistes vivants et d’inst… | 0,004 |
| 320141 | Imposition au taux réduit de 19 % des plus-values de cession de locaux professionnels ou de ter… | 0,004 |
| 320147 | Créance d’impôt sur les sociétés en faveur du logement locatif intermédiaire | 0,004 |
| 230409 | Provision pour investissement des sommes excédant l’obligation légale de la participation et po… | 0,003 |
| 230303 | Majoration de la base de calcul des amortissements des immobilisations acquises au moyen de pri… | 0,001 |
| 230609 | Exonération d’impôt sur les bénéfices pour les entreprises créées dans les zones de développeme… | 0,001 |
| 320118 | Réduction d’impôt sur les sociétés pour les entreprises ayant effectué des versements en faveur… | 0,001 |
| 320122 | Déduction pour les groupements d’employeurs des sommes inscrites à un compte d’affectation spéc… | 0,001 |
| 320138 | Déduction de la part des excédents mis en réserves impartageables par les sociétés coopératives… | 0,001 |

**Boîte à brevets (supprimée) et taxe au tonnage (gardée) : 1,874 Md€.**

| Code | Dépense | Md€ |
| ------ | --------------------------------------------------------------------- | ----: |
| 210326 | Taxation au taux de 10 % des revenus issus de certains actifs de propriété industrielle | 1,554 |
| 320119 | Détermination du résultat imposable des entreprises de transport maritime en fonction du tonnag… | 0,320 |

**Comptées dans la partie III du rapport : 2,768 Md€.**

| Code | Dépense | Md€ |
| ------ | --------------------------------------------------------------------- | ----: |
| 210309 | Réduction d’impôt au titre des dons faits par les entreprises à des œuvres ou organismes d’inté… | 1,894 |
| 220104 | Exonération d’impôt sur les bénéfices pour les entreprises créées ou reprises dans les ZRR | 0,379 |
| 210308 | Crédit d’impôt famille | 0,217 |
| 210305 | Crédit d’impôt pour investissement en Corse | 0,098 |
| 220102 | Exonération du bénéfice réalisé par les entreprises qui exercent une activité dans une zone urb… | 0,086 |
| 220109 | Exonération d’impôt sur les bénéfices pour les entreprises créées ou reprises dans les zones Fr… | 0,050 |
| 230602 | Exonération totale ou partielle des bénéfices réalisés par les entreprises nouvelles qui se cré… | 0,037 |
| 230606 | Exonération d’impôt sur les bénéfices pour les entreprises qui exercent ou créent une activité … | 0,005 |
| 230605 | Exonération du bénéfice réalisé par les entreprises créées en zones de restructuration de la dé… | 0,001 |
| 230608 | Exonération d’impôt sur les bénéfices pour les entreprises créées dans les bassins urbains à dy… | 0,001 |

**Logement, hors champ : 2,019 Md€.**

| Code | Dépense | Md€ |
| ------ | --------------------------------------------------------------------- | ----: |
| 210313 | Crédits d’impôt « Prêt à taux zéro » et « Prêt à taux zéro renforcé PTZ+ » | 1,165 |
| 300102 | Exonération des organismes d’HLM et des offices publics d’aménagement et de construction (OPAC) | 0,500 |
| 210321 | Crédit d’impôt « Eco prêt à taux zéro » | 0,354 |

**Organismes et transparence, hors champ : 1,643 Md€.**

| Code | Dépense | Md€ |
| ------ | --------------------------------------------------------------------- | ----: |
| 300210 | Exonération des sociétés de placement à prépondérance immobilière à capital variable (SPPICAV) | 0,642 |
| 300206 | Exonérations des produits retirés par les sociétés d’investissements immobiliers cotées, ainsi … | 0,471 |
| 300101 | Exonération sous certaines conditions : - des coopératives agricoles et de leurs unions ; - des… | 0,147 |
| 300211 | Exonération en matière d’impôt sur les sociétés des revenus patrimoniaux perçus par les fondati… | 0,136 |
| 300203 | Exonération des sociétés de capital-risque (SCR) | 0,102 |
| 320105 | Taxation à taux réduit de certains revenus mobiliers perçus par des organismes sans but lucrati… | 0,085 |
| 320115 | Non-assujettissement à l’impôt sur les sociétés des résultats des activités des associations co… | 0,027 |
| 300208 | Exonération des établissements publics de recherche, des établissements publics d’enseignement … | 0,022 |
| 300110 | Exonération des unions d’économie sociale | 0,005 |
| 300209 | Exonération des droits d’adhésion perçus par les sociétés d’assurance mutuelles | 0,004 |
| 230411 | Provision pour risque d’intervention du fonds de garantie des dépôts et de résolution | 0,002 |

**Éteintes ou en extinction : 0,744 Md€.**

| Code | Dépense | Md€ |
| ------ | --------------------------------------------------------------------- | ----: |
| 200310 | Crédit d’impôt en faveur de l’innovation | 0,350 |
| 200401 | Déduction exceptionnelle de 40 % du prix de revient de certains biens limitativement énumérés, … | 0,207 |
| 210329 | Crédit d’impôt en faveur des entreprises agricoles qui n’utilisent pas de produits phytopharmac… | 0,081 |
| 210324 | Crédit d’impôt en faveur de la compétitivité et de l’emploi | 0,040 |
| 210332 | Faculté temporaire de déduction fiscale de l’amortissement du fonds commercial | 0,029 |
| 200402 | Déduction exceptionnelle en faveur des acquisitions de véhicules de 2,6 tonnes et plus fonction… | 0,014 |
| 210315 | Crédit d’impôt au titre des dépenses engagées pour la formation du chef d’entreprise | 0,007 |
| 210328 | Crédit d’impôt au titre des dépenses engagées par les PME pour la rénovation énergétique de leu… | 0,005 |
| 200403 | Déduction exceptionnelle de 40 % en faveur des entreprises investissant dans des équipements de… | 0,004 |
| 230105 | Déduction exceptionnelle en faveur de l’investissement des entreprises utilisatrices d’engins f… | 0,004 |
| 230102 | Déduction exceptionnelle en faveur de l’investissement des PME dans la robotique et la digitali… | 0,002 |
| 310206 | Amortissement exceptionnel sur cinq ans des investissements réalisés dans les petites et moyenn… | 0,001 |

Le classement suit trois règles : une niche n'est comptée qu'une fois (ici ou en partie III) ; les régimes de
transparence (SIIC, SPPICAV, organismes sans but lucratif) et le logement social sont hors champ, parce que l'impôt y
est payé ailleurs ou relève d'une autre politique ; les dispositifs éteints ne rapportent rien à supprimer. La note du
programme qui qualifie la boîte à brevets de « gardée » date d'avant la décision du 18/12 au soir : elle est supprimée
dans le chiffrage (is8).

## 3.7 Tableau annuel du bloc (Md€ de 2025)

|  | 2028 | 2029 | 2030 | 2031 | 2032 | 2035 | 2040 |
| ------------------------------------------- | ----: | -----: | ----: | ----: | ----: | ----: | ----: |
| Déduction immédiate de la moitié | +0,00 | −9,11 | −6,66 | −4,60 | −3,24 | −0,96 | −0,74 |
| Pertes revalorisées | +0,00 | +0,00 | −0,07 | −0,30 | −0,69 | −1,24 | −1,24 |
| Taux réduit et crédits culture | +0,00 | +1,66 | +3,32 | +3,32 | +3,32 | +3,32 | +3,32 |
| Crédit d'impôt recherche (hors partie III) | +0,00 | +0,00 | +0,00 | +0,00 | +1,75 | +1,75 | +1,75 |
| Niches outre-mer | +0,32 | +0,65 | +0,65 | +0,65 | +0,65 | +0,65 | +0,65 |
| Autres crédits sectoriels | +0,00 | +0,25 | +0,51 | +0,51 | +0,51 | +0,51 | +0,51 |
| Boîte à brevets | +0,00 | +0,78 | +0,78 | +0,78 | +0,78 | +0,78 | +0,78 |
| Fin de la contribution exceptionnelle | −5,37 | −5,37 | −5,37 | −5,37 | −5,37 | −5,37 | −5,37 |
| Fin de la contribution sociale de 3,3 % | −1,52 | −1,52 | −1,52 | −1,52 | −1,52 | −1,52 | −1,52 |
| **Total** | −6,57 | −12,66 | −8,38 | −6,54 | −3,82 | −2,09 | −1,87 |

**Sensibilités.** Si 100 % des achats étaient faits par des sociétés imposables, le coût de 2029 passerait de
9,1 à 12,1 Md€. Compter le coût entier de la boîte à brevets ajouterait
0,78 Md€. Calculé sur le coût exécuté de 2025 (7,273), le reliquat du crédit d'impôt recherche vaudrait
1,66 Md€. Le taux réduit vaudrait 3,1 au lieu de 2,8 Md€ au calcul direct. Les pertes coûtent de
0,4 à 2,2 Md€ selon le volume et l'attente.

# 4. Revenus de l'épargne : un seul taux, plus bas

## 4.1 Ce que fait la réforme

Les produits de l'assurance-vie (fin du taux de 7,5 % et de l'abattement après huit ans), les revenus et gains de
l'épargne salariale, les plans d'épargne populaire et quelques régimes résiduels passent au prélèvement forfaitaire
unique (PFU), par cinquièmes de 2028 à 2032 [C]. Ce que cela rapporte finance une baisse du taux pour tous les
épargnants, de 31,4 % à 30 % [C]. Les livrets réglementés (A, bleu, de développement durable, jeune) restent hors de
l'assiette dans le scénario central, dans l'attente d'un arbitrage sur l'épargne réglementée et ses emplois ; une
variante les y fait entrer et ramène le taux à 28 % (4.5). Gardés dans les deux cas : le livret d'épargne populaire
(LEP) ; le PEA, fusionné avec le PEA-PME en une enveloppe de 150 000 € réservée aux entreprises européennes, cotées ou
non, sans les fonds qui répliquent par contrat d'échange un indice hors d'Europe ; le plan d'épargne retraite et
l'épargne logement, inchangés. Le chiffrage antérieur au 19/12/2026 retenait 27 % avec les livrets.

## 4.2 La règle

Les avantages supprimés rapportent $\Delta R$ au taux d'aujourd'hui. On rend $\Delta R$ en baissant la part « impôt » du
PFU (12,8 %) de $\Delta i = \Delta R / B$, où $B$ est l'assiette élargie qui paiera le nouveau taux. Les prélèvements
sociaux gardent leurs taux de 2026 (18,6 % depuis la LFSS 2026 ; 17,2 % sur l'assurance-vie, l'épargne logement et le
PEP) [D]. Ne sont pas comptés comme recette nouvelle : les revenus déjà au PFU (assurance-vie de moins de huit ans,
épargne logement ouverte depuis 2018, gains des PER), les prélèvements sociaux déjà payés, l'entrée de l'intéressement
et de la participation (comptée dans la réforme de l'impôt sur le revenu, dépense 120108), la déduction des versements
sur un PER (report d'impôt).

## 4.3 Les lignes


| Ligne | Assiette $B$ | Recette $\Delta R$ | Statut | Calcul |
| -------------------------------- | ----: | -------: | ---- | -------------------------------- |
| Revenus déjà au PFU (dividendes, intérêts, plus-values) | 81,99 | — | D/H | 79,6 Md€ déclarés en 2024 (cases 2042) × 1,03 |
| Assurance-vie : fin du taux de 7,5 % et de l'abattement après huit ans | 8,01 | 0,57 | D | coût VM 0,57 ; calcul direct entre 0,37 et 0,89 ; les contrats de moins de huit ans (déjà au PFU) entrent dans l'assiette, sans recette nouvelle |
| Épargne salariale : revenus et gains des plans (PEE, PERCO) | 6,32 | 0,81 | D/H | PS déjà payés ; l'entrée (intéressement, participation) est comptée dans la réforme de l'IR ; assiette = coût / 12,8 % [H] |
| Plans d'épargne populaire | 0,95 | 0,12 | D/H | fermés depuis 2003 ; PS déjà payés ; assiette = coût / 12,8 % [H] |
| Autres régimes : FCPR, contrats d'avant 2014, impatriés, abattements sur plus-values de titres | 1,29 | 0,17 | D/H | coûts de l'ordre de la dizaine de M€ ; assiette = coût / 12,8 % [H] |
| Épargne logement d'avant 2018 | 0,00 | 0,00 | H | coût 2027 : 0,158 ; s'éteint de lui-même (PEL de plus de douze ans imposés) ; CEL non compté |
| **Total du scénario central (sans les livrets)** | 98,56 | 1,67 | K |  |
| Variante : Livrets A, bleu, LDDS et jeune : intérêts au PFU (impôt et prélèvements sociaux) | 10,39 | 3,26 | D×H | (440 + 165) Md€ × 1,7 % = 10,29, livret jeune ajouté (+1,0 %) ; taxés à 31,4 % |
| **Total de la variante (livrets compris, LEP gardé)** | 108,95 | 4,93 | K |  |

**Pourquoi les livrets feraient les deux tiers de la recette de la variante [D/H/K].** Encours fin 2025 (Banque de France) : livret A et
bleu 440 Md€, LDDS 165 Md€. Taux du livret A :
1,7 % depuis le 1er août 2026, supposé maintenu [H]. Intérêts : 605 × 1,7 % = 10,3 Md€ (10,4 avec
le livret jeune), qui échappent aujourd'hui à l'impôt *et* aux prélèvements sociaux : taxés à 31,4 %, ils rapporteraient
3,26 Md€. Le coût publié de ces exonérations n'est que de
0,88 Md€ en 2027 : il ne compte que l'impôt, au taux marginal des détenteurs.

**Assurance-vie, contrôle [D/K].** Produits des contrats de plus de huit ans déclarés en 2024 (cases 2CH, 2DH, 2UU),
portés en 2025 : 6,93 Md€. S'ils n'étaient pas taxés du tout, les passer à 12,8 % rapporterait
0,89 Md€ ; s'ils l'étaient tous à 7,5 %, 0,37. Le coût publié,
0,57, est entre les deux et c'est lui qui est retenu. Les contrats de moins de huit ans
(1,08 Md€) entrent dans l'assiette, sans recette nouvelle.

**Lignes tirées d'un coût [H].** Pour l'épargne salariale, le PEP et les régimes résiduels, seul le coût publié est
connu ; l'assiette est estimée par coût / 12,8 %. Avec coût / 30 %, le taux exact de la variante serait 26,66 % au lieu de 26,87 %.

**Épargne logement d'avant 2018 [H].** Rien n'est compté : l'exonération des PEL s'arrête à douze ans et tous les plans
d'avant 2018 l'atteignent en 2029 ; le CEL n'est pas isolé dans le coût publié.

## 4.4 Le résultat

**Scénario central, sans les livrets [K].** Baisse à recettes constantes : $\Delta i$ = 1,67 / 98,56 = 1,69 points, d'où
un taux exact de **29,71 %** (part impôt 11,11 %). Retenu : **30 %** [C] ; la baisse de 1,4 point coûte
1,38 Md€ sur l'assiette élargie et laisse 0,29 Md€ par an. Le taux baisse au rythme où s'éteignent
les avantages :

|  | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 |
| --------------------------- | --------: | --------: | --------: | --------: | --------: | --------: |
| Taux du PFU (%) | 31,4 | 31,1 | 30,8 | 30,6 | 30,3 | 30,0 |
| Solde (Md€) | +0,00 | +0,06 | +0,12 | +0,17 | +0,23 | +0,29 |

**Partage entre administrations [K].** Les placements du scénario central paient déjà les prélèvements sociaux : la
recette nouvelle et la baisse du taux portent toutes deux sur la part impôt (12,8 → 11,4 %), donc sur
l'État ; la sécurité sociale n'est pas touchée.

**Effets voulus ou acceptés [K].** Un bénéfice distribué paie au total $25 + 75 \times 0{,}30$ = 47,5 % au lieu de
$25 + 75 \times 0{,}314$ = 48,6 % (50,5 % au sommet avec la contribution sur les hauts revenus). L'avantage du PEA, qui ne
porte que sur l'impôt, passe de 12,8 à 11,4 points. Le recentrage du PEA sur l'Europe
n'est pas chiffré : les fonds éligibles qui répliquent un indice hors d'Europe gèrent plus de 30 Md€ toutes enveloppes
confondues (L'Agefi cité par Meilleurtaux, avril 2026, non vérifié à la source).

## 4.5 Variante : les livrets dans l'assiette, taux à 28 %

Si les intérêts des livrets A, bleu, de développement durable et jeune entraient dans l'assiette (LEP gardé), la recette
nouvelle passerait de 1,67 à 4,93 Md€ et l'assiette de 98,56 à 108,95 Md€ : $\Delta i$ = 4,93 / 108,95 =
4,53 points, soit un taux exact de **26,87 %** (part impôt 8,27 %). À **28 %** [C], il resterait
1,23 Md€ par an ; garder 30 % avec les livrets laisserait 3,41 Md€. Si le LEP entrait aussi : taux exact de
26,37 %. Un bénéfice distribué paierait alors 46,0 % (49,0 % avec la contribution sur les hauts
revenus) et l'avantage du PEA tomberait à 9,4 points.

**Sensibilité au taux du livret A** (taux exact de la variante) : à 1,5 %, 27,18 % ; à 2,5 %,
25,72 % ; à 3 %, 25,05 %. Aucun effet de comportement n'est
chiffré : si une partie de l'épargne des livrets partait vers des placements moins taxés, l'assiette se réduirait et le
taux exact monterait.

**Partage entre administrations dans la variante [K].** La baisse porte sur l'impôt (État) ; la recette nouvelle vient
pour 1,93 Md€ des prélèvements sociaux sur les livrets (sécurité sociale). Au taux exact, l'ensemble est
neutre, mais l'État perd 1,93 Md€ et la sécurité sociale les gagne, sauf transfert ; à 28 %, l'État perd
0,71 Md€. La variante n'est pas dans le bouclage.

# 5. Le bouclage année par année

Somme des blocs (Md€ de 2025, années d'encaissement ; + = recette pour les administrations publiques). Le nouvel impôt sur
le revenu est neutre par construction ; la ligne « revenu » ne contient que les heures supplémentaires.

|  | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2035 | 2040 |
| ---------------------------------------- | ----: | ----: | -----: | ----: | ----: | ----: | ----: | ----: |
| Revenu (heures supplémentaires) | +0,00 | +1,88 | +1,88 | +1,88 | +1,88 | +1,88 | +1,88 | +1,88 |
| Foncier | −0,55 | +1,78 | +3,15 | +4,80 | +4,13 | +4,17 | +4,26 | +4,38 |
| Impôt sur les sociétés | +0,00 | −6,57 | −12,66 | −8,38 | −6,54 | −3,82 | −2,09 | −1,87 |
| Épargne | +0,00 | +0,06 | +0,12 | +0,17 | +0,23 | +0,29 | +0,29 | +0,29 |
| **Solde** | −0,55 | −2,85 | −7,52 | −1,53 | −0,30 | +2,52 | +4,34 | +4,67 |
| Réserve plus-values au décès (hors solde) | +0,00 | +0,00 | +0,00 | +0,19 | +0,42 | +0,47 | +0,60 | +0,81 |

Le foncier monte en trois marches de 2028 à 2030 ; en 2027, des acheteurs attendent la baisse des droits. La déduction
immédiate coûte surtout en 2029 : c'est l'année faible du chiffrage (−7,5 Md€). Le retour à 25 % pour tous
(fin de la contribution exceptionnelle et de la contribution sociale) retire 6,9 Md€ chaque année à partir de 2028 : sans lui, le solde serait de +9,4 Md€ en 2032.

**Calendriers fonciers [C].** Solde du calendrier B (dix paliers) : −9,72 en 2029,
+0,55 en 2032, +4,59 en 2040 ; calendrier C (vingt paliers) :
−10,19, −0,55, +3,12. Avec 100 % des
achats faits par des sociétés imposables, le solde de 2029 du calendrier A tomberait à
−10,6 Md€.

**Réserve des plus-values au décès.** La partie III propose que les héritiers reprennent le prix d'acquisition initial
et paient l'impôt sur la plus-value à la revente. Sa recette dépend du taux du PFU : la réserve, hors solde, est réduite
dans le rapport 30/31,4 (0,81 Md€ en 2040).

# 6. Interactions, doubles comptes et récapitulatif

## 6.1 Avec la partie III du rapport

- **Crédit d'impôt recherche** : supprimé en entier ; 5,2 Md€ comptés en partie III, le reste ici
  (1,75 Md€ après décote). Pas de double compte tant que la somme reste égale au coût total.
- **Mécénat, zonages, crédit famille, Corse** : 2,768 Md€ de niches de l'impôt sur les sociétés comptées en
  partie III ; rien ici. Un zonage créé en 2027 (code 220110, 0,013 Md€) est compté ici : à retirer si la partie III l'ajoute.
- **Plus-values au décès** : leur recette baisse d'environ 4 % avec le PFU à 30 % (30/31,4 = 0,96).
- **Impôts de production** : ils sont déduits du bénéfice ; les supprimer augmente le bénéfice imposable. Chaque
  milliard supprimé rend environ 0,19 Md€ d'impôt sur les sociétés (25 % × 75 % de sociétés imposables [H]). Non compté
  ici ; à compter une fois, en partie III, en net.

## 6.2 Avec la réforme de l'impôt sur le revenu

- **Épargne salariale** : l'exonération à l'entrée de l'intéressement, de la participation et de l'abondement
  (3,08 Md€, dépense 120108) est comptée dans le nouvel impôt sur le revenu ; celle des revenus et gains des
  plans (0,81 Md€, dépenses 140109 et 150701), dans l'épargne.
- **Épargne retraite** : la déduction des versements est gardée (report d'impôt, la sortie est imposée).
- **Crédits communs à l'impôt sur le revenu et à l'impôt sur les sociétés** (agriculture biologique, métiers d'art…) :
  comptés en entier dans l'impôt sur les sociétés ; la liste des niches de l'impôt sur le revenu ne les reprend pas.
- **Option pour le barème** des revenus du capital : non simulée ; la part impôt du PFU (11,4 %) reste au-dessus du
  premier taux du barème (8 %).

## 6.3 Entre les blocs

- **Taxe sur le sol et impôt sur les sociétés** : la déductibilité (1,3 Md€) est déjà dans le bloc foncier.
- **Brevets et déduction** : la suppression de la boîte à brevets (0,78 Md€ par an comptés) finance le
  démarrage de la déduction à 50 % dès 2028, mais pas en 2029.
- **Anciens suramortissements** de 40 % : ils s'éteignent seuls ; rien n'est compté.
- **Partage entre administrations** : la baisse des droits de mutation prive les départements et les communes de la
  moitié de cette recette ; le partage du produit de la taxe sur le sol n'est pas fixé. L'épargne ne déplace rien dans le
  scénario central ; dans la variante avec les livrets, 1,9 Md€ passeraient de l'État à la sécurité sociale.

## 6.4 Récapitulatif : assiettes touchées et niches supprimées

| Impôt | Assiette avant → après | Niches supprimées : coût publié | Compté dans le solde |
|---|---|---:|---:|
| IR, CSG, CRDS | revenus après cotisations : 1 499 Md€ sans quotients ni abattements ; taux actuels 309,9 Md€ → 251,8 | dérogations nettes 58,1 Md€ (dont emploi à domicile 6,88, abattement pensions 5,35, participation 3,08) | 0 (rendu en taux) ; heures sup. +1,9 |
| Foncier | sol 6 656 Md€ (→ 6 144 après capitalisation) | moitié des droits de mutation 9,4 Md€ | +4,2 (2032) |
| Impôt sur les sociétés | bénéfices imposables 287 Md€ (2025) | 13,5 Md€ (CIR 7,38, taux réduit 2,8, brevets 1,55, culture 0,61, outre-mer 0,65, autres 0,51) | +7,0 à terme, moins déduction et pertes |
| Épargne | revenus au PFU 82,0 → 98,6 Md€ | 1,83 Md€ (assurance-vie 0,57, épargne salariale 0,81, PEP et résiduels 0,29, épargne logement 0,16) ; livrets 0,88 dans la variante seulement | +0,3 (recette 1,67, baisse du taux 1,38) |

# 7. Ce qui n'est pas chiffré, sources et programmes

## 7.1 Ce qui n'est pas chiffré

Qui gagne et qui perd au nouvel impôt sur le revenu, au-delà de quelques ménages types (effort net des retraités,
couples à un seul revenu) ; le gain d'efficacité des taux marginaux plus bas ; la baisse de la recherche après la
suppression du crédit d'impôt recherche ; la reprise des ventes immobilières et la mobilité ; l'investissement
supplémentaire dû à la déduction immédiate ; le recentrage européen du PEA ; l'assurance-vie au décès (les gains d'un
contrat transmis ne paient jamais l'impôt sur le revenu ; relève des droits de succession) ; le lissage optionnel des
revenus irréguliers ; le minimum vieillesse calculé sur la pension nette du nouvel impôt.

## 7.2 Sources principales

DGFiP : IRCOM 2024 ; cases de la déclaration 2042 des revenus 2024 ; *Statistiques* n° 51 (impôt sur les sociétés,
exercice 2025) et n° 53 (impôt sur le revenu 2025). Commission des comptes de la sécurité sociale, octobre 2026.
*Voies et moyens*, tome II, PLF 2026 et PLF 2027. Insee : comptes nationaux 2025 (tableaux 3.217, 8.200, 8.212). Banque
de France : épargne réglementée 2025. Arrêté du 28/07/2026 (taux du livret A). LFSS 2026. Conseil des prélèvements
obligatoires, rapport particulier n° 2 (2024). OFGL, droits de mutation 2025. Assemblée nationale, commission des
finances, compte rendu du 18/10/2024. Sénat, rapport n° 808 (2024-2025). Bérard et Trannoy (2018). Gaessler, Hall et
Harhoff (2021).

## 7.3 Programmes

Chemins relatifs à `fiscalite/note8p/` (dépôt `Projets-annexes`), sauf `simulation_is.py`, rangé dans `fiscalite/is/`. Chaque programme se relance par `python3 note8p/<chemin>` depuis `fiscalite/`, dans l'ordre du tableau ; `bouclage5.py` relit toutes les sorties précédentes.

| Programme | Rôle | Entrées | Sorties |
|------------------------------|--------------------|-------------------|--------------------|
| ir_simple/ir_simple.py | foyers types depuis l'IRCOM, recette à trouver, niches | IRCOM, cases 2042, Voies et moyens, CCSS | `ir_simple/sorties/ir_simple.json`, `niches.csv` |
| ir_simple/ir_lisse_final.py | barème lissé : $y_{1/2}$, abattement par enfant | ir_simple | `ir_lisse_final.json` |
| ir_simple/note_report.py | chiffres du barème repris dans les textes | ir_lisse_final | `note_report.json` |
| calculs/ircsg4_modele.py | modèle IR-CSG antérieur ; le bouclage n'en lit qu'une ligne, nulle après ajustement (recette constante) | IRCOM, CPO | `sorties/ircsg4.json` |
| calculs/foncier3_calculs.py | taxe sur le sol, droits de mutation, trajectoires, calendriers | modèle communal `foncier/`, Insee, DVF | `sorties/foncier3.json` |
| ../is/simulation_is.py | modèle des achats et des plans d'amortissement | Insee 8.212 | (module) |
| calculs/is4_reforme.py, calculs/is5_variantes.py | déduction immédiate, taux réduit, culture | simulation_is, DGFiP n° 51, Voies et moyens | `sorties/is5.json` |
| calculs/pal_calculs.py | pertes revalorisées (et autres calculs de la note) | DGFiP n° 51, OAT 2025 | `sorties/pal.json` |
| calculs/is7_niches.py | inventaire des 84 niches de l'impôt sur les bénéfices | Voies et moyens PLF 2027 | `sorties/is7.json`, `is7.md` |
| calculs/is8_deduction_brevets.py | boîte à brevets et déduction à 50 % dès 2028 | simulation_is | `sorties/is8.json`, `is8.md` |
| calculs/pfu5_assiette_large.py | PFU à recettes constantes | Voies et moyens, cases 2042, Banque de France | `sorties/pfu5.json`, `pfu5.md` |
| calculs/bouclage5.py | somme des blocs, année par année, calendriers | toutes les sorties ci-dessus | `sorties/bouclage5.json`, `bouclage5.txt` |
| fiches/verif_fiches.py | refait chaque calcul des fiches et le compare aux sorties | sorties | contrôle (arrêt au premier écart) |
| annexe_az/build_annexe.py | génère cette annexe | sorties | `annexe_az/annexe_chiffrages_A_Z.md` |

