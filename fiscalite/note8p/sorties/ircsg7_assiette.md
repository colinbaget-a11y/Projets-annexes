# Assiette du nouvel impôt sur le revenu : tableau par tranche et tests de sensibilité

Produit par `note8p/calculs/ircsg7_assiette.py`. Revenus de 2024, Md€. Statuts : [E] publié, [C] calcul, [H] hypothèse.

## 1. Comment le modèle construit l'assiette de chaque tranche

La DGFiP publie par tranche de revenu fiscal de référence (RFR) le nombre de foyers, le RFR, les salaires, les pensions et l'impôt net [E]. Elle ne publie pas les autres revenus par tranche. Le modèle les obtient par solde [C] : RFR − 90 % × (salaires + pensions), ramené à zéro s'il est négatif. De ce solde, il retire les revenus hors barème (dividendes, intérêts, plus-values : 99,8 Md€ au total [E]) ; le reste est traité comme des bénéfices d'indépendants et des loyers, qui entrent dans le nouvel impôt. C'était la base du scénario central jusqu'au 16/12/2026 ; le scénario central utilise désormais la colonne « calés » du tableau.

La répartition des revenus hors barème entre tranches n'est pas publiée. Trois conventions [H] : « prorata » (même part du solde dans chaque tranche), « haut » (logés d'abord dans les tranches les plus hautes), « mixte » (moyenne des deux, retenue dans le scénario central).

| Tranche de RFR (€) | Foyers (M) | RFR | Salaires | Pensions | Solde | Hors barème, prorata | mixte | haut | Bénéfices et loyers (solde) | idem, calés (central) | IR net | dont hors barème |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 à 10 000 | 8,07 | 27,9 | 18,4 | 16,8 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 1,7 | -0,3 | 0,0 |
| 10 001 à 12 000 | 1,58 | 17,4 | 10,8 | 9,7 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 1,1 | -0,1 | 0,0 |
| 12 001 à 15 000 | 2,60 | 35,1 | 23,2 | 17,4 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 2,1 | -0,2 | 0,0 |
| 15 001 à 20 000 | 5,22 | 92,4 | 71,5 | 32,7 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 4,0 | -0,1 | 0,0 |
| 20 001 à 30 000 | 8,72 | 212,4 | 159,4 | 75,5 | 1,0 | 0,5 | 0,3 | 0,0 | 0,7 | 5,8 | 4,0 | 0,0 |
| 30 001 à 50 000 | 8,54 | 329,0 | 223,3 | 125,3 | 15,2 | 7,9 | 4,0 | 0,0 | 11,3 | 16,8 | 12,8 | 0,4 |
| 50 001 à 100 000 | 5,49 | 366,6 | 273,5 | 90,0 | 39,5 | 20,6 | 10,3 | 0,0 | 29,2 | 31,1 | 26,6 | 1,1 |
| 100 001 à 200 000 | 1,12 | 146,2 | 100,7 | 19,5 | 38,0 | 19,8 | 15,7 | 11,6 | 22,3 | 22,6 | 20,5 | 1,6 |
| 200 001 à 300 000 | 0,16 | 39,1 | 20,8 | 2,9 | 17,7 | 9,2 | 12,6 | 15,9 | 5,1 | 5,2 | 7,3 | 1,3 |
| 300 001 à 400 000 | 0,05 | 18,7 | 8,2 | 1,0 | 10,4 | 5,4 | 7,4 | 9,3 | 3,0 | 3,0 | 3,8 | 0,8 |
| 400 001 à 500 000 | 0,03 | 11,9 | 4,5 | 0,5 | 7,4 | 3,9 | 5,3 | 6,7 | 2,1 | 2,2 | 2,4 | 0,6 |
| 500 001 à 600 000 | 0,01 | 7,9 | 2,8 | 0,3 | 5,1 | 2,7 | 3,6 | 4,6 | 1,5 | 1,5 | 1,6 | 0,4 |
| 600 001 à 700 000 | 0,01 | 5,5 | 1,8 | 0,2 | 3,7 | 1,9 | 2,6 | 3,3 | 1,1 | 1,1 | 1,1 | 0,3 |
| 700 001 à 800 000 | 0,01 | 4,3 | 1,3 | 0,1 | 3,0 | 1,6 | 2,1 | 2,7 | 0,9 | 0,9 | 0,9 | 0,3 |
| 800 001 à 900 000 | 0,00 | 3,5 | 1,0 | 0,1 | 2,5 | 1,3 | 1,8 | 2,2 | 0,7 | 0,7 | 0,7 | 0,2 |
| 900 001 à 1 000 000 | 0,00 | 2,8 | 0,8 | 0,1 | 2,1 | 1,1 | 1,5 | 1,9 | 0,6 | 0,6 | 0,6 | 0,2 |
| 1 000 001 à 2 000 000 | 0,01 | 15,5 | 3,8 | 0,3 | 11,9 | 6,2 | 8,4 | 10,7 | 3,4 | 3,4 | 3,1 | 1,2 |
| 2 000 001 à 3 000 000 | 0,00 | 7,2 | 1,4 | 0,1 | 5,9 | 3,1 | 4,2 | 5,3 | 1,7 | 1,7 | 1,4 | 0,6 |
| 3 000 001 à 4 000 000 | 0,00 | 4,6 | 0,8 | 0,0 | 3,8 | 2,0 | 2,7 | 3,4 | 1,1 | 1,1 | 0,9 | 0,4 |
| 4 000 001 à 5 000 000 | 0,00 | 3,0 | 0,4 | 0,0 | 2,6 | 1,4 | 1,9 | 2,3 | 0,8 | 0,8 | 0,6 | 0,3 |
| 5 000 001 à 6 000 000 | 0,00 | 2,5 | 0,4 | 0,0 | 2,1 | 1,1 | 1,5 | 1,9 | 0,6 | 0,6 | 0,5 | 0,2 |
| 6 000 001 à 7 000 000 | 0,00 | 1,9 | 0,2 | 0,0 | 1,7 | 0,9 | 1,2 | 1,6 | 0,5 | 0,5 | 0,3 | 0,2 |
| 7 000 001 à 8 000 000 | 0,00 | 1,3 | 0,2 | 0,0 | 1,2 | 0,6 | 0,8 | 1,1 | 0,3 | 0,3 | 0,2 | 0,1 |
| 8 000 001 à 9 000 000 | 0,00 | 1,3 | 0,1 | 0,0 | 1,2 | 0,6 | 0,9 | 1,1 | 0,3 | 0,3 | 0,2 | 0,1 |
| Plus de 9 000 000 | 0,00 | 16,7 | 1,0 | 0,0 | 15,8 | 8,2 | 11,2 | 14,2 | 4,6 | 4,6 | 2,7 | 1,7 |
| **Total** | 41,6 | 1 375,1 | 930,5 | 392,8 | 191,7 | 99,8 | 99,8 | 99,8 | 91,9 | 113,9 | 91,7 | 12,3 |

