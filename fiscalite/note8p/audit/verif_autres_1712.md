# Vérifications demandées par le relecteur externe (17/12/2026)

Méthode : lecture du code et des sorties, petits calculs en mémoire. Aucun programme du dépôt n'a été relancé ni importé, aucun fichier existant modifié. Chemins relatifs à `fiscalite/note8p/`, sauf mention contraire. Montants en Md€ de 2025.

## 1. Terrains non bâtis (565 Md€)

Source : `../foncier/donnees/terrains_secteurs_2025.csv` (Insee, tableau 8.200, fin 2025). L'assiette est N2111 + N2119 des secteurs S11, S12, S14, S15 (`calculs/foncier_calculs.py:121-123`) ; les terrains nus sont N2119 seul (`:128`).

| Secteur | N2111 sol bâti | N2119 « autres terrains et plans d'eau » | N2112 terrains cultivés (exclus) | Ligne du csv |
|---|---|---|---|---|
| S11 sociétés non financières | 1 700,671 | 113,036 | 709,596 | 5 |
| S12 sociétés financières | 200,287 | 0 | 0 | 6 |
| S14 ménages | 4 136,126 | 451,854 | 192,504 | 8 |
| S15 associations | 53,900 | 0 | 0 | 9 |
| **Total privé** | **6 090,984** | **564,890** | 902,100 | — |
| S13 administrations (exclues) | 941,393 | 147,093 | 0 | 7 |

- Les 565 Md€ sont à 80 % chez les ménages (451,9) et à 20 % dans les sociétés non financières (113,0).
- Les terres agricoles (N2112, 902 Md€) et les terrains de loisirs (N2113) sont bien exclus : le code ne lit que N2111 et N2119.
- Le contenu de N2119 n'est pas détaillé dans le fichier. Le code le dit lui-même : « contenu mal connu : terrains à bâtir, jardins, espaces naturels » (`foncier_calculs.py:182`).

Recette sans ces 565 Md€, formule S·r·t/(r+t) (`calculs/foncier3_calculs.py:60`), r = 3 %, t = 0,5 % :

| | Central | Sans N2119 | Écart |
|---|---|---|---|
| S | 6 655,874 | 6 090,984 | −564,890 |
| Recette | 28,525 (arrondie à 28,53) | **26,104** | −2,42 |
| Déductibilité à l'IS, 0,20 × part des sociétés à l'IS (`foncier3_calculs.py:195`) | −1,210 | −1,113 | +0,10 |
| Déductibilité des bailleurs, 0,25 × 4,745 (inchangée) | −1,186 | −1,186 | 0 |
| Droits de mutation | −16,150 | −16,150 | 0 |
| **Net foncier en régime permanent** | **+9,98** | **+7,66** | −2,33 |
| Net foncier 2032 (report −0,90, `foncier3.json` → `calendriers.A.2032`) | +9,09 | +6,76 | −2,33 |
| Net foncier 2040 (report −0,52) | +9,47 | +7,14 | −2,33 |
| Solde d'ensemble 2032 / 2040 (`bouclage4.json` → `annuel`) | +4,70 / +8,86 | +2,38 / +6,54 | −2,33 |

Le 26,1 du relecteur est confirmé. Le calcul « sans N2119 » est le mien : j'ai retiré les 113,0 Md€ de terrains nus des sociétés de la base déductible à l'IS et laissé inchangés le report et la hausse des bailleurs, qui ne portent que sur les logements.

## 2. Neutralité de la taxe communale : sur quelle base ?

**Les taux de 0,617 % et 0,154 % sont calculés sur la valeur du sol après capitalisation de la taxe nationale.** Preuve, `calculs/foncier3_calculs.py:108-111` :

```
s1 = SOL_TOT - (E - kappa * x * D_FR) / r      # 6 655,9 − 28,53/0,03 = 5 704,9
tc = REC_COMM / (s1 + BATI_TOT / K)            # recette communale / (sol après baisse + bâti/4)
```

