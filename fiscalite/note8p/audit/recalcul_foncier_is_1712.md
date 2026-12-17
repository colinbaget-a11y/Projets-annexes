# Recalcul foncier et IS après les décisions de l'auteur du 17/12/2026

Trois décisions appliquées : droits de mutation en moyenne de cycle, taux réduit d'IS recalé sur un coût officiel récent, déficits imputés portés à 35 Md€. Rien d'autre n'a changé (taxe de 0,5 %, S, r, calendriers, déductibilité, report, part imposable, déduction de 50 %, PFU). Montants en Md€ de 2025. `bouclage4.py`, `tableaux_v7.py` et les programmes de l'IR n'ont pas été relancés ; ni commit ni push.

## 1. Fichiers modifiés et programmes relancés

| Fichier | Modification |
|---|---|
| `parametres.json` | trois ajouts : `foncier.dmto_cycle` (période 2016-2025), `is_taux_reduit`, `deficits_imputes_par_an_Md` = 35 (+ notes datées). Les clés de l'autre agent (`ir_decisions_1712`) sont conservées. |
| `calculs/donnees_dmto_pib.csv` (nouveau) | droits de mutation des collectivités (Insee, tableau 3.217) et PIB, 1995-2025 |
| `calculs/dmto_cycle.py` (nouveau) | calcule le coefficient « moyenne de cycle / ventes de 2025 » ; vaut 1 si la clé `foncier.dmto_cycle` est absente |
| `calculs/foncier3_calculs.py` | `D_FR`, `D_LOG_FR`, `DEMI` multipliés par le coefficient ; nouvelles clés `dmto_ventes_2025` et `dmto_cycle` dans `foncier3.json` |
| `calculs/foncier5_variantes.py`, `foncier6_calendriers.py` | même coefficient sur `D_FR` (et `D_LOG`) ; libellés |
| `calculs/foncier4_calculs.py` | ajoute `cout_ventes_2025` (16,15) à côté des variantes 2022 et 2023-2024 |
| `calculs/is3_reforme.py` | `TR_PRUD` lu dans `parametres.json` → `is_taux_reduit` ; ancien calcul gardé dans `is3.json` → `taux_reduit.ancien_prudent_2027_cout_2019` |
| `calculs/is4_reforme.py`, `is5_variantes.py` | libellés seulement (texte « 2019 actualisé », « 32 Md€ ») |
| `calculs/pal_pertes.py` | déficits imputés lus dans `parametres.json` (35) ; grille 25/32/40 gardée, ligne `C35_a4` ajoutée |

`foncier_calculs.py` et `../is/simulation_is.py` ne sont pas modifiés. `sorties/foncier.json` et `foncier.md` ont été rétablis par `git checkout` (ils ne devaient pas changer).

Relancés, dans l'ordre : `foncier3_calculs`, `foncier4_calculs`, `foncier5_variantes`, `is3_reforme`, `is5_variantes` (qui relance `is4_reforme`), `is6_version_coherente`, `foncier6_calendriers`. Sorties à jour : `foncier3.json`, `foncier4.json`, `foncier5.json/.md`, `foncier6.json/.md`, `is3.json`, `is4.json`, `is5.json/.md`, journaux. `is6.json` est inchangé (il ne dépend que de la déduction).

Trois écarts à la consigne, à connaître :

- **`pal.json`** : seule la partie `pertes.national` a été réécrite (par `pal_pertes.national()`). Relancer `pal_calculs.py` en entier change aussi la section « maires », restée à l'ancien scénario foncier (taxe nationale de 0,158 % au lieu de 0,5 %), et la figure `gpal_revenus_irreguliers`. Je l'ai constaté puis annulé.
- **`foncier6_calendriers.py` lit `bouclage4.json`**, pas encore relancé. Sa partie `financabilite`, `tableaux/tab7.tex` et `figures/g21_solde_calendriers` portent donc les anciens soldes. J'ai rétabli `tab7.tex` et `g21` par `git checkout` ; `foncier6.json` → `financabilite` reste à l'ancien solde. **Il faut relancer `foncier6_calendriers.py` après `bouclage4.py`.** Les figures `g18`, `g19`, `g20` ont été régénérées (g19 change : droits capitalisés).
- Les programmes d'annexe (`foncier4_annexe.py`, `annexe_bouclage4.py`) n'ont pas été lancés, puisqu'ils écrivent dans `annexes/`.