**Deux défauts visibles dans ce tableau.**

- Sous 20 000 € de RFR (17,5 millions de foyers), le solde est nul : le modèle n'y place aucun indépendant, aucun loyer, aucun revenu financier. Or la DGFiP attribue aux foyers non imposés 21,8 Md€ de bénéfices et de loyers et 5,5 Md€ de revenus hors barème [E]. Le solde est nul parce que le RFR est diminué de charges que le calcul ignore (frais réels, pensions alimentaires versées, épargne retraite, déficits).
- Au total, les bénéfices et loyers obtenus par solde valent 91,9 Md€, pour 113,9 Md€ publiés [E].

La colonne « calés » corrige les deux : total porté à 113,9 Md€ ; part des foyers non imposés répartie comme leur RFR [H] ; le reste garde la forme du solde.

**Les revenus hors barème sont-ils retirés aux bons foyers ?** Seul repère publié : la répartition de l'impôt hors barème par dixième de RFR par part (DGFiP Statistiques n° 41, revenus 2024) [E]. Le modèle classe par RFR du foyer, pas par part : la comparaison est indicative.

| Part détenue par les foyers les plus aisés | 10 % | 1 % | 0,1 % |
|---|---:|---:|---:|
| Impôt hors barème, DGFiP | 92 % | 78 % | 55 % |
| Revenus hors barème, convention prorata | 81 % | 53 % | 30 % |
| convention mixte, sans calage (ancien central) | 91 % | 71 % | 41 % |
| convention haut | 100 % | 90 % | 52 % |
| mixte, calé sur les non-imposés (central) | 86 % | 68 % | 39 % |

## 2. Ce que ces choix changent au barème

Chaque ligne relance le modèle complet avec une seule modification. Le barème est recalé à chaque fois pour rendre ce qui est pris.

| Variante | Taux à 0 € | à 1 Smic | à 2 Smic | à 3,5 Smic | Écart inexpliqué (Md€) | Quotient conjugal | Quotient familial | Franchise | Effort net des retraités (€ par foyer) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Scénario central (base calée, concubins séparés) | 1,42 % | 15,42 % | 28,69 % | 36,31 % | 7,5 | 13,2 | 14,8 | -13,8 | 693 |
| Ancien scénario central (solde, tous les enfants aux couples) | 1,40 % | 15,40 % | 28,67 % | 36,29 % | 3,6 | 12,1 | 16,4 | -15,1 | 689 |
| Ancien, hors barème réparti au prorata | 1,45 % | 15,45 % | 28,71 % | 36,33 % | 7,1 | 11,8 | 16,0 | -14,9 | 702 |
| Ancien, hors barème logé en haut | 1,37 % | 15,37 % | 28,64 % | 36,26 % | 0,6 | 12,3 | 16,7 | -15,2 | 675 |
| Ancien, bénéfices et loyers calés seuls | 1,46 % | 15,46 % | 28,73 % | 36,35 % | 6,6 | 12,3 | 16,6 | -15,2 | 706 |
| Ancien, concubins séparés seuls | 1,36 % | 15,36 % | 28,63 % | 36,25 % | 4,6 | 13,0 | 14,6 | -13,6 | 677 |
| Central, hors barème logé en haut | 1,39 % | 15,39 % | 28,66 % | 36,28 % | 4,5 | 13,4 | 15,1 | -13,9 | 681 |
| Central, hors barème réparti au prorata | 1,45 % | 15,45 % | 28,72 % | 36,34 % | 10,8 | 12,9 | 14,5 | -13,6 | 705 |
| Salaires étrangers imposables en France (1AG) réintégrés, CSG comprise (majorant) | 1,43 % | 15,43 % | 28,70 % | 36,32 % | 10,1 | 13,4 | 15,0 | -13,9 | 694 |