| Grandeur | Valeur | Source |
|---|---|---|
| Sol après baisse s1 | 5 704,874 (−14,29 %) | `foncier3.json` → `scenarios.B_E28.53.taux.sol_apres` |
| Base communale après baisse, s1 + bâti/4 | 7 344,8 | 5 704,874 + 6 559,751/4 |
| Recette communale tenue constante, REC_COMM | 45,31 | `foncier_calculs.py:149` ; déduite de tc × base |
| Taux communal sur le sol, après baisse | 0,6169 % (bâti 0,1542 %) | `taux.tc_sol`, `taux.tc_bati` |
| Taux qui suffirait sur les valeurs d'avant | 0,5461 % (bâti 0,1365 %) | `foncier.json` → `taux.E15.tc0` |

- Il n'y a donc pas de perte de recette communale implicite dans le chiffrage.
- En contrepartie, la neutralité suppose que les communes votent des taux 12,9 % plus élevés que ceux qu'un calcul sur les valeurs actuelles donnerait (0,546 → 0,617). À taux figés sur les valeurs d'avant, elles perdraient 5,2 Md€ (11,5 % de 45,3).
- Dans le modèle par logement, la part communale est répartie en euros sur les valeurs d'avant capitalisation, recette de chaque commune tenue égale à la taxe actuelle (`foncier_calculs.py:197-199`). La recette par commune est donc inchangée par construction ; seule la répartition entre logements d'une même commune ignore la baisse du sol.
- Limite : la base du taux communal inclut les terrains nus (dans s1), alors que REC_COMM ne compte que la taxe sur les biens bâtis (`:149`). La taxe actuelle sur le non-bâti de ces terrains, 0,08 % × 565 = 0,45 Md€ (`:148`, hypothèse), n'est pas dans la recette à tenir.

## 3. Droits de mutation : perçu en 2025 et taux permanent

| Grandeur | Valeur | Code |
|---|---|---|
| Droits perçus en 2025, tous biens, majoration temporaire comprise (OFGL) | **16,703** | `foncier_calculs.py:88` `DMTO_TOT[2025]` |
| dont logements (série CSL 2025) | 13,568 | `:87` `CYCLE[2025]` |
| dont autres biens (par différence) | 3,135 | `:92` |
| Logements au taux permanent de 5,807 %, ventes de 2025 | 13,118 | `:90` `D_LOG_FR` ; `foncier.json` → `dmto.logements_fr` |
| Rapport taux permanent / perçu | 0,9669 | `:91` `RAP_PERM` |
| Autres biens au taux permanent | 3,031 | `:92` `D_AUT_FR` |
| **Total au taux permanent, retenu comme coût de la suppression** | **16,150** | `:93` `D_FR` ; `dmto.total_fr` |
| Écart imputé à la majoration temporaire | 0,553 (3,3 %) | 16,703 − 16,150 |

Formules de normalisation :

- `F_2324` = 5,807 % × ventes annuelles 2023-2024 du champ du modèle / moyenne de `CYCLE[2023]` et `CYCLE[2024]` = 93,85 % (`:89`) : part du champ (métropole hors Alsace-Moselle) dans les droits sur les logements.
- `D_LOG_FR` = `D0` / `F_2324`, où `D0` est la somme des droits du modèle au taux permanent sur les ventes de 2025.
- `RAP_PERM` = `D_LOG_FR` / `CYCLE[2025]` ; `D_AUT_FR` = (`DMTO_TOT[2025]` − `CYCLE[2025]`) × `RAP_PERM` ; `D_FR` = somme.
- `CYCLE` ne sert qu'à la part du champ et aux sensibilités : au niveau de ventes de 2022, `D_FR` × 16,818/13,568 = 20,0 (+3,9) ; à la moyenne 2023-2024, 14,4.

`RAP_PERM` n'est pas un rapport de taux légaux : c'est le rapport entre un montant simulé et un montant perçu. Il absorbe donc aussi l'erreur du modèle et celle de la part du champ. Son application aux autres biens est marquée « non vérifié » dans le code (`:92`).

## 4. Déduction immédiate de 50 % : sensibilité à la part imposable

Formule du code, par génération d'achats v (`calculs/is3_reforme.py:87-94`, logiciels `calculs/is4_reforme.py:256-263`) :

- plan actuel d (fractions déduites les années 0, 1, …) ; plan réformé b·e₀ + (1 − b)·d, où e₀ déduit tout l'année 0 ;
- coût l'année v + k = τ · s · I_v · b · (e₀ − d)_k : un coût τ·s·I_v·b·(1 − d₀) l'année de l'achat, puis une recette τ·s·I_v·b·d_k chaque année suivante ;
- coût de l'année t = somme sur les générations ; régime établi : τ·s·b·I_t·(1 − z(g)), z(g) = Σ d_k/(1+g)^k (`is3_reforme.py:105`).