## 2. Droits de mutation : série en % du PIB

Source de la série : Insee, comptes nationaux 2025, tableau 3.217, ligne « dont DMTO en ressources des collectivités locales » (fichier `t_3217_fr.xlsx` téléchargé et lu le 17/12/2026). PIB en valeur : `../donnees/pib_france_cp_meur.json` (Eurostat, 2025 = 2 991,1 comme l'Insee). Je n'ai rien trouvé de plus long dans le dépôt ; le classeur de l'IGEDD (cgedd.fr) est inaccessible d'ici.

| Année | Droits (Md€) | PIB (Md€) | % du PIB | | Année | Droits | PIB | % du PIB |
|---|---|---|---|---|---|---|---|---|
| 1995 | 3,99 | 1 220 | 0,327 | | 2011 | 11,12 | 2 062 | 0,539 |
| 1996 | 3,71 | 1 260 | 0,294 | | 2012 | 10,70 | 2 088 | 0,513 |
| 1997 | 4,53 | 1 279 | 0,354 | | 2013 | 9,78 | 2 120 | 0,461 |
| 1998 | 5,32 | 1 338 | 0,398 | | 2014 | 10,41 | 2 154 | 0,483 |
| 1999 | 5,31 | 1 395 | 0,380 | | 2015 | 11,92 | 2 201 | 0,542 |
| 2000 | 5,35 | 1 474 | 0,363 | | 2016 | 12,87 | 2 232 | 0,577 |
| 2001 | 5,37 | 1 530 | 0,351 | | 2017 | 14,90 | 2 292 | 0,650 |
| 2002 | 5,89 | 1 578 | 0,373 | | 2018 | 15,72 | 2 355 | 0,667 |
| 2003 | 6,48 | 1 622 | 0,399 | | 2019 | 17,29 | 2 432 | 0,711 |
| 2004 | 7,54 | 1 696 | 0,444 | | 2020 | 16,91 | 2 318 | 0,729 |
| 2005 | 8,60 | 1 762 | 0,488 | | 2021 | 21,01 | 2 508 | 0,838 |
| 2006 | 9,87 | 1 846 | 0,535 | | 2022 | 21,61 | 2 654 | 0,814 |
| 2007 | 10,48 | 1 938 | 0,541 | | 2023 | 16,85 | 2 834 | 0,594 |
| 2008 | 9,80 | 1 990 | 0,492 | | 2024 | 14,74 | 2 935 | 0,502 |
| 2009 | 7,32 | 1 936 | 0,378 | | 2025 | 17,66 | 2 991 | 0,590 (0,571 au taux permanent) |
| 2010 | 9,73 | 1 996 | 0,488 | | | | | |

Méthode (`calculs/dmto_cycle.py`) : moyenne des ratios sur la période, l'année 2025 étant ramenée au taux permanent par `RAP_PERM` = 0,9669 ; coût = 16,15 × moyenne / 0,571. Cela revient à appliquer la moyenne au PIB de 2025 en gardant le périmètre du chiffrage actuel (OFGL, 16,70 perçus en 2025 contre 17,66 pour l'Insee).

