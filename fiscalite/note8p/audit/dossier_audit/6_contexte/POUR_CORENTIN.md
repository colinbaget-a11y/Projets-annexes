# Pour Corentin : méthode de vérification, conventions, effets non chiffrés, chiffres sans source

État au 16 décembre 2026, mis à jour les 17 et 18 décembre (sections 0 bis et 0 ter, chiffres clés). Le document accompagne la note
`note.tex` et le dossier
`audit/calculs_complets/`. Il sert à trois choses : vérifier qu'on a les bonnes formules et les bonnes assiettes,
savoir ce que le chiffrage laisse de côté (dans les deux sens), et repérer les chiffres dont on n'a pas retrouvé l'origine.
Si tu sais d'où vient l'un d'eux, c'est le moment de le dire.

## 0. Ce qui a changé dans le scénario central

| Mesure | Avant | Maintenant |
|---|---|---|
| Taxe nationale sur le sol | recette visée 15 Md€ (taux ≈ 0,25 %) | taux de 0,5 % de la valeur vénale du sol, hors constructions |
| Droits de mutation (DMTO) immobiliers | divisés par deux | supprimés |
| Calendrier | trois marches 2028-2030 | inchangé (calendrier A), avec deux variantes sur 10 et 20 ans (B, C) |
| PFU | ramené à 30 % | inchangé : 30 % reste le scénario central ; 25 % est une variante chiffrée |
| Déduction immédiate à 100 % | chiffrée telle quelle | chiffrage gardé ; une version cohérente est ajoutée (§ 3.3 de la note) |

Les autres pièces restent : taxe foncière communale à deux taux (sol 4 fois plus taxé que le bâti, recette inchangée),
déductibilité de la taxe sur le sol (IS, revenus fonciers), report de paiement pour les propriétaires modestes.
Les recettes en plus ne financent aucune mesure nouvelle : elles forment une marge de sécurité.

## 0 bis. Décisions du 17 décembre

| Point | Décision | Effet |
|---|---|---|
| Coût de la suppression des DMTO | moyenne 2016-2025 des droits en % du PIB (0,665 %) au lieu des ventes de 2025 (0,571 %) | 18,8 au lieu de 16,1 ; un point de droits = 3,2. Sur 2000-2025 corrigé des taux : 16,7 |
| Fin du taux réduit d'IS | 2,8 Md€ « actuellement » (rapporteur général AN, CR n° 21 du 18/10/2024, chiffre oral) = 4,9 % de l'IS net 2024, appliqué à 2025 | 2,82 encaissé au lieu de 1,97 |
| Déficits imputés | 35 Md€ par an | revalorisation 1,24 au lieu de 1,13 |
| Part de l'investissement faite par des sociétés imposables | 75 % gardé, entre Cohen-Cummins (≈ 50 %, États-Unis 2002-2003) et DGE Théma n° 40 (83 % en nombre) | à 100 %, solde 2031 de +3,1 (après le 18/12) |
| Écart inexpliqué de l'IR (10,1 après réintégration des salaires étrangers) | retiré en totalité de la recette à tenir, imputé aux foyers | **annulé le 18/12** (voir 0 ter) |
| Salaires étrangers imposables au barème (13,3) | réintégrés dans l'assiette | — |
| Option 2OP | subsiste, imposée au nouveau barème | non chiffrable |
| Niches | coûts du PLF 2026, fuite de 10 % sur l'emploi à domicile | −0,7 |
| Terrains non bâtis | gardés ; exclusion en variante | variante : solde ≈ +6,8 en 2032 (après le 18/12) |
| PFU | coût 1,2 gardé | — |

## 0 ter. Décisions du 18 décembre