| Paramètre | Valeur | Source |
|---|---|---|
| τ | 25 % | `is3_reforme.py:36` |
| s, part imposable | 75 % | `is3_reforme.py:36` `PART` ; `is4_reforme.py:248` `PART_IMP` |
| I équipements | 84,0 en 2025 (75,5 + 8,5), +3 %/an, 89,12 en 2027 | `../is/simulation_is.py:22-25` |
| Plan actuel | moyenne d'un linéaire 7 ans (demi-annuité la 1re année) et d'un dégressif 7 ans au coefficient 2,25 | `simulation_is.py:57-77` ; `is3_reforme.py:98` |
| b équipements | 25 % le premier exercice, 50 % ensuite | `is3_reforme.py:117` |
| Logiciels acquis | I = 40 % × 77,5 × 1,03² = 32,89 en 2027 ; linéaire 3 ans ; b = 50 % | `is4_reforme.py:250-252, 283` |
| Calendrier | impôt de l'exercice N encaissé en N+1 ; série divisée par 1,03^(année − 2025) ; avancée d'un an pour un départ en 2028 | `is5_variantes.py:56-58, 73` |

Contrôle : exercice 2029, 0,25 × 0,75 × 94,54 × 0,25 × (1 − 0,116) = 3,92 ; divisé par 1,03⁵ = 3,38, la valeur de 2029 dans `is5.json`.

L'annexe D écrit 84,1 Md€ (`annexes/annexe_is.tex:26`) ; le code donne 84,0.

**Le coût est strictement proportionnel à la part imposable** : s multiplie chaque terme (`is3_reforme.py:94`, `is4_reforme.py:263`) et n'entre dans aucune autre ligne du solde. Ligne « déduction » de `is5.json` → `50.composantes.deduction`, multipliée par s/0,75 :

| Part imposable | 2029 | 2030 | 2031 | 2032 | 2035 | 2040 | Cumul 2028-2040 | Solde 2032 | Solde 2040 |
|---|---|---|---|---|---|---|---|---|---|
| 50 % | −2,25 | −3,99 | −4,66 | −3,35 | −0,89 | −0,49 | −21,3 | +6,38 | +9,11 |
| **75 % (central)** | −3,38 | −5,99 | −6,99 | −5,02 | −1,33 | −0,74 | −31,9 | **+4,70** | **+8,86** |
| 100 % | −4,51 | −7,99 | −9,32 | −6,70 | −1,77 | −0,99 | −42,5 | +3,03 | +8,62 |

Le solde reste positif chaque année de 2028 à 2040 même à 100 % (minimum +0,70 en 2031). Ces lignes sont recalculées par règle de trois, le programme n'a pas été relancé.

Limite économique : la proportionnalité vient de ce que le code traite la part non imposable comme ne coûtant jamais rien. Une société déficitaire reporte en réalité la déduction, que la revalorisation des déficits renchérirait ; cette interaction n'est pas modélisée.

## 5. Taux réduit : de 3,1 statique à 1,97 retenu

| Étape | Valeur | Code |
|---|---|---|
| Bénéfices imposés à 15 %, exercice 2025 | 30,6 (le relecteur lit 31) | `simulation_is.py:37` |
| Statique, 10 points, euros de 2025 | 3,06 | 0,10 × 30,6 |
| Statique porté en 2027 (× 1,02²) | 3,18 | `is3_reforme.py:66` ; `is3.json` → `taux_reduit.statique_2027` |
| Série prudente en 2027 : 1,7 Md€ (coût officiel de 2019, 2,2 pour 13 points, ramené à 10) × 1,03⁸ | 2,15, soit 68 % du statique | `simulation_is.py:128` `REDUIT[0]` ; `is3_reforme.py:67` |
| Exercice 2028, +3 % | 2,218 | `is3.json` → `taux_reduit.serie_prudente.2028` |
| Encaissé en 2029, ramené en euros de 2025 (÷ 1,03⁴) | **1,971** | `is4_reforme.py:368` ; `is5_variantes.py:56` |
| Décalé d'un an (départ 2028) : demi-rendement 0,99 en 2029, 1,97 dès 2030 | 1,971 | `is5_variantes.py:74` ; `is5.json` → `50.composantes.taux_reduit` |