| Période | Moyenne (% du PIB) | Coefficient | Coût de la suppression | Remarque |
|---|---|---|---|---|
| Ventes de 2025 (ancien central, variante) | 0,571 | 1,000 | 16,15 | `foncier3.json` → `dmto_ventes_2025` |
| **2016-2025 (retenu)** | **0,665** | **1,166** | **18,82** | plus longue période à taux légal homogène |
| 2015-2025 | 0,654 | 1,146 | 18,51 | 2015 sous-estimée : Paris et la Mayenne encore à 3,80 % |
| 2021-2025 | 0,664 | 1,163 | 18,78 | |
| 2000-2025, sans correction de taux | 0,540 | 0,946 | 15,28 | taux légaux plus bas avant 2014 : non comparable |
| 2000-2025, corrigée des taux (indicatif) | 0,589 | 1,032 | 16,67 | voir ci-dessous |
| 1995-2025, sans correction | 0,510 | 0,893 | 14,42 | régime d'avant 1999 différent : non comparable |

- Pourquoi 2016-2025 : le taux départemental est passé de 3,80 à 4,50 % entre mars 2014 et janvier 2016 (Paris au 1/1/2016 ; source : résultats de recherche renvoyant aux notes DGFiP et au BOFiP, non ouverts). De 2016 à 2024, seuls l'Indre, l'Isère, le Morbihan et Mayotte sont restés à 3,80 %.
- La ligne « corrigée des taux » multiplie 2000-2010 par 5,7/4,8 et 2011-2013 par 5,7/5,0, et écarte 2014-2015. Ces taux (parts département + commune) viennent de ma mémoire, pas d'une source relue : c'est un ordre de grandeur, calculé à part, absent du code.
- **Le résultat dépend fortement de la période.** La dernière décennie est la plus haute de la série (0,84 % en 2021) ; sur 26 ans corrigés des taux, le coût serait 16,7, presque celui des ventes de 2025. Retenir 2016-2025 coûte 2,67 Md€ par an de plus que l'ancien central.
- Pour revenir aux ventes de 2025 : supprimer la clé `foncier.dmto_cycle` de `parametres.json`. Pour une autre période : changer `periode`.

## 3. Taux réduit d'IS

| Étape | Valeur | Source |
|---|---|---|
| Voies et moyens, tome II, PLF 2026 | aucun coût : le taux réduit « fait partie intégrante de la norme », ce n'est pas une dépense fiscale | PDF de l'Assemblée nationale, lu (p. 8-9) |
| Coût officiel le plus récent trouvé | **2,8 Md€ « actuellement »**, pour 10 points d'écart (25 − 15) | rapporteur général de la commission des finances de l'Assemblée, compte rendu n° 21 du 18/10/2024 (PLF 2025), lu |
| Recettes d'IS nettes des crédits d'impôt, 2024 | 67,955 − 4,146 − 6,593 = 57,216 | Insee, tableau 3.217, lu |
| Part | 2,8 / 57,216 = 4,89 % | |
| Recettes d'IS 2025, même définition (59,3 de `tableaux/tab1.tex`) | 69,473 − 3,930 − 6,199 = 59,344 | Insee, tableau 3.217 |
| **Rendement au niveau de 2025** | 4,89 % × 59,344 = **2,90** | `parametres.json` → `is_taux_reduit` |
| Mécanique (10 points × 30,6 Md€) | 3,06 ; le retenu en fait 95 % | |
| Ligne du bloc IS, une fois encaissée | **2,82** à partir de 2030 (1,41 en 2029) | `is5.json` → `50.composantes.taux_reduit` |
| Ancien retenu | 1,97 | |

- Le 2,82 au lieu de 2,90 vient de la convention existante, inchangée : l'impôt de l'exercice N est encaissé en N+1 et divisé par 1,03 une fois de plus.
- Réserves : le 2,8 est un chiffre oral du rapporteur général, sans millésime ni source citée ; j'ai supposé qu'il vaut pour 2024. Avec 2023 (IS net 56,456), on obtient 2,94.
- La méthode appliquée à 2019 est instable, d'où l'intérêt d'un chiffre récent : 2,2 Md€ pour 13 points rapportés à l'IS net de 2019 (32,6, déprimé par le CICE) donnent 3,08 ; rapportés à l'IS avant crédits (59,7), 1,97. Le 2,2 de 2019 n'est connu que par le CPO 2023 (`../is/notes/is_recherche.md:488`).