| Point | Décision | Effet |
|---|---|---|
| Écart inexpliqué de l'IR (10,14) | traité comme une erreur du modèle, qui touche autant l'ancien impôt que le nouveau : réintégré dans la recette à tenir (logique du 16/12) | recette à tenir 239,6 ; premier taux 1,29 % (au lieu de 0,66 %), cohérent avec le contre-calcul de l'audit (1,0-1,5 %) |
| Titres-restaurant, transport, chèques-vacances ; apprentis | supprimés, dans le bloc IR (le barème baisse d'autant) | 0,88 + 0,53 = 1,41 (PLF 2026) |
| Heures supplémentaires : cotisations salariales | exonération supprimée ; dans le solde | 2,351 (CCSS oct. 2026) × 0,8 = +1,88 ; part patronale non retenue |
| Crédit d'impôt recherche | supprimé en entier : deux tiers comptés en partie III (+5,2), dernier tiers ici, compté à partir de 2032 | 2,6 × 0,8 = +2,08 |
| Niches outre-mer de l'IS | supprimées ; moitié en 2028 | +0,65 (210325, 320136, 210322) |
| Livrets réglementés et épargne logement | au PFU, hors LEP (gardé, comme le PEA), par cinquièmes de 2028 à 2032 | +1,04 en 2032 (VM PLF 2027, prévision 2027) |
| Assurance-vie | au PFU, par cinquièmes de 2028 à 2032 | +0,58 en 2032 (VM, réalisé 2025, « ordre de grandeur ») |
| Micro-régimes, LMNP | à supprimer, mais aucun coût officiel trouvé | non comptés |
| Boîte à brevets, Pinel, invalidité, PEA, terres agricoles, tonnage | gardés | — |

> **Document à lire en premier : `fiches/fiches.pdf`, « Le chiffrage en cinq pages ».** Une page pour l'ensemble, puis une
> page par réforme (revenu, foncier, sociétés, épargne) : ce qui change, le calcul, le résultat, ce qui peut le faire
> bouger. Chaque chiffre y est recalculé par `fiches/verif_fiches.py`. Solde : +9,1 Md€ en 2032, +13,2 à terme.

> **Remplacé le 18/12 au soir.** Le barème à six points ci-dessous et la cascade du modèle de foyers ne sont plus
> ceux de la note. Barème retenu : taux marginal m(y) = 8 % + 40 % / (1 + (51 490 / y)²), impôt individuel, abattement de
> 5 060 € par enfant à la place des deux quotients, calcul direct sans simulation des ménages. Tout est expliqué pas à pas
> dans `fiches/fiches.pdf` (fiche 1) et dans l'annexe B ; script : `ir_simple/ir_lisse_final.py` et `note_report.py`.
> Smic seul : 1 800 € d'impôt (9,4 %) contre 2 061 € (10,7 %).

Ancien barème : 1,29 / 15,29 / 22,29 / 28,56 / 36,18 / 48 % aux points 0 / 19 176 / 28 765 / 38 353 / 67 118 / 163 425 €.
Smic seul : 1 515 € d'impôt (7,9 %) contre 2 061 € (10,7 %). Détail : `audit/niches_supplementaires_1812.md`.

Chiffres clés (Md€ de 2025) :

- Taxe sur le sol : T = S·r·t/(r+t), avec S = 6 656 Md€, r = 3 %, t = 0,5 %. On obtient T = 28,5. La valeur du sol passe à
  S' = S·r/(r+t) = 5 705 Md€, soit −14,3 %. Sans capitalisation, on aurait 33,3.
- Net foncier en régime permanent : 28,5 − 18,8 (DMTO) − 2,4 (déductibilité) = 7,3. En 2040, le net est de 6,8, car le
  stock de reports de paiement se constitue encore (−0,5).
- Solde de l'ensemble de la réforme (calendrier A) : +9,1 en 2032 et +13,3 à terme (+2,8 et +6,9 avant le 18/12). Avec B
  et C, plus aucun déficit après 2027 : au plus bas +1,8 et +0,5 en 2031 ; +6,1 et +4,4 en 2032
  (`sorties/foncier6.json`, `tableaux/tab9.tex`).

## 1. Méthode générale : s'assurer qu'on a les bonnes formules et les bonnes assiettes

La même suite de contrôles vaut pour chaque impôt. Aucun n'exige de modèle compliqué.

1. **Partir de la recette observée, avec sa source exacte.** Il faut connaître l'année, le champ (État, collectivités,
   sécurité sociale), et savoir si c'est une recette encaissée ou des droits constatés. Deux sources qui ne donnent pas le
   même montant signalent un problème de champ, à résoudre avant tout calcul. Exemple non résolu : DMTO 2025 = 16,703
   (OFGL) contre 17,658 (Insee).