- Le 1,97 n'est pas une décote appliquée au statique : c'est 1,7 × 1,03⁵, le chiffre officiel de 2019 actualisé de cinq ans seulement.
- Décomposition de l'écart avec 3,06 (−36 %) : choix de la série prudente, −32 % (2,15/3,18) ; statique porté en 2027 à 2 % l'an puis déflaté à 3 %, −2 % ; un an de déflation perdu entre l'exercice et l'encaissement, −3 %.
- Avec 31 Md€ au lieu de 30,6, le statique passe à 3,10 et le retenu ne bouge pas : la série prudente ne dépend pas de la base de 2025.

## 6. Crédit d'impôt recherche

**Le solde ne compte rien sur le CIR.** `calculs/bouclage4.py:44` : IS net = taux réduit + crédits culture + déduction. La ligne `variante_cir_tiers_restant` (2,6 × 0,8 = 2,08 dès 2032, `:51`) est imprimée mais exclue du solde (`:52`). Le recentrage du CIR (+5,2 Md€) est compté dans la partie III (`parametres.json` → `doublons_partie3.cir`).

Le « tableau 18 » est le tableau de `annexes/annexe_bouclage.tex:16-33` (sans étiquette, 18e de `annexe_technique.pdf`). Il est cohérent avec le solde : aucune ligne CIR. La confusion vient des passages suivants, restés à l'état de la version 4 (CIR supprimé, paliers 75/100 %) :

| Fichier:ligne | Passage | Problème |
|---|---|---|
| `annexes/annexe_is.tex:1` | « version 4 : taux de 25 %, CIR supprimé » | commentaire d'en-tête périmé |
| `annexes/annexe_is.tex:49-71` (tableau 13, `tab:is8_annuel`) | colonnes « Suppression du CIR » statique (7,66 à 10,60) et prudent (4,22 à 8,48), « Réinvestissement », « Recette nette » 10,23 en 2040 | titré « Trajectoire pour le bouclage » alors que le bouclage n'en retient ni le CIR ni le réinvestissement ; euros courants et départ 2029, contre euros de 2025 et départ 2028 au tableau 18 |
| `annexes/annexe_is.tex:75-78` | « CIR supprimé pour les dépenses de 2028 et suivantes… déduction portée à 75 % (2033) puis 100 % (2036) pour tous » | note du tableau 13, même état |
| `annexes/annexe_is.tex:102-117` | paragraphe « Suppression du CIR » : « plus de crédit… recette statique 5,1 Md€ » | chiffre une mesure hors scénario, sans le dire |
| `annexes/annexe_is.tex:148-152` | « Paquet retenu : (a) dès 2031, (b) à 75 % en 2033 et 100 % en 2036… sur 5,9 de CIR prudent, recette nette du bloc de 8,6 Md€ » | « retenu » contredit le chiffrage du 16/12 |
| `annexes/annexe_is.tex:181` | « la suppression du CIR (R&D des PME) » | présentée comme partie de la réforme |
| `annexes/annexe_is.tex:184-185` | « La déduction intégrale entre dans la proposition par paliers (75 % en 2033, 100 % en 2036) » | idem |
| `annexes/annexe_is.tex:197` | « Recentrage du CIR…, remplacé par la suppression » | inverse de la décision actuelle |
| `annexes/annexe_bouclage.tex:3` | « les recettes incertaines (niches de l'IS, crédit d'impôt recherche) sont comptées à leur rendement prudent » | laisse croire qu'une recette de CIR est dans le solde |
| `annexe_technique.tex:94` | « déduction immédiate (… 50 puis 100 %) +0,13 % ; perte de R&D des PME après suppression du CIR » | effets réels d'un autre scénario |

Seul garde-fou : `annexes/annexe_is.tex:6` (« Chiffrage retenu (16/12/2026) »), qui dit que les paliers 75/100 % et la colonne « réinvestissement » décrivent une étape ultérieure non financée. Ce paragraphe ne dit rien du CIR.

Autre incohérence de calendrier : `annexe_bouclage.tex:9-10` dit « 25 % pour l'exercice 2028, logiciels dès 2030 », `annexe_is.tex:6` dit « exercice 2029, logiciels dès 2031 ». Le premier est le calendrier du solde (série avancée d'un an), le second celui de `is4_reforme.py`.