## 4. Déficits reportables

`pal.json` → `pertes.national.indexation_cout_regime_Md.central` : 0,25 × 35 × (1,03366⁴ − 1) = **1,239** (1,133 auparavant). Montée en charge inchangée dans sa forme ; encaissé : 0,07 en 2030, 0,30 en 2031, 0,69 en 2032, 1,24 à partir de 2033. Le 35 Md€ (DGFiP, Statistiques n° 51) est repris de la note, je ne l'ai pas relu à la source.

## 5. Nouvelles séries

### Foncier net par calendrier (`foncier3.json` → `calendriers`)

| Année | A | B | C | | Année | A | B | C |
|---|---|---|---|---|---|---|---|---|
| 2027 | −1,09 | −0,33 | −0,16 | | 2039 | +6,75 | +6,59 | +4,04 |
| 2028 | +2,87 | +0,86 | +0,43 | | 2040 | +6,79 | +6,64 | +4,38 |
| 2029 | +4,96 | +1,49 | +0,74 | | 2041 | +6,83 | +6,68 | +4,72 |
| 2030 | +7,08 | +2,12 | +1,06 | | 2042 | +6,86 | +6,72 | +5,07 |
| 2031 | +6,35 | +2,76 | +1,38 | | 2043 | +6,89 | +6,76 | +5,41 |
| 2032 | +6,41 | +3,41 | +1,71 | | 2044 | +6,92 | +6,80 | +5,76 |
| 2033 | +6,47 | +4,06 | +2,03 | | 2045 | +6,94 | +6,83 | +6,11 |
| 2034 | +6,53 | +4,72 | +2,36 | | 2046 | +6,97 | +6,87 | +6,46 |
| 2035 | +6,58 | +5,38 | +2,69 | | 2047 | +6,99 | +6,90 | +6,81 |
| 2036 | +6,63 | +6,05 | +3,03 | | 2048 | +7,01 | +6,92 | +6,73 |
| 2037 | +6,67 | +6,72 | +3,36 | | 2049 | +7,03 | +6,95 | +6,77 |
| 2038 | +6,71 | +6,54 | +3,70 | | 2050 | +7,05 | +6,97 | +6,81 |

Calendrier A, composantes : taxe +28,53 ; droits −18,82 (−6,27 en 2028, −12,55 en 2029) ; ventes décalées −1,09 en 2027 ; report et déductibilité inchangés.

### Bloc IS, déduction de 50 % (`is5.json` → `50.composantes`)

| | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | 2037 | 2038 | 2039 | 2040 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fin du taux réduit | 0 | +1,41 | +2,82 | +2,82 | +2,82 | +2,82 | +2,82 | +2,82 | +2,82 | +2,82 | +2,82 | +2,82 | +2,82 |
| Crédits culture | 0 | +0,25 | +0,50 | +0,50 | +0,50 | +0,50 | +0,50 | +0,50 | +0,50 | +0,50 | +0,50 | +0,50 | +0,50 |
| Déduction immédiate | 0 | −3,38 | −5,99 | −6,99 | −5,02 | −3,28 | −2,08 | −1,33 | −0,85 | −0,74 | −0,74 | −0,74 | −0,74 |
| **IS net** (ligne du bouclage) | 0 | −1,72 | −2,67 | −3,67 | −1,71 | +0,04 | +1,24 | +1,99 | +2,47 | +2,58 | +2,58 | +2,58 | +2,58 |
| Revalorisation des déficits | 0 | 0 | −0,07 | −0,30 | −0,69 | −1,24 | −1,24 | −1,24 | −1,24 | −1,24 | −1,24 | −1,24 | −1,24 |
| **Total avec déficits** | 0 | −1,72 | −2,75 | −3,97 | −2,39 | −1,20 | 0,00 | +0,75 | +1,23 | +1,34 | +1,34 | +1,34 | +1,34 |