**Lecture.** D'une variante à l'autre, tous les taux bougent ensemble de -0,06 à +0,04 point autour du scénario central. Un point vaut environ 13 Md€ : la bande représente moins de 1 Md€.

**Pourquoi le barème bouge si peu.** Le barème n'est pas réglé sur la recette observée, mais sur ce que le droit actuel rapporte *dans le modèle*, niches déduites. Quand une variante ajoute de l'assiette ou la déplace, l'impôt actuel simulé et le nouvel impôt simulé montent ou baissent ensemble.

**Ce qui bouge : l'écart inexpliqué**, de 0,6 à 10,8 Md€. C'est l'impôt que le droit actuel rapporterait dans le modèle au-delà de ce que la DGFiP constate, une fois toutes les niches connues retirées. Le modèle suppose que le nouvel impôt est surestimé du même montant [H]. Si cet écart venait au contraire d'avantages du droit actuel absents du modèle et que la réforme supprime, le nouvel impôt rapporterait ce montant en plus : la réforme serait une hausse d'impôt de cet ordre : le budget y gagne, le contribuable y perd. Le cas inverse (un nouvel impôt surestimé de plus que cet écart) n'est pas exclu, mais aucune variante ne l'indique.

## 3. Salaires de source étrangère : une exclusion trop large

Le modèle retire ensemble 33,0 Md€ de salaires étrangers, au motif qu'un crédit d'impôt annule l'impôt français. C'est vrai pour une partie seulement (brochure pratique de l'impôt sur le revenu 2025, p. 83-84 et 359 ; notice du formulaire 2047 ; totaux par case des déclarations, revenus 2024) [E] :

- **Cases 1AF à 1DF, 19,7 Md€.** Résidents dont le salaire étranger ouvre droit à un crédit d'impôt égal à l'impôt français : pas d'impôt français net, mais ce salaire relève le taux appliqué aux autres revenus du foyer. La même case reçoit les salaires français des non-résidents, soumis à une retenue à la source. Les deux ne sont pas séparés dans les totaux publiés.
- **Cases 1AG à 1DG, 13,3 Md€.** Salaires imposables en France au barème, notamment ceux des frontaliers (cantons suisses de l'accord frontalier, zones frontalières belge et allemande). Le modèle les exclut à tort.
- **CSG et CRDS.** Dues seulement si le salarié relève de l'assurance maladie française. La case correspondante (8TR) ne totalise que 0,16 Md€ : presque aucun de ces salaires ne paie la CSG [C, lecture des totaux].

Conséquence sur le chiffrage : réintégrer les 13,3 Md€ déplace le barème de +0,01 point (dernière ligne du tableau ci-dessus, qui leur applique à tort la CSG : c'est un majorant). Ce qui reste à décider est une règle, pas un chiffre : un frontalier paie aujourd'hui l'impôt au barème sans CSG ; un impôt fusionné lui ferait payer l'équivalent de la CSG, sauf régime particulier.

## 4. Dividendes imposés au barème sur option

2 540 106 foyers ont coché la case 2OP pour les revenus de 2024 (881 000 en 2018) [E, totaux par case]. Le montant des revenus et de l'impôt concernés n'est publié nulle part [recherche infructueuse]. Dans le modèle, tous les revenus financiers sont retirés de l'assiette, option ou non. L'impôt au barème payé par les optants reste dans l'impôt observé : il réduit d'autant l'écart inexpliqué affiché, sans toucher au barème. La question ouverte est là aussi une règle : que devient l'option quand le barème actuel disparaît.

## 5. Familles

Dans l'ancien scénario central, 87 % des couples d'actifs ont des enfants, parce que tous les enfants hors parents isolés leur sont attribués. Or 57 % des foyers mariés ou pacsés n'ont personne à charge (DGFiP Analyses n° 8, janvier 2025, revenus 2022) [E]. La variante « concubins » cale la part des couples avec enfants sur ce chiffre et donne les enfants restants à des déclarants seuls sans la case T [H] ; elle est désormais dans le scénario central. Seule, elle déplace le barème de −0,04 point. Le quotient familial tombe de 16,4 à 14,8 Md€ et la franchise de 15,1 à 13,8 Md€. Les résultats par type de famille (gains et pertes des couples avec un, deux ou trois enfants) restent fragiles à ce niveau de détail ; les totaux le sont moins.