2. **Écrire la formule recette = taux × assiette, et reconstituer la recette actuelle avec l'assiette qu'on va utiliser.**
   Si on ne retombe pas sur la recette observée, l'assiette ou le taux sont faux. L'écart doit alors être nommé et montré,
   jamais absorbé en silence. Pour l'IR, l'écart inexpliqué (10,1 Md€) est affiché, et traité comme une erreur du modèle (décision du 18/12). Pour les DMTO,
   18,8 Md€ au taux permanent de 5,807 % donne 3,2 Md€ par point.
3. **Appliquer la réforme à cette même assiette (chiffrage statique).** On ajoute ensuite seulement les effets sur
   l'assiette qui sont arithmétiques. La capitalisation de la taxe sur le sol en est un : le loyer foncier rS ne change
   pas, il est actualisé à r + t au lieu de r. On n'ajoute une réaction de comportement que si elle est observée : le
   rendement du PFU, 1,2 Md€, est celui prévu pour la hausse de 2026 (CCSS, octobre 2026 ; prévision, pas constat).
4. **Lister les interactions entre impôts.** La même assiette sert-elle à deux impôts ? Une mesure en réduit-elle une
   autre ? Exemples dans la note :
   - la taxe sur le sol est déductible de l'IS et des revenus fonciers (−2,4) ;
   - la déduction immédiate interagit avec le plafonnement des charges financières (CGI art. 212 bis) ;
   - la baisse de la valeur du sol réduit l'IFI et les droits de succession (non chiffré, voir § 3).
5. **Contrôles d'ordre de grandeur :**
   - points de PIB (le solde à terme ≈ 0,3 point) ;
   - euros par logement ou par habitant (taxe sur le sol ≈ 550 € par logement en moyenne ; taxe foncière ≈ 630 €/hab
     en France contre 174 € dans le Bade-Wurtemberg) ;
   - un cas-type refait à la main (terrain de 200 000 € → 1 000 €/an de taxe nationale).
6. **Vérifier les identités qui doivent tenir par construction :**
   - le nouvel IR est neutre : toute erreur sur l'IR change les taux du barème, jamais le solde ;
   - la taxe communale garde la même recette ;
   - les lignes du tableau 3 s'additionnent au net foncier (le script `tableaux_v7.py` le vérifie par un `assert`).

Où cela en est pour chaque impôt :