Cumul 2028-2040, déficits compris : −4,7 (−13,5 auparavant). À 100 % : −11,50 en 2032, +0,60 en 2040, cumul −34,9 (−43,7 auparavant).

### 2032, 2040, régime permanent

| | 2032 | 2040 | Régime permanent | Ancien 2032 / 2040 / permanent |
|---|---|---|---|---|
| Foncier net, A | +6,41 | +6,79 | +7,30 | +9,09 / +9,47 / +9,98 |
| Foncier net, B | +3,41 | +6,64 | +7,30 | +4,75 / +9,31 / +9,98 |
| Foncier net, C | +1,71 | +4,38 | +7,30 | +2,37 / +6,12 / +9,98 |
| IS net | −1,71 | +2,58 | +2,58 | −2,55 / +1,73 / +1,73 |
| Déficits | −0,69 | −1,24 | −1,24 | −0,63 / −1,13 / −1,13 |
| Solde d'ensemble, A (estimation à la main, PFU −1,2, IR neutre) | ≈ +2,8 | ≈ +6,9 | — | +4,70 / +8,86 |

Le solde est une addition à la main, à confirmer par `bouclage4.py` une fois le bloc IR stabilisé. Solde 2027 : −1,09 (−0,94 auparavant).

## 6. Chiffres de la note et des annexes qui deviennent faux

Les tableaux `tableaux/tab*.tex`, `annexes/annexe_foncier.tex` et `annexes/annexe_bouclage.tex` sont générés : ils se corrigeront à la relance (bouclage, tableaux, puis `foncier4_annexe.py` et `annexe_bouclage4.py`). Le texte de `note.tex` et les annexes écrites à la main sont à reprendre :