La note elle-même est cohérente : `note.tex:105-108`, `:156-158` et `:282` disent que le recentrage est compté en partie III et que le tiers restant (2,1 Md€) est une variante.

## 7. PFU : 0,94, 1,15 et 1,2

| Chiffre | Calcul | Assiette | Source |
|---|---|---|---|
| **0,94** | 1,4 point × 0,67 Md€ par point | 67,0 Md€ : assiette du PFU des revenus de **2025** | `annexes/annexe_pfu.tex:178` ; `sorties/pfu.json` → `pfu.assiette_2025` = 66,98 ; `calculs/pfu_transmission.py:48` |
| **1,15** | 1,4 % × 79,6 × 1,03 = 1,148 | 82,0 Md€ : revenus de **2024** (dividendes 50,1, intérêts 10,4, plus-values 18,8) portés en 2025 à +3 % | `calculs/pfu_options.py:17-19` ; `sorties/pfu_options.json` → `30.statique` |
| **1,2 retenu** | aucun calcul : valeur saisie en dur | rendement constaté de la hausse de CSG de 2026, 1,2 à 1,3 Md€ (Sénat, rapport n° 205, source secondaire) | `pfu_options.py:10, 20` ; `pfu_options.json` → `30.central` |

- L'écart d'assiette (82,0 contre 67,0) vient de l'année : les revenus de 2024 sont « gonflés par l'anticipation de la CDHR » (`pfu_transmission.py:49`), ceux de 2025 sont retombés à 67,0. `pfu_options.py` part de l'année haute et l'indexe, l'annexe E.5 de l'année basse.
- Le 1,2 correspond à une assiette implicite de 85,7 Md€ (1,2/1,4 %). La hausse de CSG porte sur une assiette plus large que celle du taux forfaitaire de 12,8 %, ce qui peut expliquer qu'il dépasse 0,94 ; le dépôt ne le démontre pas.
- Retenir 1,2 est le choix le plus coûteux des trois, donc prudent pour le solde. Avec 0,94, le solde gagnerait 0,26.
- Même divergence pour la variante à 25 % : 4,3 mécanique et 3,1 après réaction dans l'annexe E.5 (`annexe_pfu.tex:179-180`), 5,25 et 3,77 dans `pfu_options.json`.

## 8. Fin de l'effacement des plus-values à la transmission (réserve hors solde)

Code : `calculs/pfu3_neutralite.py:133-176` ; sortie `sorties/pfu3.json` → `recettes`, `annuel`. Le bouclage affiche la ligne « prudent » = jeu bas, règle (iv), décalé de deux ans (`:176`).

| Ligne | Jeu bas (sert à la réserve) | Jeu central | Code |
|---|---|---|---|
| (1) Titres transmis par an, E × b | 1 200 × 1,7 % = 20,4 | 1 450 × 2,3 % = 33,4 | `:134-135` |
| (2) Part de plus-value latente λ → plus-values transmises | 40 % → 8,16 | 55 % → 18,34 | `:159` |
| (3) Impôt latent : 31,4 % × (2), plus reports d'imposition transmis 30 % × S/T | 2,56 + 1,09 (127/35) = 3,65 | 5,76 + 1,73 (144/25) = 7,49 | `:159-160` ; `recettes.*.impot_latent_brut` |
| (4) Correction des droits de mutation : × (1 − m), m = 1,4 × taux moyen des droits | m = 21 % → 2,88 | m = 14 % → 6,44 | `:161, 168` |
| (5) Part vendue : a dans l'année, puis h par an ; impôt encaissé l'année suivante | a = 15 %, h = 2 % ; 33 % des flux cumulés vendus en 2040 | a = 30 %, h = 4 % ; 57 % en 2040 | `:143-154` |
| Recette 2040, règle (iv) | 0,93 | 3,50 | `annuel.2040.fin_effacement_bas`, `_central` |