| Impôt | Assiette retenue et source | Formule | Contrôle de calage | Point le plus fragile |
|---|---|---|---|---|
| Nouvel IR | Totaux de la 2042, revenus 2024 ; CSG reconstituée | barème individuel ; recette à tenir 239,6 | neutre par construction | écart inexpliqué de 10,1, traité comme erreur du modèle ; abattement de 1,75 % peut-être compté deux fois (F_SAL × ACT) ; COUPLES = 13,05 M sans source |
| Taxe sur le sol | Insee, comptes de patrimoine fin 2025, terrains bâtis et non bâtis des secteurs S11, S12, S14, S15 : 6 656 Md€ | T = S·r·t/(r+t) | baisse de valeur de 14,3 % = t/(r+t) ; IPP n° 71 retrouve le même ordre de grandeur | S (±10 % → ±2,9) ; r (2,5 % → −0,8 ; 4 % → +1,1) |
| DMTO | « CSL 2025 », ramené au taux permanent : 16,15, porté à la moyenne de cycle 2016-2025 : 18,8 | taux × valeur des ventes × (moyenne en % du PIB / 2025) | OFGL 16,70, Insee 17,66 | choix de la période (16,7 sur 2000-2025 corrigé des taux) |
| Taxe foncière communale | DGFiP n° 46 : 43,1 Md€ hors taxes annexes ; 44,2 au tableau 1 (Insee) | taux sol = 4 × taux bâti | recette inchangée | K = 4 est un choix ; TAU0_NU = 0,08 % sans source |
| IS | investissement des SNF 84 Md€ (Insee 8.212) ; bénéfice fiscal 256,8 Md€ | taux × (amortissement accéléré − plan) × part imposable | 1 point de taux ≈ 2,6 Md€ | part de l'investissement faite par des sociétés imposables (75 %, non mesurée) ; âge des déficits (4 ans) |
| PFU | 79,6 Md€ de revenus (totaux 2042) | 1,2 prévu (CCSS) ; 25 % : taux × assiette, puis élasticité 0,77 | 82 × 12,8 % = 10,5 contre 8,4 d'IR hors barème (DGFiP n° 53) | l'assiette est peut-être surestimée (la case 2DC compte peut-être aussi les foyers à l'option barème) |

## 2. Conventions : à dire explicitement

- **Montants** en Md€ de 2025 (croissance nominale de 3 % retirée), en année d'encaissement. « À terme » désigne 2040 ;
  les calendriers sont prolongés jusqu'en 2050.
- **Référence = droit actuel supposé inchangé.** Cela vaut aussi pour la CRDS : on fait comme si on restait au régime
  d'aujourd'hui, inchangé. Elle est comptée comme maintenue au-delà de 2033, même si la CADES doit s'éteindre cette
  année-là. Il est évident qu'à politique constante elle finirait par être remplacée par autre chose. Ce n'est pas l'objet
  : on ne modélise pas l'extinction de la CADES, c'est voulu. Selon la contre-expertise, sortir la CRDS de la référence
  changerait la recette à tenir d'environ 7,7 Md€ (non revérifié). Cela modifierait les taux du barème, pas le solde. La
  phrase figure dans la note (§ 2).
- **Hausse temporaire des DMTO** autorisée jusqu'en 2028 : non comptée. Le coût de la suppression est calculé au taux
  permanent, puis porté à la moyenne de cycle (18,8 ; 16,1 aux ventes de 2025).
- **Report de paiement** : intérêt égal à la croissance nominale, donc facteur 1 en € de 2025. Le stock de reports se
  constitue pendant une quinzaine d'années, ce qui explique l'écart entre 9,5 (2040) et 10,0 (régime permanent).
- **Calendrier A (trois marches 2028-2030)** : c'est une convention de chiffrage qui montre l'architecture cible. Ce n'est
  pas une recommandation de rythme. La note dit qu'une transition sur 10 à 20 ans pourrait être préférable.
- **Capitalisation progressive (B et C)** : on applique une règle de trois, recette de l'année = taux de l'année × valeur
  finale du sol. Avec des marchés qui anticipent les hausses futures, cela sous-estime la recette de 0,1 à 0,2 Md€ au plus
  (écart de 2 à 4 %). Avec des marchés myopes, la sous-estimation atteint environ 1 Md€. La règle de trois est donc une
  borne basse (`foncier6_calendriers.py`, section 3).

## 3. Effets d'assiette non chiffrés, dans les deux sens

Le chiffrage les laisse de côté exprès. On ne fait pas de plans sur la comète en dynamique, mais il faut les avoir en tête.
La note les résume dans un paragraphe (§ 2, « Plusieurs effets d'assiette ne sont pas chiffrés, dans les deux sens »).

| Effet | Sens | Ordre de grandeur, si on en a un |
|---|---|---|
| La suppression des DMTO se reporte sur les prix : la valeur du sol baisse moins, et la taxe à 0,5 % rapporte plus | + | +1,2 (moitié reportée) à +2,3 (report intégral) |
| La déductibilité se capitalise elle aussi dans les prix | + | +0,3 |
| Plus de ventes sans DMTO : plus de plus-values imposées, plus de TVA sur le neuf, meilleure mobilité | + | non chiffré. Pendant les transitions B et C, les DMTO restants profitent aussi du surcroît de ventes |
| La déduction immédiate accroît l'investissement, donc les bénéfices imposables futurs | + | non chiffré |
| La baisse des taux marginaux de l'IR accroît l'activité | + | 1 à 5 Md€ selon les élasticités (hors solde) |
| Les baisses de cotisations de la partie III élargissent l'assiette du nouvel IR | + | non chiffré ici |
| La baisse de valeur du sol (−14 %, environ 950 Md€) réduit l'IFI et les droits de succession et de donation | − | non chiffré. L'IFI rapporte de l'ordre de 2 Md€, une partie seulement porte sur le sol |
| Les contribuables privés d'une niche réduisent la dépense qu'elle aidait | − | en partie pris en compte par les coefficients de retenue des niches |
| Des baisses de droits annoncées pour chaque année incitent à attendre (B et C surtout) | − | seul le décalage de décembre à janvier est retenu (2027 : −0,9 en A, −0,3 en B, −0,1 en C) |
| Taxe communale à deux taux, à recette constante | 0 | aucun effet agrégé sur la valeur du sol ; elle redistribue entre biens |

Pour mémoire, une donnée de l'ancien scénario a changé de sens. Diviser les DMTO par deux faisait gagner un peu de
recette grâce aux ventes en plus, ce qu'on ne chiffrait pas. Avec la suppression intégrale, cet effet disparaît, puisqu'il
ne reste plus de droits à percevoir. Il ne joue plus que pendant les transitions B et C.

## 4. Chiffres dont on n'a pas trouvé l'origine

L'inventaire complet est dans `audit/calculs_complets/5_chiffres_sans_source.md` (161 lignes, classées S / I / H / E).

**Attention : cet inventaire a été fait sur l'ancien scénario**, avec la taxe à 15 Md€ et la moitié des DMTO. Ses
« effets sur le solde » se transposent ainsi :

- tous les effets liés aux DMTO (normalisation de 2025, écart OFGL/Insee de 0,955, D_AUT_FR, σ) **doublent** ;
- les effets de la déductibilité sont multipliés par **1,9** (2,40 au lieu de 1,26) ;
- ceux du report de paiement par environ 1,9 aussi ;
- les effets sur l'IR, l'IS et le PFU sont inchangés ;
- les soldes de référence (+0,243 et +4,842) sont remplacés par +4,7 et +8,9.

Les plus importants, pour lesquels je n'ai **pas** trouvé la source :

1. **Normalisation des DMTO** : les valeurs de la série « CSL 2025 » (droits sur les logements 2021-2025 : 16,418 /
   16,818 / 13,002 / 11,239 / 13,568). Depuis le 17/12, 2025 n'est plus pris comme niveau normal : le coût est la moyenne
   2016-2025 en % du PIB (Insee, tableau 3.217), 18,8. C'est toujours le premier risque sur le solde foncier, mais dans
   l'autre sens : la décennie retenue est la plus haute de la série.
2. **Écart de 0,955 Md€ entre OFGL (16,703) et Insee (17,658)** pour les DMTO 2025 : inexpliqué.
3. **Part de l'investissement faite par des sociétés imposables : 75 %**, hypothèse non mesurée directement, encadrée par
   Cohen-Cummins (≈ 50 %) et la DGE (83 % en nombre). ±10 % → ±0,5 en 2032.
4. **Âge moyen des déficits imputés : 4 ans** (hypothèse). La mesure de revalorisation coûte 1,24 par an (35 Md€).
5. **Taux réduit d'IS** : remplacé le 17/12 par le 2,8 Md€ du rapporteur général de l'AN (CR n° 21, 18/10/2024), chiffre
   oral sans millésime ni source citée.
6. **Taux de déduction de la taxe sur le sol** : DED_IS 0,20 (25 % × « environ 80 % de sociétés bénéficiaires ») et
   DED_BAIL 0,25 (40 % × « environ 60 % de bailleurs au réel »). Les deux parts ne sont pas sourcées. ±10 % → ∓0,24.
7. **Logiciels acquis : 40 %** de la FBCF en logiciels des SNF (hypothèse).
8. **Déficits imputés : 32 Md€ par an.** Le code dit « 25 Md€ en 2007-2010, portés à 32 » sans montrer le calcul.
   - *Vérifié cette fois* : DGFiP, Statistiques n° 51 (septembre 2026) donne « près de 35 Md€ » imputés en 2025 (et en
     2024).
   - Décision du 17/12 : 35 retenu dans la chaîne ; la mesure coûte 1,24.
9. **PFU à 30 %, 1,2 Md€.** Le code cite le « Sénat, rapport n° 205 ». Or ce rapport donne 1,5 attendu au vote ; le 1,2
   est la prévision révisée pour 2026 (CCSS, octobre 2026, colonne « 2026 (p) » ; Sénat, PLFSS 2027). Ce n'est pas un constat.
10. **Écart inexpliqué de l'IR : 7,517 Md€.** C'est un résidu calculé : il pèse sur le barème (au plus 0,57 point), pas
    sur le solde.
11. **COUPLES = 13,05 M** (lissage du barème) : aucune source, alors que le nombre d'enfants (18,0 M) est détaillé juste à
    côté.
12. **Répartition des familles par nombre d'enfants** (43,5 / 38,6 / 13,1 / 4,8 %) : aucune source.
13. **TAU0_NU = 0,08 %** (taux actuel de taxe foncière sur les terrains nus) : aucune source.
14. **Élasticité de 0,77** du PFU (« Lefebvre, Lehmann et Sicsic ») : citée sans année ni tableau.
15. **Écart de 0,24 Md€ sur l'effort des retraités.** La note écrit 9,7 Md€ et 690 € par foyer, ce qui correspond aux
    moyennes de `ircsg4` (693 € × 14,06 M). L'inventaire reconstitue 9,46 et 673 € : écart non expliqué.

Incohérences internes repérées, non corrigées dans la chaîne :

- l'abattement de 1,75 % est peut-être compté deux fois dans la CSG reconstituée (F_SAL = 1,20 l'inclut déjà, puis
  ACT = 0,9825 est appliqué) : +2,0 Md€ sur la recette à tenir, soit ≈ +0,15 point de barème, solde inchangé ;
- Antoine et Béatrice (§ 4) : recalculés le 18/12 sur le nouveau barème, 46 677 / 58 061 € (note : 46 700 / 58 100) ;
- la franchise apparaît à 14 Md€ à un endroit et à 16,5 Md€ à un autre. Ce sont sans doute deux définitions (coût brut et
  gain à recette constante) ; une phrase devrait le dire ;
- au tableau 1, la ligne foncière met côte à côte les DMTO 2025 de l'Insee (17,7) et la référence de chiffrage (18,8, moyenne de cycle). La
  note du tableau l'explique, mais la colonne « après réforme » n'additionne pas les mêmes choses que la colonne « solde » ;
- le gain d'efficacité est de 2,4 (1,0-5,2) depuis le 18/12 ; `sorties/ircsg4.md` est à vérifier contre le JSON.

## 5. Ce qui a été vérifié sur sources cette fois, et ce qui ne l'a pas été

Vérifié :

- **Bade-Wurtemberg** :
  - assiette = surface × Bodenrichtwert, valeurs au 1.1.2022, appliquées depuis 2025 ; constructions exclues ;
  - Steuermesszahl de 1,30 ‰, réduite de 30 % pour le logement (0,91 ‰) ;
  - Hebesätze 2025 : Stuttgart 160 %, Heidelberg 185 %, Fribourg 235 %, Karlsruhe 270 %, Mannheim 365 % ;
  - taux effectifs sur le sol, logement : 0,15 % à 0,33 %. Hors logement : 0,21 % à 0,48 % ;
  - Grundsteuer B 2024 : 1 954,7 M€, soit 173,89 €/hab. ;
  - le BFH a validé la loi le 20 mai 2026 (II R 26/24 et 27/24). Deux recours sont pendants devant la Cour
    constitutionnelle fédérale (1 BvR 1977/26 et 2005/26) ;
  - à Fribourg : maisons +61,6 %, appartements en copropriété −13,7 %, commerces −39,7 %, terrains nus +315,8 %.
  - Notes de recherche complètes : `audit/recherche_bade_wurtemberg.md`.
- **HCSF** : décision D-HCSF-2021-7, contraignante depuis le 1er janvier 2022. Taux d'effort de 35 % au plus, durée de
  25 ans au plus, 20 % de flexibilité.
- **ACPR** (Analyses et synthèses n° 183, Financement de l'habitat 2025) : crédits à taux fixe ≈ 99,6 % de la production
  2025.
- **DGFiP, Statistiques n° 51** : près de 35 Md€ de déficits imputés en 2025.
- **CGI art. 212 bis (BOFiP)** : charges financières nettes déductibles dans la limite de max(3 M€ ; 30 % de l'EBITDA
  fiscal). Un amortissement exceptionnel comptable ne réduit pas ce plafond ; une déduction extra-comptable le réduit.

Pas trouvé :

- la recette 2025 effective de la Grundsteuer dans le Bade-Wurtemberg ;
- le taux moyen (Hebesatz) du Land ;
- les anciens taux de Mannheim et de Heidelberg ;
- la source du « Karlsruhe +76 / −20 / −40 % » de l'ancienne version (retiré au profit de Fribourg, documenté).

Australie (paragraphe « Les deux expériences étrangères les plus proches… » de la note, § 3.2) :

- **Lu directement, NHFIC (*Stamp duty reform: benefits and challenges*, juillet 2021)** :
  - l'ACT vise la fin des droits en 2032 ;
  - les propriétaires qui avaient payé les droits avant la réforme paient la nouvelle taxe sans crédit ;
  - la taxe annuelle (*municipal rates*) a crû de 14,6 % par an sur les 7 premières années, contre 5,6 % avant ;
  - le taux effectif des droits n'a baissé que de 0,4 point depuis 2013, la hausse des prix compensant la baisse des
    barèmes.
- **Lu directement, Victoria** :
  - *Commercial and Industrial Property Tax Reform Act 2024* (n° 16/2024), fiches du DTF et du SRO ;
  - bascule bien par bien à la première vente après le 1/7/2024, avec un dernier droit, étalable par un prêt public sur
    10 ans ;
  - taxe de 1 % de la valeur du terrain due 10 ans après, en plus de la *land tax* ;
  - logement et agriculture exclus.
- **Connu seulement par des extraits de moteur de recherche ou par la presse** : les sites `*.act.gov.au` renvoient une
  erreur 403 depuis l'environnement.
  - Le budget ACT du 5/6/2012 (suppression en 20 ans) ;
  - le ralentissement des hausses (Covid, coût de la vie) ;
  - la revue Pegasus de 2026, qui juge l'échéance 2032-33 « extremely unlikely ».
  - **À relire à la main avant publication.**
- **Pas lus** : l'évaluation ANU-TTPI/NATSEM de 2020 (domaine inaccessible) et le détail des amendements victoriens de 2025.
- Notes complètes (URL, niveau de fiabilité de chaque fait) : `audit/recherche_australie.md`.

## 6. Où trouver les calculs

| Sujet | Script | Sortie |
|---|---|---|
| Vérification 28,5 / 10, sensibilité, capitalisation progressive, dévalorisation, calendriers, financement | `calculs/foncier6_calendriers.py` | `sorties/foncier6.json`, `.md` ; tableaux 7 et 9 ; figures g18 à g21 |
| Trajectoires foncières, cas-types, exemple g6 | `calculs/foncier3_calculs.py` | `sorties/foncier3.json` |
| Bouclage annuel 2027-2050, calendriers A, B, C | `calculs/bouclage4.py` | `sorties/bouclage4.json`, `.txt` |
| Déduction immédiate, version cohérente à 100 % | `calculs/is6_version_coherente.py`, `is6_figure_g7.py` | `sorties/is5.json` ; figure g7 |
| Tableaux 1, 3, 6, 8 | `calculs/tableaux_v7.py` | `tableaux/` |
| Paramètres du scénario central | `parametres.json` (`foncier.taux_sol_national`, `part_dmto_supprimee`, `calendriers`) | — |

Lancer `python3 calculs/foncier6_calendriers.py` régénère tout le volet foncier. Le script importe `foncier_calculs`, qui
réécrit `sorties/foncier.json` avec du bruit d'arrondi : faire ensuite
`git checkout sorties/foncier.json sorties/foncier.md`.
