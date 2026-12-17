> **Attention (17/12/2026)** : ce fichier décrit le chiffrage du 16 décembre. Les décisions du 17 décembre (DMTO en
> moyenne de cycle 18,8 ; taux réduit 2,82 ; déficits 35 Md€ ; écart inexpliqué de l'IR retiré ; salaires étrangers
> réintégrés ; fuite de 10 % sur l'emploi à domicile) changent les résultats : solde +2,8 en 2032 et +6,9 en 2040
> (calendrier A). Chiffres à jour : `audit/recalcul_foncier_is_1712.md`, `audit/recalcul_ir_1712.md`,
> `sorties/bouclage4.json`, `document_travail.pdf`.

# 6. Scénario du 16 décembre 2026 : ce qui remplace les fichiers 2 et 4

Ce fichier documente tout ce qui a changé le 16/12/2026 (commits `0cf19fd` et `a0c797e`).

- **Il prime sur `2_foncier.md` et `4_pfu_bouclage.md`**, qui décrivent l'ancien scénario foncier : taxe calibrée sur
  15 Md€, droits de mutation divisés par deux.
- `1_ir_csg.md` et `3_is.md` restent valables.
- Les chemins sont relatifs à `fiscalite/note8p/`.
- Le code fait foi. Les chiffres ci-dessous sont lus dans les sorties JSON, pas retapés.

## 6.1 Les arbitrages

| Élément | Valeur | Où |
|---|---|---|
| Taxe nationale sur le sol | 0,5 % de la valeur vénale du sol, hors constructions | `parametres.json` → `foncier.taux_sol_national` |
| Droits de mutation immobiliers | supprimés en totalité | `foncier.part_dmto_supprimee` = 1 |
| Calendrier central (convention de chiffrage) | A : trois paliers égaux, 2028, 2029, 2030 | `foncier.calendrier_central` ; `foncier.calendriers` = {A: 3, B: 10, C: 20} |
| Taxe communale | deux taux, sol taxé 4 fois plus que le bâti (K = 4), recette de chaque commune inchangée | inchangé |
| Déductibilité, report de paiement | inchangés (paramètres de `foncier_calculs.py`) | inchangé |
| PFU | 30 % en central ; 25 % en variante seulement | `calculs/pfu_options.py` |
| Déduction immédiate | 50 % en central ; 100 % en variante, plus une « version cohérente » | `calculs/is5_variantes.py`, `calculs/is6_version_coherente.py` |
| Recettes supplémentaires | aucune réaffectation : c'est une marge de sécurité | — |
| Référence | droit actuel inchangé, CRDS maintenue au-delà de 2033 | convention |

## 6.2 Taxe sur le sol : la formule

Notations : S est la valeur du sol avant réforme, r le taux de rendement (taux de capitalisation), t le taux de la taxe.

1. Le sol rapporte un loyer foncier R = r·S. La taxe ne change pas ce loyer.
2. Après la réforme, l'acheteur paie la valeur actualisée du loyer net de taxe. Comme la taxe est proportionnelle à la
   valeur, S' = R/(r+t) = S·r/(r+t).
3. La recette est T = t·S' = S·r·t/(r+t).

Code : `calculs/foncier3_calculs.py:58-61`.

- `E_CENT = round(TAUX_SOL*R*SOL_TOT/(R+TAUX_SOL), 2)` ; le scénario s'appelle `B_E28.53`.
- La fonction `taux()` (`:106`) cherche le taux qui donne une recette fixée, par la formule tn = E/(S − E/r). C'est la
  même identité, puisque S − T/r = S·r/(r+t) = S'.
- Contrôle : `scenarios["B_E28.53"]["taux"]["tn_sol"]` = 0,50010 %. L'écart avec 0,5 % vient de l'arrondi de E à 28,53.

| Grandeur | Valeur |
|---|---|
| S : sol des secteurs privés S11, S12, S14, S15, bâti et non bâti (Insee, comptes de patrimoine fin 2025, `foncier/donnees/terrains_secteurs_2025.csv`, N2111 + N2119) | 6 655,874 Md€ |
| r | 3 % |
| T | 28,525 Md€ (arrondi à 28,53) ; sans capitalisation, t·S = 33,28 |
| S' | 5 705 Md€, soit −14,29 % (= t/(r+t)) |
| Taux communaux moyens après la bascule | 0,617 % sur le sol, 0,154 % sur le bâti |
| Taux statique équivalent (recette / valeur actuelle) | 0,429 % |

Qui paie la taxe nationale (`parts_recette_nationale["B"]`) :

| Logements des ménages | Terrains nus | Sociétés | dont sociétés à l'IS (hors HLM) |
|---|---|---|---|
| 62,1 % | 8,5 % | 30,3 % | 21,2 % |

## 6.3 Trajectoire annuelle du foncier

Code : `calculs/foncier3_calculs.py:174-200`, fonction `trajectoire(E, archi, lg, debut=2028, n, x)`.

Notations : n = 3, 10 ou 20 selon le calendrier ; f_a = min(max(a − 2027, 0), n)/n est la part de la réforme atteinte
l'année a.

| Composante | Formule |
|---|---|
| Taxe sur le sol | E·f_a |
| Droits de mutation | −x·D·f_a, avec D = 16,1496 Md€ (taux permanent de 5,807 %, ventes de 2025) |
| Calendrier des ventes | (baisse de cette année − baisse de l'an prochain, en points de taux) × PHI × D × τ_a/T, où τ_a est le taux des droits de l'année et T leur taux d'avant réforme. PHI = 3 % des ventes décalées de décembre à janvier par point de baisse annoncée |
| Report de paiement | stock_a = stock_{a−1}·FAC_REP + nouveaux reports − remboursements. Nouveaux reports = ELIG × RECOURS × hausse des propriétaires occupants × f_a = 0,25 × 0,5 × 8,836 × f_a. Remboursements = stock/15. FAC_REP = 1,03/1,03 = 1 en € de 2025 |
| Déductibilité | −f_{a−1}·(0,20·E·0,212 + 0,25 × hausse des bailleurs), avec hausse des bailleurs = 4,745 Md€. Le décalage d'un an vient de ce que l'impôt de l'exercice N est encaissé en N+1 |

La recette d'une année applique une règle de trois : taux de l'année × assiette déjà réduite au niveau qu'elle atteint
avec le taux final. Le § 6.5 montre que c'est une borne basse.

Net du calendrier A :

- **2032 : +9,09** = 28,53 − 16,15 − 0,90 (report) − 2,40 (déductibilité) ;
- **2040 : +9,47** ;
- **régime permanent : +9,98** = 28,53 − 16,15 − 2,40.

En régime permanent, le report ne coûte rien : les remboursements égalent les nouveaux reports. En 2040, il coûte encore
0,52 Md€, et 0,26 Md€ en 2050.

## 6.4 Vérification et sensibilité (`calculs/foncier6_calendriers.py`, sections 1 et 2)

Deux formules de sensibilité :

- **Droits capitalisés dans les prix**, κ étant la part capitalisée. Le loyer net de l'acheteur augmente de κ·D par an,
  et la recette devient T = t·(r·S + κ·D)/(r + t).
- **Déductibilité capitalisée.** Une fois la déduction déduite, la taxe ne pèse plus que (1 − p)·t sur la valeur, avec
  p = 2,396/28,53 = 8,4 %. La recette devient T = t·r·S/(r + (1 − p)·t).

| Hypothèse | Recette brute | Écart |
|---|---|---|
| Central | 28,5 | — |
| κ = 0,5 | 29,7 | +1,2 |
| κ = 1 | 30,8 | +2,3 |
| Déductibilité capitalisée | 28,9 | +0,3 |
| r = 2,5 % | 27,7 | −0,8 |
| r = 4 % | 29,6 | +1,1 |
| S −10 % | 25,7 | −2,9 |
| S +10 % | 31,4 | +2,9 |

La taxe communale à deux taux ne change pas la valeur totale du sol. On suppose en effet que le bâti vaut son coût de
remplacement, de sorte que toute taxe sur l'immobilier pèse déjà sur le sol (convention résiduelle). Elle redistribue
seulement entre biens.

## 6.5 Capitalisation progressive (section 3)

On suppose que le marché connaît le barème futur (anticipation parfaite). La valeur de l'année a vérifie
S_a·(1 + r + t_a) = R + S_{a+1} : le propriétaire touche le loyer, paie la taxe de l'année et revend au prix de l'année
suivante. La récurrence est calculée à rebours depuis 2120, en partant de S_2120 = R/(r+t)
(`foncier6_calendriers.py:94-118`).

| Calendrier | Baisse du sol à l'annonce (2027) | Baisse finale | Part capitalisée tout de suite | Écart max. entre recette anticipée et règle de trois |
|---|---|---|---|---|
| A | −13,5 % | −14,3 % | 94 % | 0,05 Md€ (0,5 %) |
| B | −12,2 % | −14,3 % | 85 % | 0,11 Md€ (2,0 %) |
| C | −10,7 % | −14,3 % | 75 % | 0,19 Md€ (3,9 %) |

Un marché myope, dont la valeur ne reflète que la taxe de l'année (t_a·R/(r + t_a)), donnerait jusqu'à environ 1 Md€ de
recette en plus vers 2037 avec le calendrier C. La règle de trois est donc une borne basse dans les deux cas.

## 6.6 Dévalorisation d'un logement (section 4)

On note λ la part du terrain dans la valeur du logement. La baisse de valeur est ΔV/V = −λ·t/(r+t) = −14,3 % × λ.

Si la suppression des droits se capitalise entièrement, il faut ajouter +δ/(r+t) = +4,2 %. Ici δ est le rapport entre
les droits payés chaque année sur les logements et la valeur des logements des ménages : 13,1/8 993 = 0,146 % par an.

| Part du terrain λ | Valeur de λ | Baisse du logement |
|---|---|---|
| P10 | 0,117 | 1,7 % |
| Médiane | 0,357 | 5,1 % |
| P90 | 0,718 | 10,3 % |
| Moyenne pondérée par la valeur | 0,46 | 6,6 % (2,4 % si les droits se capitalisent) |

En agrégé, le sol privé perd 951 Md€ et les logements des ménages 591 Md€ (−6,6 %).

L'annexe C, cas (c), actualise les droits à r et non à r + t. Elle trouve donc −1,7 % au lieu de −2,4 %, et le dit dans
la note de son tableau. La note retient r + t, parce que la hausse de valeur qui vient de la suppression des droits est
elle-même taxée.

## 6.7 Les trois calendriers et le bouclage d'ensemble

Code : `calculs/foncier3_calculs.py:280` (`J["calendriers"]`) et `calculs/bouclage4.py:39-71`.

- Solde d'une année = foncier (taxe, droits, autres) + IS (taux réduit, crédits culture, déduction) + revalorisation des
  déficits + IR (neutre, donc 0) + PFU (−1,2).
- Les colonnes `reserve_plus_values` et `variante_cir_tiers_restant` sont imprimées dans `bouclage4.txt`, mais **exclues
  du solde** (`bouclage4.py:52`).
- Après 2040, l'IS, l'IR et le PFU restent à leur valeur de 2040 (`cap(y)`). Le foncier suit sa trajectoire jusqu'en
  2050.

Les trois calendriers :

| Calendrier | Taxe | Droits de mutation | Période |
|---|---|---|---|
| A | trois paliers égaux | trois paliers égaux | 2028, 2029, 2030 |
| B | +0,05 point par an | −1/10 par an | 2028-2037 |
| C | +0,025 point par an | −1/20 par an | 2028-2047 |

Le coût de 2027 vient des achats reportés à 2028 pour profiter de la première baisse des droits.

#### Calendrier A, rapide (paliers 2028, 2029, 2030)

| Année | Taxe sol | Droits | Calendrier ventes | Report | Déductibilité | Foncier net | IS net | Revalo. déficits | PFU | **Solde** | Cumul |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2027 | 0 | 0 | −0,94 | 0 | 0 | −0,94 | 0 | 0 | 0 | **−0,94** | −0,9 |
| 2028 | +9,51 | −5,38 | 0 | −0,37 | 0 | +3,76 | 0 | 0 | −1,20 | **+2,56** | +1,6 |
| 2029 | +19,02 | −10,77 | 0 | −0,71 | −0,80 | +6,74 | −2,14 | 0 | −1,20 | **+3,40** | +5,0 |
| 2030 | +28,53 | −16,15 | 0 | −1,03 | −1,60 | +9,75 | −3,52 | −0,07 | −1,20 | **+4,96** | +10,0 |
| 2031 | +28,53 | −16,15 | 0 | −0,96 | −2,40 | +9,02 | −4,52 | −0,27 | −1,20 | **+3,03** | +13,0 |
| 2032 | +28,53 | −16,15 | 0 | −0,90 | −2,40 | +9,09 | −2,55 | −0,63 | −1,20 | **+4,70** | +17,7 |
| 2033 | +28,53 | −16,15 | 0 | −0,84 | −2,40 | +9,14 | −0,81 | −1,13 | −1,20 | **+6,00** | +23,7 |
| 2034 | +28,53 | −16,15 | 0 | −0,78 | −2,40 | +9,20 | +0,39 | −1,13 | −1,20 | **+7,26** | +31,0 |
| 2035 | +28,53 | −16,15 | 0 | −0,73 | −2,40 | +9,25 | +1,14 | −1,13 | −1,20 | **+8,06** | +39,0 |
| 2036 | +28,53 | −16,15 | 0 | −0,68 | −2,40 | +9,30 | +1,62 | −1,13 | −1,20 | **+8,59** | +47,6 |
| 2037 | +28,53 | −16,15 | 0 | −0,64 | −2,40 | +9,35 | +1,73 | −1,13 | −1,20 | **+8,75** | +56,4 |
| 2038 | +28,53 | −16,15 | 0 | −0,59 | −2,40 | +9,39 | +1,73 | −1,13 | −1,20 | **+8,79** | +65,2 |
| 2039 | +28,53 | −16,15 | 0 | −0,56 | −2,40 | +9,43 | +1,73 | −1,13 | −1,20 | **+8,83** | +74,0 |
| 2040 | +28,53 | −16,15 | 0 | −0,52 | −2,40 | +9,47 | +1,73 | −1,13 | −1,20 | **+8,86** | +82,9 |
| 2041 | +28,53 | −16,15 | 0 | −0,48 | −2,40 | +9,50 | +1,73 | −1,13 | −1,20 | **+8,90** | +91,8 |
| 2042 | +28,53 | −16,15 | 0 | −0,45 | −2,40 | +9,53 | +1,73 | −1,13 | −1,20 | **+8,93** | +100,7 |
| 2043 | +28,53 | −16,15 | 0 | −0,42 | −2,40 | +9,56 | +1,73 | −1,13 | −1,20 | **+8,96** | +109,6 |
| 2044 | +28,53 | −16,15 | 0 | −0,39 | −2,40 | +9,59 | +1,73 | −1,13 | −1,20 | **+8,99** | +118,6 |
| 2045 | +28,53 | −16,15 | 0 | −0,37 | −2,40 | +9,62 | +1,73 | −1,13 | −1,20 | **+9,02** | +127,7 |
| 2046 | +28,53 | −16,15 | 0 | −0,34 | −2,40 | +9,64 | +1,73 | −1,13 | −1,20 | **+9,04** | +136,7 |
| 2047 | +28,53 | −16,15 | 0 | −0,32 | −2,40 | +9,66 | +1,73 | −1,13 | −1,20 | **+9,06** | +145,8 |
| 2048 | +28,53 | −16,15 | 0 | −0,30 | −2,40 | +9,69 | +1,73 | −1,13 | −1,20 | **+9,08** | +154,8 |
| 2049 | +28,53 | −16,15 | 0 | −0,28 | −2,40 | +9,71 | +1,73 | −1,13 | −1,20 | **+9,10** | +163,9 |
| 2050 | +28,53 | −16,15 | 0 | −0,26 | −2,40 | +9,72 | +1,73 | −1,13 | −1,20 | **+9,12** | +173,1 |

Déficit annuel maximal −0,94 (2027) ; besoin de financement cumulé maximal −0,94 (2027) ; années en déficit : 2027 ; cumul 2028-2050 +174,0.

#### Calendrier B, progressif (dixièmes 2028-2037)

| Année | Taxe sol | Droits | Calendrier ventes | Report | Déductibilité | Foncier net | IS net | Revalo. déficits | PFU | **Solde** | Cumul |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2027 | 0 | 0 | −0,28 | 0 | 0 | −0,28 | 0 | 0 | 0 | **−0,28** | −0,3 |
| 2028 | +2,85 | −1,61 | 0 | −0,11 | 0 | +1,13 | 0 | 0 | −1,20 | **−0,07** | −0,4 |
| 2029 | +5,71 | −3,23 | 0 | −0,21 | −0,24 | +2,02 | −2,14 | 0 | −1,20 | **−1,32** | −1,7 |
| 2030 | +8,56 | −4,84 | 0 | −0,31 | −0,48 | +2,92 | −3,52 | −0,07 | −1,20 | **−1,86** | −3,5 |
| 2031 | +11,41 | −6,46 | 0 | −0,40 | −0,72 | +3,83 | −4,52 | −0,27 | −1,20 | **−2,16** | −5,7 |
| 2032 | +14,27 | −8,07 | 0 | −0,48 | −0,96 | +4,75 | −2,55 | −0,63 | −1,20 | **+0,37** | −5,3 |
| 2033 | +17,12 | −9,69 | 0 | −0,56 | −1,20 | +5,67 | −0,81 | −1,13 | −1,20 | **+2,53** | −2,8 |
| 2034 | +19,97 | −11,30 | 0 | −0,64 | −1,44 | +6,59 | +0,39 | −1,13 | −1,20 | **+4,65** | +1,9 |
| 2035 | +22,82 | −12,92 | 0 | −0,70 | −1,68 | +7,53 | +1,14 | −1,13 | −1,20 | **+6,33** | +8,2 |
| 2036 | +25,68 | −14,54 | 0 | −0,77 | −1,92 | +8,46 | +1,62 | −1,13 | −1,20 | **+7,75** | +15,9 |
| 2037 | +28,53 | −16,15 | 0 | −0,83 | −2,16 | +9,40 | +1,73 | −1,13 | −1,20 | **+8,80** | +24,7 |
| 2038 | +28,53 | −16,15 | 0 | −0,77 | −2,40 | +9,21 | +1,73 | −1,13 | −1,20 | **+8,61** | +33,3 |
| 2039 | +28,53 | −16,15 | 0 | −0,72 | −2,40 | +9,27 | +1,73 | −1,13 | −1,20 | **+8,66** | +42,0 |
| 2040 | +28,53 | −16,15 | 0 | −0,67 | −2,40 | +9,31 | +1,73 | −1,13 | −1,20 | **+8,71** | +50,7 |
| 2041 | +28,53 | −16,15 | 0 | −0,63 | −2,40 | +9,36 | +1,73 | −1,13 | −1,20 | **+8,76** | +59,5 |
| 2042 | +28,53 | −16,15 | 0 | −0,58 | −2,40 | +9,40 | +1,73 | −1,13 | −1,20 | **+8,80** | +68,3 |
| 2043 | +28,53 | −16,15 | 0 | −0,55 | −2,40 | +9,44 | +1,73 | −1,13 | −1,20 | **+8,84** | +77,1 |
| 2044 | +28,53 | −16,15 | 0 | −0,51 | −2,40 | +9,47 | +1,73 | −1,13 | −1,20 | **+8,87** | +86,0 |
| 2045 | +28,53 | −16,15 | 0 | −0,47 | −2,40 | +9,51 | +1,73 | −1,13 | −1,20 | **+8,91** | +94,9 |
| 2046 | +28,53 | −16,15 | 0 | −0,44 | −2,40 | +9,54 | +1,73 | −1,13 | −1,20 | **+8,94** | +103,8 |
| 2047 | +28,53 | −16,15 | 0 | −0,41 | −2,40 | +9,57 | +1,73 | −1,13 | −1,20 | **+8,97** | +112,8 |
| 2048 | +28,53 | −16,15 | 0 | −0,39 | −2,40 | +9,60 | +1,73 | −1,13 | −1,20 | **+9,00** | +121,8 |
| 2049 | +28,53 | −16,15 | 0 | −0,36 | −2,40 | +9,62 | +1,73 | −1,13 | −1,20 | **+9,02** | +130,8 |
| 2050 | +28,53 | −16,15 | 0 | −0,34 | −2,40 | +9,65 | +1,73 | −1,13 | −1,20 | **+9,05** | +139,9 |

Déficit annuel maximal −2,16 (2031) ; besoin de financement cumulé maximal −5,70 (2031) ; années en déficit : 2027, 2028, 2029, 2030, 2031 ; cumul 2028-2050 +140,1.

#### Calendrier C, très progressif (vingtièmes 2028-2047)

| Année | Taxe sol | Droits | Calendrier ventes | Report | Déductibilité | Foncier net | IS net | Revalo. déficits | PFU | **Solde** | Cumul |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2027 | 0 | 0 | −0,14 | 0 | 0 | −0,14 | 0 | 0 | 0 | **−0,14** | −0,1 |
| 2028 | +1,43 | −0,81 | 0 | −0,06 | 0 | +0,56 | 0 | 0 | −1,20 | **−0,64** | −0,8 |
| 2029 | +2,85 | −1,61 | 0 | −0,11 | −0,12 | +1,01 | −2,14 | 0 | −1,20 | **−2,33** | −3,1 |
| 2030 | +4,28 | −2,42 | 0 | −0,15 | −0,24 | +1,46 | −3,52 | −0,07 | −1,20 | **−3,33** | −6,4 |
| 2031 | +5,71 | −3,23 | 0 | −0,20 | −0,36 | +1,92 | −4,52 | −0,27 | −1,20 | **−4,08** | −10,5 |
| 2032 | +7,13 | −4,04 | 0 | −0,24 | −0,48 | +2,37 | −2,55 | −0,63 | −1,20 | **−2,01** | −12,5 |
| 2033 | +8,56 | −4,84 | 0 | −0,28 | −0,60 | +2,83 | −0,81 | −1,13 | −1,20 | **−0,31** | −12,8 |
| 2034 | +9,99 | −5,65 | 0 | −0,32 | −0,72 | +3,30 | +0,39 | −1,13 | −1,20 | **+1,36** | −11,5 |
| 2035 | +11,41 | −6,46 | 0 | −0,35 | −0,84 | +3,76 | +1,14 | −1,13 | −1,20 | **+2,57** | −8,9 |
| 2036 | +12,84 | −7,27 | 0 | −0,38 | −0,96 | +4,23 | +1,62 | −1,13 | −1,20 | **+3,52** | −5,4 |
| 2037 | +14,27 | −8,07 | 0 | −0,41 | −1,08 | +4,70 | +1,73 | −1,13 | −1,20 | **+4,10** | −1,3 |
| 2038 | +15,69 | −8,88 | 0 | −0,44 | −1,20 | +5,17 | +1,73 | −1,13 | −1,20 | **+4,57** | +3,3 |
| 2039 | +17,12 | −9,69 | 0 | −0,47 | −1,32 | +5,64 | +1,73 | −1,13 | −1,20 | **+5,04** | +8,3 |
| 2040 | +18,55 | −10,50 | 0 | −0,49 | −1,44 | +6,12 | +1,73 | −1,13 | −1,20 | **+5,52** | +13,8 |
| 2041 | +19,97 | −11,30 | 0 | −0,51 | −1,56 | +6,60 | +1,73 | −1,13 | −1,20 | **+5,99** | +19,8 |
| 2042 | +21,40 | −12,11 | 0 | −0,53 | −1,68 | +7,07 | +1,73 | −1,13 | −1,20 | **+6,47** | +26,3 |
| 2043 | +22,82 | −12,92 | 0 | −0,55 | −1,80 | +7,55 | +1,73 | −1,13 | −1,20 | **+6,95** | +33,3 |
| 2044 | +24,25 | −13,73 | 0 | −0,57 | −1,92 | +8,04 | +1,73 | −1,13 | −1,20 | **+7,43** | +40,7 |
| 2045 | +25,68 | −14,54 | 0 | −0,59 | −2,04 | +8,52 | +1,73 | −1,13 | −1,20 | **+7,91** | +48,6 |
| 2046 | +27,10 | −15,34 | 0 | −0,60 | −2,16 | +9,00 | +1,73 | −1,13 | −1,20 | **+8,40** | +57,0 |
| 2047 | +28,53 | −16,15 | 0 | −0,62 | −2,28 | +9,48 | +1,73 | −1,13 | −1,20 | **+8,88** | +65,9 |
| 2048 | +28,53 | −16,15 | 0 | −0,58 | −2,40 | +9,41 | +1,73 | −1,13 | −1,20 | **+8,80** | +74,7 |
| 2049 | +28,53 | −16,15 | 0 | −0,54 | −2,40 | +9,45 | +1,73 | −1,13 | −1,20 | **+8,84** | +83,5 |
| 2050 | +28,53 | −16,15 | 0 | −0,50 | −2,40 | +9,48 | +1,73 | −1,13 | −1,20 | **+8,88** | +92,4 |

Déficit annuel maximal −4,08 (2031) ; besoin de financement cumulé maximal −12,83 (2033) ; années en déficit : 2027, 2028, 2029, 2030, 2031, 2032, 2033 ; cumul 2028-2050 +92,6.

## 6.8 Déduction immédiate à 100 % : la version cohérente

Taux effectifs marginaux d'imposition, selon la convention de Devereux et Griffith (`sorties/is3.json`,
`sorties/is6.md`) :

| Configuration | Fonds propres | Un tiers d'emprunt | Tout emprunt |
|---|---|---|---|
| Aujourd'hui | 18,0 % | 7,6 % | −23,8 % |
| Déduction de 50 % | 9,9 % | −1,7 % | −37,0 % |
| Déduction de 100 % | 0 % | −13,1 % | −53,4 % |
| Version cohérente (les intérêts de la dette qui finance la part déduite ne sont plus déductibles) | 0 % | 0 % | 0 % |

Ordre de grandeur budgétaire (`calculs/is6_version_coherente.py`). La recette vient des intérêts non déduits : 25 % ×
75 % × taux d'intérêt × dette qui finance la part déduite.

Hypothèses [H] :

- un tiers des achats est financé par emprunt ;
- la dette s'amortit au rythme de la dépréciation (14 % par an pour les équipements, 33 % pour les logiciels) et baisse
  en outre de 3 % par an en € de 2025 ;
- l'intérêt est de 4 % (3 à 5 %) ;
- l'impôt de l'exercice N est encaissé en N+1.

Déduction de 100 %, intérêt de 4 % (Md€ de 2025) :

| | 2029 | 2030 | 2031 | 2032 | 2033 | 2035 | 2040 |
|---|---|---|---|---|---|---|---|
| Déduction | −3,38 | −5,99 | −6,99 | −14,13 | −9,94 | −4,57 | −1,48 |
| Intérêts non déduits | +0,05 | +0,15 | +0,27 | +0,50 | +0,69 | +0,95 | +1,28 |
| Net | −3,33 | −5,84 | −6,72 | −13,63 | −9,25 | −3,61 | −0,19 |

En régime établi, les intérêts non déduits rapportent 1,12, 1,49 ou 1,87 Md€ selon que l'intérêt vaut 3, 4 ou 5 %. Le
coût durable de la déduction est de 1,48. En 2040, le bloc IS à 100 % passe ainsi de −0,14 à environ +1,1.

La transition, elle, ne change presque pas : la correction ne rapporte que 0,5 Md€ en 2032, alors que la déduction de
100 % non corrigée coûte 43,7 Md€ cumulés sur 2028-2040.

## 6.9 PFU

Code : `calculs/pfu_options.py` ; sortie : `sorties/pfu_options.json`.

- Assiette : B = 79,6 × 1,03 = 82,0 Md€ (revenus 2024 portés en € de 2025).
- Taux de 2026 : 31,4 %.

| Taux | Coût statique | Coût après réaction (élasticité 0,77 ; de 0,22 à 0,96) |
|---|---|---|
| 30 % (central) | 1,4 % × B = 1,15 | **1,2 retenu**, rendement constaté de la hausse de 2026, sans réaction favorable ; la formule donnerait 0,76 |
| 25 % (variante) | (31,4 − 25) % × B = 5,25 | 3,77 (de 3,41 à 4,83) |

- Écart entre 25 % et 30 %, à formule identique : 4,1 Md€ en statique, 3,0 après réaction.
- Formule de la réaction : coût = coût statique − τ·B·e·Δ, où τ est le nouveau taux, e l'élasticité et
  Δ = (1 − τ)/(1 − 0,314) − 1 la hausse du taux net de prélèvement.
- Attention : dans le JSON, les étiquettes « bas » et « haut » sont inversées. « bas » vaut 4,83 et correspond à
  l'élasticité de 0,22, qui donne le coût le plus élevé.

## 6.10 Cas-types et exemple de la figure 7 (scénario B_E28.53)

| Cas-type | Prix | Droits supprimés | Hausse de taxe foncière par an | Baisse de valeur (taxe seule) |
|---|---|---|---|---|
| Orléans, appartement de 65 m² | 170 000 € | 9 871 € | +476 € | −15 855 € |
| Lyon, appartement de 80 m² | 372 000 € | 21 601 € | +1 388 € | −46 266 € |
| Massy, appartement de 65 m² | 269 000 € | 15 620 € | +960 € | −32 001 € |
| Sainte-Geneviève-des-Bois, maison de 100 m² | 365 000 € | 21 194 € | +1 089 € | −36 311 € |

Exemple de la figure 7 (`g6` dans `foncier3.json`) : terrain de 200 000 €, immeuble de 600 000 €.

| | Taxe sur le terrain nu | Surcoût si l'on construit |
|---|---|---|
| Aujourd'hui | 716 € | +2 149 € |
| Après réforme | 2 234 € | +925 € |

La part nationale de la taxe pèse 1 000 €/an sur ce terrain.

Hausse de taxe foncière par logement : +551 €/an en moyenne, +380 € en médiane, +1 325 € au 9e décile.

## 6.11 Correction faite dans l'annexe C (`calculs/foncier4_calculs.py:104`)

Hypothèse (b) : le vendeur capte l'économie de droits de son acheteur. Le prix monte alors de Δτ/(1 + τ1), où τ1 est le
taux des droits après réforme.

L'ancien code divisait par (1 + Δτ). Les deux écritures ne coïncident que lorsque les droits sont divisés par deux, car
alors τ1 = Δτ. Avec la suppression totale, τ1 = 0, et le gain (b) passe de 194 à 206 Md€.

## 6.12 Points ouverts

Le détail est dans `note8p/POUR_CORENTIN.md` § 4 et dans `5_chiffres_sans_source.md`. Les plus importants :

- la normalisation des droits sur les ventes de 2025 (série « CSL 2025 ») : au niveau de ventes de 2022, le coût de la
  suppression monterait d'environ 3,9 Md€ ;
- l'écart de 0,955 Md€ entre l'OFGL et l'Insee sur les droits de 2025 ;
- les parts DED_IS et DED_BAIL, non sourcées ;
- la part imposable de l'investissement (75 %) et l'âge des déficits (4 ans).

Les effets chiffrés dans `5_chiffres_sans_source.md` l'ont été sur l'ancien scénario. Avec la suppression totale,
ceux qui portent sur les droits de mutation doublent, et ceux de la déductibilité sont multipliés par 1,9.