| Fichier:ligne | Ancien | Nouveau |
|---|---|---|
| `note.tex:34` | droits supprimés −16,1 | −18,8 |
| `note.tex:35` | foncier « environ 10 Md€ par an » | environ 7 (7,3 en régime permanent, 6,8 en 2040) |
| `note.tex:38` | bloc IS : 4,8 en 2031, 3,2 en 2032, +0,6 à terme | 4,0 en 2031, 2,4 en 2032, +1,3 à terme (déficits compris) |
| `note.tex:115-117` | solde −0,9 en 2027 ; +2,6 ; +3,0 ; +4,7 ; +8,9 | −1,1 en 2027 ; les autres à relire dans le bouclage (≈ +2,8 en 2032, ≈ +6,9 en 2040) |
| `note.tex:158` | CIR : solde 2032 porté à +6,8 | à recalculer (≈ +4,9) |
| `note.tex:239` | baisse moyenne 2,4 % si les droits se capitalisent ; note : 13,1 Md€ sur les logements, 0,15 %, 4,2 % | 1,7 % ; 15,3 Md€, 0,17 %, 4,9 % (`foncier6.json` → `devalorisation`) |
| `note.tex:248` | un point de droits = 2,8 Md€ ; coût 16,1 | 3,2 ; 18,8 |
| `note.tex:249-250` | « suppose que les ventes de 2025 sont d'un niveau normal : 10 % de ventes… 1,5 à 1,8 » | phrase à réécrire : moyenne 2016-2025 en % du PIB ; 16,1 aux ventes de 2025 |
| `note.tex:252` | droits capitalisés : +1,2 à +2,3 | +1,3 à +2,7 (`foncier6.json` → `sensibilite_recette_brute`) |
| `note.tex:263-264` | 9,1 / 4,7 / 2,4 en 2032 ; environ 9,5 ensuite | 6,4 / 3,4 / 1,7 ; environ 6,8 à 7,0 |
| `note.tex:267` | une taxe de 0,3 % suffit à financer la suppression | 0,35 % déductibilité comprise (0,32 % sans ; `foncier5.md`) |
| `note.tex:282` | taux réduit + crédits culture = 2,4 Md€ ; note : « fin du taux réduit, 2,0 milliards » | 3,3 ; 2,8 |
| `note.tex:297-299` | 4,8 en 2031 ; équilibre vers 2035 ; +0,6 à terme ; cumul 13,5 ; à 100 % : 12,3 en 2032, cumul 43,7 | 4,0 ; équilibre en 2034 ; +1,3 ; cumul 4,7 ; 11,5 ; 34,9 |
| `note.tex:303` | à 100 %, bloc « légèrement déficitaire à terme (−0,1) » | excédentaire : +0,6 |
| `note.tex:316` | version cohérente : +1,1 au lieu de −0,1 | ≈ +1,9 au lieu de +0,6 (0,60 + 1,28 ; non recalculé par un programme) |
| `note.tex:320-322` | 25 % × 32 Md€ × 14 % ≈ 1,1 ; « le volume publié est un peu plus élevé (35 Md€) » ; coût « de 2029 à 2032 » | 25 % × 35 × 14 % ≈ 1,2 ; phrase sur 35 à supprimer ; note 284 (« 1,1… porterait le coût à 1,25 ») à réécrire |
| `tableaux/tab3.tex:15` | source : « droits au taux permanent, 16,1 Md€ en 2025 » | libellé à adapter si le générateur l'écrit en dur |
| `annexes/annexe_is.tex:51-52` | « coût officiel de 2019… 2,15 en 2027 et 1,97 de 2025 » | 2,8 Md€ (rapporteur général, 2024) → 2,90, soit 3,08 en 2027 et 2,82 encaissé |
| `annexes/annexe_is.tex:57-71` (tableau 13, colonne taux réduit) | 1,08 ; 2,22 … 3,07 | × 1,43 (1,54 ; 3,17 … 4,39) |
| `annexes/annexe_pal.tex:86-87` | D = 32 Md€ : 1,1 | D = 35 : 1,24 |
| `annexes/annexe_foncier.tex:18-20, 137-138, 187, 198-202, 252, 264-268` | 16,15 ; −2,4 % / −1,7 % ; nets +9,1 / +9,5 ; moitié 8,07 | régénérer par `foncier4_annexe.py` |
| `annexes/annexe_bouclage.tex:12-13, 20-32` | −0,9 ; 8,9 ; toutes les lignes | régénérer après le bouclage |

Liste non exhaustive pour les annexes générées. `POUR_CORENTIN.md` et `audit/calculs_complets/6_scenario_16_decembre.md` décrivent aussi l'ancien chiffrage.

## 7. Ce que je n'ai pas pu vérifier

- Les taux légaux des droits avant 2014 et la liste exacte des départements à 3,80 % en 2015-2016 : mémoire et extraits de recherche, pas de texte ouvert.
- Que `RAP_PERM` (0,967, calibré sur les logements) vaut pour la série de l'Insee, dont le périmètre dépasse celui de l'OFGL de 0,5 à 1,0 Md€ selon l'année (écart croissant en 2025, inexpliqué).
- Le millésime et la source du 2,8 Md€ du rapporteur général ; aucun document de l'administration postérieur à 2019 ne chiffre le taux réduit à ma connaissance (Voies et moyens du PLF 2027, CPO 2025 et budget.gouv.fr non consultés).
- Les 35 Md€ de déficits imputés (DGFiP n° 51).
- L'effet sur le solde d'ensemble : addition à la main, bouclage non relancé.
- Les indicateurs par logement de l'ancien scénario (`net_parc`, mobilité) utilisent les droits par vente du modèle, non multipliés par le coefficient ; seuls les agrégats nationaux le sont.
- La série IGEDD (assiette des droits par mois, plus longue et corrigée des taux) n'a pas pu être téléchargée : elle permettrait une moyenne longue propre.