- **Valeur 2040 de la réserve : +0,85** (`annuel.2040.fin_effacement_prudent` = 0,846, soit le jeu bas de 2038 : (2,56 × 0,305 + 1,09 × 0,265) × 0,79). Fourchette de la règle (iv) en 2040 : **0,93 (bas) – 3,50 (central) – 9,54 (haut)**. La réserve est sous la borne basse.
- La recette monte encore après 2040 : régime permanent 2,88 (bas), 6,44 (central).
- **Double compte possible, non exclu par le code.** La ligne 159 taxe la plus-value latente de tous les titres transmis (E inclut les actions non cotées, donc les titres de holdings) ; la ligne 160 ajoute les reports d'imposition transmis (S = 127 à 173 Md€ de plus-values en report, apport à une holding). Les deux sont additionnés (`:162`) sans que E soit diminué des titres porteurs d'un report. Si λ est mesuré par rapport au prix d'origine des titres apportés, la plus-value en report est comptée deux fois. Enjeu maximal : le terme des reports, soit 30 % de l'impôt latent du jeu bas (1,09 sur 3,65) et 23 % du central, donc au plus 0,23 Md€ sur la réserve de 2040.
- Tous les paramètres (E, b, λ, a, h, T, taux des droits) sont des hypothèses marquées [H] dans `../pfu/calculs_pfu.py:330-340`.

## 9. Revalorisation des déficits

| Élément | Valeur | Code |
|---|---|---|
| Formule | τ × C × ((1 + i)^a − 1) | `calculs/pal_pertes.py:148` |
| τ ; C ; a | 25 % ; 32 Md€ imputés par an ; 4 ans | `:148` |
| i | 3,366 % (OAT 10 ans, moyenne 2025) | `sorties/pal.json` → `pertes.national.oat10.taux` |
| Régime permanent | 0,25 × 32 × (1,03366⁴ − 1) = **1,1327** | `pal.json` → `…indexation_cout_regime_Md.central` |
| Calcul du relecteur, i arrondi à 3,37 % | 1,1341 | — |
| Grille | 0,43 (C = 25, a = 2) à 2,20 (C = 40, a = 6) | `…grille` |

Le 1,13 est confirmé ; l'écart de 0,001 vient de l'arrondi du taux.

Montée en charge (`pal_pertes.py:149`) : exercice 2028 + k → τ × 32 × ((1 + i)^min(k,4) − 1) × min(k/4, 1). L'âge des déficits revalorisés et leur part dans les imputations montent ensemble. L'économie d'impôt est encaissée l'année suivante (`is5_variantes.py:60`) :

| Exercice | 2028 | 2029 | 2030 | 2031 | 2032 et après |
|---|---|---|---|---|---|
| Coût | 0 | 0,067 | 0,274 | 0,627 | 1,133 |
| Année d'encaissement | 2029 | 2030 | 2031 | 2032 | 2033 et après |

Le montant est constant en euros de 2025, sans croissance des déficits imputés.

## Ce qui reste non vérifié

- Le contenu réel de N2119 (terrains à bâtir, jardins, forêts, friches ?) et la frontière Insee entre N2112 et N2119 : je n'ai pas ouvert le fichier Insee. Les 709,6 Md€ de terrains cultivés des sociétés non financières paraissent élevés et mériteraient un contrôle de la transcription du csv.
- `D0`, la part du champ `F_2324` et les séries CSL et OFGL des droits de mutation : lues dans le code, pas recalculées (cela demanderait d'importer `foncier_calculs`). L'écart OFGL / Insee de 0,955 Md€ reste ouvert.
- La part réellement due à la majoration temporaire dans l'écart 16,70 / 16,15 : `RAP_PERM` mélange taux et erreur de modèle.
- La recette communale de 45,3 Md€ (taux de la taxe actuelle des logements étendu à tous les biens bâtis) n'a pas été rapprochée des comptes des collectivités.
- La sensibilité à la part imposable est une règle de trois sur `is5.json`, pas une relance de `is4_reforme.py`.
- Les sources externes n'ont pas été consultées : DGFiP n° 51 (30,6 ou 31 Md€ à 15 %) et n° 53, coût officiel de 2019 du taux réduit (2,2 Md€), rapport du Sénat n° 205 (1,2 à 1,3 Md€), compte général de l'État de 2010 (25 Md€ de déficits imputés).
- Le double compte entre reports et plus-values latentes des titres transmis (§ 8) : je ne peux pas dire s'il est effectif, la définition de λ n'étant pas documentée.
- Le numéro « tableau 18 » est déduit de `annexe_technique.aux` (17 tableaux numérotés avant celui du bouclage) ; le PDF n'a pas été ouvert.
