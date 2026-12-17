# Dossier de calcul complet : « Taxer mieux plutôt que davantage » (Robert de Sorbon), partie fiscale

> **À lire d'abord (17 décembre 2026).** Le scénario foncier a changé le 16/12 : taxe de 0,5 % de la valeur du sol (28,5 Md€ après capitalisation), suppression intégrale des droits de mutation, trois calendriers (A rapide 2028-2030, B sur 10 ans, C sur 20 ans) et bouclage prolongé jusqu'en 2050. **`6_scenario_16_decembre.md` décrit ce scénario et prime sur `2_foncier.md` et `4_pfu_bouclage.md`**, qui décrivent l'ancien (taxe calibrée sur 15 Md€, droits divisés par deux ; commit `a1bd33b`). `1_ir_csg.md` et `3_is.md` restent valables. Solde d'ensemble publié : +4,7 en 2032, +8,9 à terme (calendrier A). Conventions et chiffres sans source : `note8p/POUR_CORENTIN.md` et `5_chiffres_sans_source.md`.

Destinataire : un relecteur (humain ou IA) qui doit pouvoir refaire chaque chiffre de la note. La lisibilité est
sacrifiée à l'exhaustivité. Le code fait foi ; chaque formule renvoie à `fichier:ligne` (chemins relatifs à
`fiscalite/note8p/` sauf mention contraire). Les annexes LaTeX (`annexes/annexe_*.tex`) et `audit/audit_chiffrages.tex`
sont en partie périmées (calendrier 2029, anciens chiffrages) : en cas de divergence, suivre ce dossier.

## Conventions communes
- Unité : Md€ de 2025. `parametres.json` : annee_reference = 2025, croissance_nominale G = 3 %. Les niveaux 2025
  (foncier, IR, pertes, PFU) sont pris tels quels ; les séries d'IS en euros courants sont divisées par 1,03^(année−2025).
- Années = années d'encaissement (caisse). Pour l'IS, l'impôt d'un exercice N est encaissé en N+1.
- Calendrier : toutes les réformes démarrent en 2028 (`annee_depart_reformes` = 2028 ; règle du document de chiffrage
  de Corentin Deredec du 6/11 et de la note du 18/11). Colonnes publiées : 2032 et « à terme » = 2040.
- Statuts : OBS observé ; DED déduit par calcul ; CAL calé sur un total ; HYP hypothèse des auteurs.
- Scénario central : IR fusion à recette constante, franchise 4 700 €/enfant, forfait 500 €, pas de quotient familial ;
  foncier B_E28.53 (taxe nationale de 0,5 % sur le sol, 28,5 Md€, DMTO supprimés, avec déductibilité ; avant le 16/12 : B_E15) ; IS avec déduction immédiate 50 % ;
  PFU 30 %.

## Fichiers
| fichier | contenu |
|---|---|
| `1_ir_csg.md` | fusion IR-CSG-CRDS : base IRCOM, foyers, cible 237,665, calage du barème, cascade, variantes ircsg8 |
| `6_scenario_16_decembre.md` | **scénario du 16/12** : taxe de 0,5 % sur le sol, droits supprimés, sensibilité, capitalisation progressive, dévalorisation, calendriers A/B/C et bouclage 2027-2050, déduction à 100 % cohérente, PFU 25 %, cas-types |
| `2_foncier.md` | (ancien scénario) DMTO, assiette sol/bâti, taux national, trajectoire B_E15, variantes −50 à −100 %, taxe communale |
| `3_is.md` | taux réduit, crédits culture, déduction immédiate 50/100 %, déficits, passage is3 → is4 → is5 |
| `4_pfu_bouclage.md` | (ancien scénario) PFU 30 %, formule et table annuelle complète du bouclage 2027-2040, ordre d'exécution (généré par `generer_4_pfu_bouclage.py`) |
| `5_chiffres_sans_source.md` | chiffres dont l'origine est inconnue ou non revérifiée (effets calculés sur l'ancien scénario) |
| `CALCULS_COMPLETS.md` | concaténation de 0, 6, 1, 2, 3, 4 et 5, à donner d'un bloc |

## Problèmes relevés en rédigeant ce dossier
Corrigés dans la note le 16/12/2026 (vérifiés) :
1. Déduction à 100 % : la note disait la transition « pas achevée » en 2040. Faux : la déduction vaut −1,478 en 2039
   et en 2040 (régime établi). Le −0,1 restant est un coût permanent dû à la croissance de l'investissement. Texte corrigé.
2. Tableau des variantes IR : la note disait les points repris « jusqu'à 3,5 Smic ». Le code (W_BM = [1,1,1,1,0,5,0])
   les reprend en entier jusqu'à 2 Smic et pour moitié à 3,5 Smic. Légende et texte corrigés.

Relevés par les relectures section par section, non corrigés (détail et chiffres dans chaque section, listes finales) :
3. IS : la part des crédits culture (0,2505, poids 2026) est appliquée à des séries de profils différents ; écart de
   −0,09 à +0,08 Md€ par an de 2029 à 2035, cumul 2028-2040 −14,6 au lieu de −14,9. Soldes 2032 et 2040 inchangés.
4. IS : la montée en charge des déficits n'applique pas « exercice + 1 » (coût compté un an trop tôt, sens prudent).
5. IS : la légende du tableau 4 parle d'une décote « de 10 à 25 % » ; la décote implicite du taux réduit est de 32 %.
6. Foncier : « à terme » = 2040 n'est pas le régime permanent ; le report de paiement y pèse encore −0,22 et devient
   positif après 2051. Calage de la taxe qui finance chaque baisse de DMTO sur 2040.
7. Foncier : DMTO 2025 du tableau 1 = 17,66 (Insee) mais solde calculé sur 16,15 ; 0,95 Md€ d'écart non expliqué.
8. Foncier : deux conventions de déductibilité (tableau 1 avec, tableau des variantes sans).
9. IR : tableau 2 non soldé de −0,017 Md€ ; montants « retraités » écrits en dur dans `figure_bilan_v5.py`.
10. IR : quotient familial des variantes : un déclarant seul avec enfants reçoit toujours la demi-part et le plafond
    de parent isolé, concubins compris (2,85 des 12,9 Md€).
11. IR : libellé de cascade « forfait de 10 % (frais réels gardés) » décrit en fait le remplacement par le forfait de 500 €.
12. Commentaires et docstrings périmés (B_E10, euros de 2027, départ 2029) dans bouclage4, foncier4, is4, annexes.


---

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


---

# Dossier de calcul — Nouvel impôt sur le revenu (fusion IR-CSG-CRDS)

Section 1 du dossier `note8p/audit/calculs_complets/`. Objet : permettre à un relecteur (humain ou IA) de **refaire
exactement** chaque calcul du bloc « nouvel impôt sur le revenu » de la note, depuis les fichiers de données jusqu'aux
chiffres publiés (barème 1,42 / 15,42 / 22,42 / 28,69 / 36,31 / 48 % ; recette à tenir 237,66 Md€ ; cascade
226,84 → … ; tableau 1 : 260,2 dont 226,8 remplacés ; retraités +693 €/foyer, actifs −308 €/foyer ; variantes ircsg8).

Rédigé le 16/12/2026 à partir du code tel qu'il est dans le dépôt à cette date (arbre de travail propre, `git status
--short` vide avant et après les exécutions). Aucun fichier du dépôt n'a été modifié pour produire ce document.

## 0. Conventions, statut des nombres, méthode de vérification

### 0.1 Unités et notations

- Md€ = milliard d'euros. Sauf mention contraire, les montants « 2024 » sont en revenus 2024 (IRCOM 2024) et les
  montants « 2025 » sont en euros 2025 après recalage (section 5).
- « point » = foyer représentatif (1 441 points : 24 tranches × 60 points + 1 point pour la tranche ouverte).
- « type » = configuration familiale (seul, couple, retraité…) ; chaque type a un poids **par point** (vecteur de
  1 441 poids). Un agrégat Md€ = Σ_types Σ_points poids × valeur / 1e9.
- `fichier.py:12-34` = lignes 12 à 34 du fichier, chemins relatifs à la racine du dépôt `fiscalite/`.
- Notations de modules (alias utilisés dans le code) : `m` = `ir_csg/ir_csg.py` ; `bl` = `ir_csg/bareme_lisse.py` ;
  `v` = `ir_csg/bareme_v3.py` ; `P` = `ir_csg/proposition.py` ; `M` = `synthese/modele_purs.py` ;
  `R` = `note8p/calculs/ircsg_modele.py` ; `N` = `note8p/calculs/ircsg3_modele.py` ; `DR` = `note8p/calculs/ircsg3_droit.py` ;
  `C` = `note8p/calculs/ircsg3_cascade.py` ; `FR4` = `note8p/calculs/ircsg4_frais.py` ; `D4` = `note8p/calculs/ircsg4_donnees.py` ;
  `V` = `note8p/calculs/ircsg4_modele.py` ; `ircsg8` = `note8p/calculs/ircsg8_variantes.py`.
- Attention : le module importé sous le nom `proposition` est `ir_csg/proposition.py` (il n'existe pas de
  `synthese/proposition.py` ; `synthese/modele_purs.py` ajoute `ir_csg/` au `sys.path`, `modele_purs.py:58`).

### 0.2 Statut de chaque paramètre

| Code | Sens |
|---|---|
| **O** observé | valeur publiée par une source (DGFiP, CCSS, Insee, Voies et moyens, CPO…), recopiée dans le code avec sa source en commentaire. Je n'ai **pas** vérifié les sources primaires ; je vérifie seulement que le code utilise la valeur citée. |
| **D** déduit | calculé à partir de valeurs observées par une formule du code. |
| **C** calé | obtenu par une boucle (bissection) pour atteindre une cible. |
| **H** hypothèse | choix de modélisation (facteur, forme fonctionnelle, convention de répartition). |

### 0.3 Comment j'ai obtenu les nombres

1. Lecture du code (références `fichier:ligne` données à chaque étape).
2. Exécution d'un script d'extraction temporaire (hors dépôt, `python3 -B`, 7,7 s) qui importe
   `note8p/calculs/ircsg4_modele.py` (donc toute la chaîne) en capturant sa sortie, puis lit les variables en mémoire.
   L'import de `ircsg4_modele.py` réécrit `note8p/sorties/ircsg4.json` et `note8p/sorties/ircsg4_calculs.txt` : le
   script lit les octets de **tous** les fichiers de `note8p/sorties/`, `ir_csg/sorties/`, `synthese/sorties/` et des
   figures avant l'import et réécrit à l'identique ceux qui ont changé (bloc `finally`). Seuls `ircsg4.json` et
   `ircsg4_calculs.txt` avaient changé ; ils ont été restaurés ; `git status --short` est resté vide.
3. Recalculs indépendants (à la main ou par une ligne de Python) des contrôles annoncés « ✓ » dans ce document.
4. Les valeurs qui viennent seulement d'un JSON de sortie (sans réexécution) sont signalées « (JSON) ».

Pour refaire les calculs : depuis `fiscalite/`, `python3 -B -c "import sys; sys.path.insert(0,'note8p/calculs'); import ircsg4_modele as V"`
reproduit toutes les valeurs (sauvegarder puis restaurer `note8p/sorties/ircsg4.json` et `ircsg4_calculs.txt`). Les
variables d'environnement lues par la chaîne, toutes laissées à leur valeur par défaut :

| Variable | Fichier:ligne | Défaut | Effet |
|---|---|---|---|
| `IRCSG_BASE` | `ir_csg/ir_csg.py:151` | `v8` (BASE_V8 = True) | base corrigée de décembre 2026 (capital 99,84, IR hors barème mesuré, chômage à taux effectif) |
| `CAPITAL` | `ir_csg/ir_csg.py:184` | `mixte` | répartition des revenus au PFU entre tranches |
| `IRCSG_IND` | `ir_csg/ir_csg.py:198` | `cale` | bénéfices et loyers calés sur 113,905 Md€ |
| `SPLIT` | `ir_csg/ir_csg.py:31,240` | absent | ancienne convention d'IR hors barème si `prorata` |
| `BASE_IRCSG` | `synthese/modele_purs.py:70` | `2025` | recalage 2025 |
| `IRCSG_FAM` | `note8p/calculs/ircsg3_modele.py:56` | `concubins` | enfants hors case T répartis entre couples et concubins |
| `W_AJ` | `note8p/calculs/ircsg4_modele.py:236` | `1,1,1,1,1,0` | poids W_UNI du calage uniforme |
| `OPTION_FRAIS` | `note8p/calculs/ircsg4_modele.py:308` | `forfait_seul_500` | forfait 500 € sans frais réels |
| `MODE` | `ir_csg/bareme_v3.py:93` | `quotient` | sans effet sur la chaîne finale (le nouvel impôt passe par `R.impot_adultes`) |

### 0.4 Chaîne des modules (ordre d'exécution à l'import)

```
ir_csg/ir_csg.py            distribution() : 25 tranches IRCOM -> revenus, CSG, IR du barème, 1 441 points
  └ ir_csg/bareme_lisse.py  points triés (Z, W, Q, DEC), part de couples S, enfants
    └ ir_csg/bareme_v3.py   CRDS, assiette nette de cotisations (ZN), charge actuelle CUR, PARTAGE des couples
      └ ir_csg/exercices.py, ir_csg/proposition.py   droit IR actuel (P.ir_actuel), paramètres 2025 réécrits
        └ synthese/modele_purs.py   actifs / retraités, recalage 2025, 15 types, charge actuelle par type (CURT)
          └ note8p/calculs/ircsg_modele.py (R)   CEHR du barème, avantages gardés, CIBLE 228,47, règle « franchise »
            └ note8p/calculs/ircsg3_modele.py (N)   frais réels, familles 1-4 enfants, concubins (34 types), barème continu
              ├ note8p/calculs/ircsg3_droit.py (DR)  simulateur du droit 2025 (IR + CSG + CRDS par foyer)
              └ note8p/calculs/ircsg3_cascade.py (C)  cascade séquentielle
                └ note8p/calculs/ircsg4_frais.py, ircsg4_donnees.py   modèle de frais, coûts des niches
                  └ note8p/calculs/ircsg4_modele.py (V)  résidu, écart inexpliqué, cible 237,66, barème final, distribution
                    └ note8p/calculs/ircsg8_variantes.py  8 variantes franchise / forfait / quotient familial
```

Le profil du barème (points P0 et taux T0 avant calage) n'est **pas** recalculé par cette chaîne : il est lu dans
`note8p/sorties/ircsg3.json["final"]` (`ircsg4_modele.py:37`), sortie figée d'une version antérieure (voir §11.1).

### 0.5 Fil des chiffres principaux (Md€ de 2025 sauf mention)

| Étape | Grandeur | Valeur | Section |
|---|---|---|---|
| Base 2024 | assiette type CSG / assiette nette (ZN) / RFR | 1 611,876 / 1 494,352 / 1 375,059 | §1, §2 |
| Base 2024 | IR du barème net / CSG / CRDS du champ | 79,409 / 133,732 / 7,515 (Σ 220,656) | §1, §2 |
| Recalage 2025 | IR / CSG / CRDS du champ = charge observée | 82,092 / 137,071 / 7,681 = **226,844** | §4.4 |
| Recette à tenir niveau 1 | + CEHR du barème 0,597 + avantages gardés 1,027 | 228,468 | §5 |
| Résidu | SIMF 258,446 − OBS 226,844 | 31,602 = FREX 2,525 + SUPP 16,826 + GARD 1,027 + KEPT 3,706 + **UNEX 7,517** | §9 |
| Recette à tenir finale | 228,468 + 3,706 + 7,517 − 3,283 (hors modèle) + 1,045 (rendu) + 0,212 (ASPA) | **237,665** | §10 |
| Barème | taux à 0 / 1 / 1,5 / 2 / 3,5 Smic / plafond | **1,42 / 15,42 / 22,42 / 28,69 / 36,31 / 48 %** aux points 0 / 19 176 / 28 765 / 38 353 / 67 118 / 163 425 € | §11 |
| Cascade | 226,84 + 31,60 + 7,33 + 0,59 + 7,55 + 13,18 + 14,82 + 24,03 + 20,57 − 13,78 − 95,07 | 237,66 | §14 |
| Distribution | net actifs / retraités / total | −8,488 (−308 €/foyer) / +9,745 (+693 €/foyer) / +1,257 | §13 |
| Tableau 1 | 94,31 + 156,583 + 9,27 = 260,163 | dont 226,844 remplacés, 33,319 maintenus | §15 |
| Variantes | QF ajouté (avec franchise et forfait) | coût +12,91, barème +0,98 point | §17 |

Pour un relecteur pressé, les problèmes principaux sont listés en §20 (divergences) et §19 (hypothèses).

---

## 1. Base IRCOM 2024 : revenus, prélèvements actuels et foyers représentatifs

**Ce que ça calcule.** Pour chacune des 25 tranches de RFR de l'IRCOM 2024, la décomposition du revenu (salaires,
gérants, chômage, pensions, indépendants et loyers, revenus au PFU), la CSG, la CRDS et l'IR du barème actuels, puis
60 foyers représentatifs par tranche. Fonction `distribution()` de `ir_csg/ir_csg.py:172-290`.

### 1.1 Paramètres

| Paramètre | Valeur | Unité | Source citée dans le code | Fichier:ligne | Statut |
|---|---|---|---|---|---|
| TOT_SAL | 925,4 | Md€ | total des « salaires » IRCOM (somme des catégories ci-dessous + 0,8 non affecté) | `ir_csg.py:118` | O |
| PART_SAL | 823,9 / 925,4 = 0,890318 | — | salaires soumis à CSG | `ir_csg.py:119` | O/D |
| PART_GER | 30,7 / 925,4 = 0,033175 | — | gérants (1GB, 1HB) | `ir_csg.py:119` | O/D |
| PART_ETR | 33,0 / 925,4 = 0,035660 | — | salaires de source étrangère (retirés) | `ir_csg.py:119` | O/D |
| PART_CHO | 37,0 / 925,4 = 0,039983 | — | chômage, préretraites | `ir_csg.py:119` | O/D |
| PART_PENS | 383,9 / 391,5 = 0,980587 | — | pensions soumises à CSG / pensions IRCOM | `ir_csg.py:122` | O/D |
| F_SAL | 1,20 | brut/imposable | assiette CSG des salaires | `ir_csg.py:129` | H |
| F_PENS | 1,055 | brut/imposable | pensions | `ir_csg.py:129` | H |
| F_GER | 1,35 | assiette/imposable | gérants | `ir_csg.py:129` | H |
| F_CHO | 1,04 | brut/imposable | chômage | `ir_csg.py:129` | H |
| F_AUT | 1,15 | assiette/imposable | indépendants et loyers | `ir_csg.py:144` | H |
| T_CSG_ACT | 0,092 | taux | CSG activité | `ir_csg.py:130` | O |
| CSG_CHO_CCSS | 0,561 | Md€ | CSG chômage 2024 (CCSS) | `ir_csg.py:131` | O |
| CAP_PFU_TOT | 70,50 + 26,72 + 0,95 + 1,67 = 99,84 | Md€ | RCM + PV mobilières + PV pro LT + PV immobilières (DGFiP revenus catégoriels 2024) ; remplace 90,0 quand BASE_V8 | `ir_csg.py:144,158-159` | O |
| HORS_BAREME_2024 | hors_bareme 10,25 ; cehr 1,94 ; autres 0,12 ; bareme 98,877 ; rici 19,465 | Md€ | DGFiP Statistiques n° 53 | `ir_csg.py:150` | O |
| CSG_PENS_CCSS | 25,4 | Md€ | CSG pensions 2024 (CCSS : retraites 24,81 + invalidité…) | `ir_csg.py:162` | O |
| SEUILS_1P | (12 817 ; 0), (16 755 ; 3,8 %), (26 004 ; 6,6 %), (∞ ; 8,3 %) | €/part, taux | seuils CSG pensions pour une part | `ir_csg.py:163` | O |
| nets (indépendants, loyers) | BA 6,682 ; BIC 26,361 ; BNC 52,603 ; RF 28,259 ; Σ 113,905 | Md€ | DGFiP Statistiques n° 53, tableau 1 | `ir_csg.py:205-206` | O |
| npts | 60 | points/tranche | — | `ir_csg.py:172` | H |

### 1.2 Formules (dans l'ordre)

1. Lecture `donnees/ircom_national_revenus2024.csv` ; `a, b` = bornes de la tranche (`bornes()`, `ir_csg.py:103`) ;
   `rfr = rfr_keur/1e6`, `ir = impot_net_keur/1e6`, `sal_ircom = salaires_keur/1e6`, `pens_ircom = pensions_keur/1e6`
   (`ir_csg.py:173-180`).
2. `sal = PART_SAL·sal_ircom ; ger = PART_GER·sal_ircom ; cho = PART_CHO·sal_ircom ; pens = PART_PENS·pens_ircom`
   (`ir_csg.py:181-182`). Les salaires de source étrangère (PART_ETR) et le résidu 0,8/925,4 ne sont attribués à rien.
3. `autres = max(rfr − 0,9·(sal_ircom + pens_ircom), 0)` (`ir_csg.py:183`).
4. Revenus au PFU, convention « mixte » (`ir_csg.py:184-190`) :
   `prorata_t = CAP·autres_t/Σautres` ; `haut` rempli depuis la tranche la plus haute : `haut_t = min(0,9·autres_t, reste)`,
   `reste −= haut_t` ; `capital_solde = 0,5·(prorata + haut)` ; `ind_solde = autres − capital_solde`.
5. Calage des bénéfices et loyers (`IRCSG_IND=cale`, `ir_csg.py:198-216`) :
   - `_ni(catégorie) = Σ(signe·montant_non_imposés) / Σ(signe·montant)` avec signe = −1 pour les sous-catégories
     « déficits », sur `donnees/dgfip_revenus_categoriels_2024.csv` ;
   - `ni_ind = Σ_c nets_c·_ni(c)` ; `ni_cap = CAP·Σnon_imposés(capitaux+PV)/Σmontant(capitaux+PV)` ;
   - `w_t = max(rfr_keur − rfr_imposes_keur, 0)/1e6`, normalisé à 1 (NaN de `rfr_imposes_keur` = secret statistique →
     tranche traitée comme entièrement imposée, w = 0) ;
   - `f_ind = max(ind_solde,0)/Σ` ; `f_cap = capital_solde/Σ` ;
   - `ind = ni_ind·w + (113,905 − ni_ind)·f_ind` ; `capital = ni_cap·w + (99,84 − ni_cap)·f_cap`.
6. `moy = rfr·1e9/foyers` (`ir_csg.py:217`).
7. Taux de CSG des pensions par tranche (`ir_csg.py:219-227`) : `taux_pension(moy, parts)` = premier taux de SEUILS_1P
   tel que `moy ≤ seuil·parts` (`ir_csg.py:166-169`) ; `parts` calé par bissection : lo = 0,8, hi = 3,0, 50 itérations,
   `r(m) = Σ F_PENS·pens_t·taux_pension(moy_t, m)` ; si `r > 25,4` alors lo = m sinon hi = m.
8. `t_cho = CSG_CHO_CCSS/(F_CHO·Σcho)` (`ir_csg.py:228`).
9. `assiette = F_SAL·sal + F_GER·ger + F_CHO·cho + F_PENS·pens + F_AUT·ind` (`ir_csg.py:229`).
10. `csg = 0,092·(F_SAL·sal + F_GER·ger + F_AUT·ind) + t_cho·F_CHO·cho + t_pens·F_PENS·pens` (`ir_csg.py:230-231`).
11. IR hors barème à retirer (BASE_V8, `ir_csg.py:242-256`) :
    `hb_t = 10,25·capital_t/Σcapital` ;
    `_c(r, s) = 3 %·max(min(r, 2s) − s, 0) + 4 %·max(r − 2s, 0)` ;
    `ce_t = foyers_t·0,5·(_c(moy_t, 250 000) + _c(moy_t, 500 000))`, puis `ce = 1,94·ce/Σce` ;
    `irp = max(ir, 0)` ; `brut = hb + ce + 0,12·irp/Σirp` ; `ir_autres = min(brut, irp)` ;
    `marge = irp − ir_autres` ; `ir_autres += (Σbrut − Σir_autres)·marge/Σmarge`.
12. `ir_trav = ir − ir_autres` ; `charge = ir_trav + csg` ; `k = assiette/rfr` ;
    `part_trav = (F_SAL·sal + F_GER·ger + 0,7·F_AUT·ind)/assiette` (`ir_csg.py:259-264`).
13. Points représentatifs (`ir_csg.py:266-289`) : `q_i = (i + 0,5)/60`, i = 0..59 ; `mu = clip((moy − a)/(b − a), 0,02, 0,98)` ;
    si mu ≥ 0,5 : `p = (2mu − 1)/(1 − mu)`, `u = q^(1/(p+1))` ; sinon `m2 = 1 − mu`, `p = (2m2 − 1)/(1 − m2)`,
    `u = 1 − q^(1/(p+1))` ; `pts = a + (b − a)·u`, puis `pts ← pts·moy/mean(pts)` (la moyenne de la tranche est
    exacte) ; tranche ouverte (b = ∞) : un seul point = moy. Chaque point : `poids = foyers/len(pts)`,
    `base = pts·k` (assiette type CSG du foyer), `ir_moy`, `csg_moy` = moyennes de tranche, `part_trav`.

### 1.3 Valeurs intermédiaires (exécution du 16/12/2026)

Valeurs par tranche : tableaux T1 à T4 de l'annexe B. Totaux et contrôles :

| Grandeur | Valeur | Contrôle |
|---|---|---|
| Nombre de tranches / points | 25 / 1 441 | 24×60 + 1 ✓ |
| Σ foyers | 41 635 259 | = Σ poids des points ✓ |
| Σ RFR | 1 375,0589 Md€ | |
| Σ sal_ircom / pens_ircom | 930,5124 / 392,8163 | |
| Σ sal / ger / cho / pens | 828,4517 / 30,8696 / 37,2044 / 385,1907 | 828,4517/930,5124 = 0,890318 = PART_SAL ✓ |
| Σ autres | 191,7188 | = ind_solde 91,8788 + capital_solde 99,8400 ✓ |
| _ni : BA / BIC / BNC / RF | 4,8352/13,1149 = 0,36868 ; 14,0605/35,1472 = 0,40005 ; 6,8000/56,2921 = 0,12080 ; 2,7255/31,5990 = 0,08625 | |
| ni_ind | 21,8009 Md€ | 6,682·0,36868 + 26,361·0,40005 + 52,603·0,12080 + 28,259·0,08625 = 2,4635 + 10,5456 + 6,3543 + 2,4374 = 21,8008 ✓ |
| ni_cap | 5,5463 Md€ | 99,84·5,454/98,1789 = 5,5463 ✓ |
| Σ ind (calé) / Σ capital (calé) | 113,9050 / 99,8400 | par construction ✓ |
| Σ RFR des non-imposés (poids w avant normalisation) | 349,25 Md€ | tranches 23 et 24 : 0 (secret statistique) |
| parts (bissection pensions) | 1,4537823 | |
| CSG pensions modèle | 25,8246 Md€ | **cible 25,4 non atteinte** (voir ci-dessous) |
| t_cho | 0,014499 | 0,561/(1,04·37,2044) = 0,561/38,6926 = 0,014499 ✓ |
| Σ assiette | 1 611,8755 Md€ | 1,20·828,4517 + 1,35·30,8696 + 1,04·37,2044 + 1,055·385,1907 + 1,15·113,905 = 994,142 + 41,674 + 38,693 + 406,377 + 130,991 = 1 611,877 ✓ |
| Σ csg | 133,7318 Md€ | 0,092·1 166,807 = 107,346 ; + 0,561 ; + 25,825 = 133,732 ✓ |
| Σ ir (IRCOM, impôt net) | 91,7190 Md€ | |
| Σ ir_autres | 12,3100 Md€ | = 10,25 + 1,94 + 0,12 ✓ (redistribution exacte) |
| Σ ir_trav | 79,4090 Md€ | 91,719 − 12,310 ✓ ; DGFiP barème net 98,877 − 19,465 = 79,412 (écart 0,003 : « autres » 0,12 au lieu de 0,117) |
| Σ charge | 213,1408 Md€ | 79,409 + 133,732 ✓ |

**Calage de la CSG des pensions (problème).** La fonction `r(parts)` est une fonction en escalier (le taux d'une
tranche saute quand `moy` franchit `seuil·parts`). La bissection converge vers un saut : à parts = 1,4537823,
r = 25,8246 ; à parts + 1e-6, r = 23,6371 (j'ai évalué les deux). La valeur 25,4 n'est donc jamais atteinte et le
modèle retient **25,82 Md€ (+0,42 Md€, +1,7 %)**. Conséquence : la tranche 20 001–30 000 € (moy 24 358 €) est à 6,6 %,
les tranches ≥ 30 001 € à 8,3 %, les tranches ≤ 20 000 € exonérées (tableau T3, colonne t_pens).

**Tranches basses.** Dans les tranches 0 à 3, `autres = 0` (le RFR est inférieur à 0,9·(salaires + pensions)) : la
base « solde » n'y met ni indépendant ni capital ; le calage y place 21,8 Md€ de bénéfices et 5,5 Md€ de revenus au
PFU au prorata du RFR des non-imposés. L'IR IRCOM y est négatif (crédits restitués : −0,3265 Md€ dans la tranche 0),
et `ir_autres` y est plafonné à `max(ir,0) = 0` : les 0,044 + 0,028 + 0,055 + 0,105 Md€ d'IR hors barème « brut »
de ces tranches sont reportés sur les autres tranches par la règle de la marge.


### 1.4 Ce qui reste fixé à ce stade

- Chaque point d'une tranche porte la **même charge moyenne par euro d'assiette** : la charge actuelle d'un point est
  `CUR = Z·charge3_t/assiette_t` (`bareme_v3.py:55-56`), donc proportionnelle à Z à l'intérieur de la tranche
  (hypothèse H : pas de progressivité intra-tranche de la charge actuelle).
- `TAU_CUR` (taux marginal actuel par tranche) vient de `ir_csg/sorties/marges_openfisca.csv` : médiane des profils
  OpenFisca non retraités, interpolés au RFR moyen de la tranche, taux plafonné à 0,6 (`ir_csg.py:388-400`). Il ne sert
  qu'aux calculs d'efficacité (perte sèche), **pas** au chiffrage statique de ce document. Non revérifié.

---

## 2. CRDS, assiette nette de cotisations, recette 2024 du champ (`ir_csg/bareme_v3.py`)

**Ce que ça calcule.** La CRDS actuelle par tranche, la charge IR + CSG + CRDS (« charge3 »), et l'assiette « revenu
après cotisations sociales » (ZN) qui est l'assiette du nouvel impôt.

### 2.1 Paramètres

| Paramètre | Valeur | Source citée | Fichier:ligne | Statut |
|---|---|---|---|---|
| T_CRDS | 0,005 | taux légal | `bareme_v3.py:40` | O |
| CRDS chômage | (0,5/6,2)·CSG_CHO_CCSS | rapport des taux | `bareme_v3.py:41-43` | H |
| F_SAL_N | 1,082 | « OpenFisca 2024 : salaire imposable = 82,0 % du brut, revenu après cotisations = 88,7 % » | `bareme_v3.py:46-51` | D/H |
| F_GER_N | 1,09 | gérants : + CSG déductible | `bareme_v3.py:51` | H |
| F_AUT_N | 1,06 | « mélange » indépendants/foncier | `bareme_v3.py:51` | H |
| F_CHO_N | 1,00 | — | `bareme_v3.py:51` | H |
| F_PENS_N | 1,055 (= F_PENS) | pension brute | `bareme_v3.py:51` | H |
| PARTAGE | (1,00 ; 0,15), (0,88 ; 0,12), (0,70 ; 0,32), (0,55 ; 0,41) | Insee Première 1492 (2011) : part du premier revenu dans le couple, et poids | `bareme_v3.py:87` | O/H |

### 2.2 Formules

- `crds = 0,005·(F_SAL·sal + F_GER·ger + F_AUT·ind) + 0,005·F_PENS·pens·[t_pens > 0] + (0,5/6,2)·0,561·cho_t/Σcho`
  (`bareme_v3.py:40-42`) ; `charge3 = charge + crds` (`bareme_v3.py:43`).
- `assiette3 = 1,082·sal + 1,09·ger + 1,06·ind + 1,00·cho + 1,055·pens` (`bareme_v3.py:52`).
- Par point : `ZN = Z·assiette3_t/assiette_t` (`bareme_v3.py:53-54`) ; `CUR = Z·charge3_t/assiette_t` (`bareme_v3.py:55-56`) ;
  `CIBLE_2024 = Σ charge3 = 220,6557` (`bareme_v3.py:57`).

### 2.3 Valeurs et contrôles

| Grandeur | Valeur (Md€) | Contrôle |
|---|---|---|
| Σ crds | 7,5150 | 0,005·1 166,807 = 5,8340 ; pensions des tranches ≥ 4 : 385,1907 − (16,4621 + 9,4997 + 17,0940 + 32,0492) = 310,0857 → 0,005·1,055·310,0857 = 1,6357 ; chômage (0,5/6,2)·0,561 = 0,0452 ; Σ = 7,5149 ✓ |
| Σ charge3 = CIBLE_2024 | 220,6557 | 213,1408 + 7,5150 ✓ |
| Σ assiette3 = Σ W·ZN | 1 494,3525 | |
| Σ W·Z | 1 611,8755 | = Σ assiette ✓ |
| Σ W·CUR | 220,6557 | = CIBLE_2024 ✓ |

---

## 3. Couples et enfants par point (`ir_csg/bareme_lisse.py`)

**Ce que ça calcule.** La part de couples S de chaque tranche (logistique en ln(RFR moyen)) calée sur 13,05 M de
couples, et un nombre d'enfants par foyer calé sur 18,0 M.

| Paramètre | Valeur | Source citée | Fichier:ligne | Statut |
|---|---|---|---|---|
| COUPLES | 13,05 M | (non détaillée dans le code) | `bareme_lisse.py:49` | O (source non vérifiée) |
| ENFANTS | 18,0 M | 0CF 15,15 M + 0DJ 2,01 M + 0CH 1,69 M / 2 (= 18,005) | `bareme_lisse.py:47-49` | O |
| pente | 0,6 | — | `bareme_lisse.py:110` | H |

Formules (`bareme_lisse.py:110-121`) : `rfr_moy = max(rfr·1e9/foyers, 1000)` ; bissection sur le point milieu
`mid` ∈ [ln 5 000 ; ln 200 000], 60 itérations : `s_t = 1/(1 + exp(−(ln rfr_moy_t − mid)/0,6))` ; si
`Σ foyers_t·s_t > 13,05e6` alors lo = mid, sinon hi = mid. Puis `c_brut = s + 0,15` et
`N_ENF_t = c_brut·18e6/Σ foyers·c_brut`. Les points sont triés par base Z croissante (`bareme_lisse.py:38`) ;
`Q = cumsum(W)/ΣW` ; `DEC = min(floor(10·Q), 9)` (déciles de **foyers**, au sens de Z).

Valeurs : Σ foyers·s = 13 049 999,99999999 (cible 13,05 M ✓) ; S par tranche de 0,0152 (tranche 0) à 1,0000
(tranche 24) (tableau T4). Dans `bareme_v3.py:75-78`, les enfants par foyer valent 0,15·_scale pour une personne seule
et 1,15·_scale pour un couple ; à l'exécution : N_ENF_S = 0,13993, N_ENF_C = 1,07280. Ces deux nombres ne servent plus
dans la chaîne finale (les enfants sont recalculés en §4.5 et §7).

---

## 4. Foyers d'actifs et de retraités, recalage 2025, types et charge actuelle (`synthese/modele_purs.py`)

**Ce que ça calcule.** Sépare chaque point en foyers d'actifs et de retraités, porte revenus et charge en 2025, définit
15 types de foyers et la charge actuelle (IR + CSG + CRDS) de chaque type en chaque point.

### 4.1 Paramètres

| Paramètre | Valeur | Source citée | Fichier:ligne | Statut |
|---|---|---|---|---|
| G_ACT | 1,023 | assiette CSG activité 2025/2024 (PLACSS 2025, annexe 1) | `modele_purs.py:72` | O |
| G_REMP | 1,033 | assiette CSG remplacement 2025/2024 | `modele_purs.py:72` | O |
| F_IR | (101,704 − 19,609)/(98,877 − 19,465) = 82,095/79,412 = 1,0337858 | DGFiP Statistiques n° 53 | `modele_purs.py:73-80` | O/D |
| F_CRDS | 9,270/9,070 = 1,0220507 | comptes nationaux | `modele_purs.py:81` | O/D |
| Barème IR 2025 | seuils 0 / 11 600 / 29 579 / 84 577 / 181 917 € | OpenFisca-France 176.1 | `modele_purs.py:83` | O |
| PLAF, PLAF_ISOL, DEC_S, DEC_C | 1 807 / 4 262 / 897 / 1 483 € | idem | `modele_purs.py:86` | O |
| PER_TOTAL | 10,58e9·1,023 = 10,82334e9 € | cases 6NS–6NU, 6RS–6RU, 6QS–6QU (9,64) + 6OS, 6OT (0,94), revenus 2024 | `modele_purs.py:126` | O/H |
| CASES_T | 1 965 339 | cases 0BT, déclarations 2042 des revenus 2024 | `modele_purs.py:134` | O |

### 4.2 Formules (`modele_purs.py:103-130`)

- `ACT_B = F_SAL·sal + F_GER·ger + F_AUT·ind + F_CHO·cho` (brut, par tranche) ;
  `ACT_N = F_SAL_N·sal + F_GER_N·ger + F_AUT_N·ind + F_CHO_N·cho` ; `PEN_N = F_PENS_N·pens`.
- `PI_t = PEN_N_t/assiette3_t` : **part des foyers de retraités** dans le point = part des pensions dans la masse
  nette ; `W_A = W·(1 − PI)`, `W_R = W·PI` (`modele_purs.py:106-107`). Hypothèse H : un foyer est « actif pur » ou
  « retraité pur », avec le même revenu ZN au départ.
- Revenus 2025 : `ZNA = ZN·(G_ACT·(ACT_N − cho) + G_REMP·cho)/ACT_N` (chômage avec F_CHO_N = 1) ;
  `ZNR = ZN·G_REMP` (`modele_purs.py:111-112`).
- `Z_A = ZNA·ACT_B/ACT_N` (brut actif) ; `R_A = ZNA/Z_A` (net/brut) ;
  `LAB_A = (F_SAL·sal + F_GER·ger + 0,7·F_AUT·ind)/ACT_B` ;
  `ACTIV_A = ZN_2024·G_ACT·(ACT_N − cho)/ACT_N` (revenus d'activité nets, sans chômage) ;
  `SAL_A = ACTIV_A·(F_SAL_N·sal + F_GER_N·ger)/(ACT_N − cho)` (`modele_purs.py:115-120`).
- Épargne retraite : `DED_PER = ACTIV_A·[Q ≥ 0,5]·PER_TOTAL/Σ(W_A·ACTIV_A·[Q ≥ 0,5])` (`modele_purs.py:126-128`) ;
  déduction par **foyer** d'actifs de la moitié haute, nulle en dessous (hypothèse H).
- `RFR_A = ZNA·(0,9·(sal + ger + cho) + ind)/ACT_N` (`modele_purs.py:130`).

### 4.3 Valeurs

| Grandeur | Valeur | Contrôle |
|---|---|---|
| Σ W_A / Σ W_R | 27 576 588,2 / 14 058 670,8 foyers | somme = 41 635 259 ✓ |
| Σ W_A·ZNA / Σ W_R·ZNR | 1 113,3718 / 419,7867 Md€ | |
| Σ W_A·Z_A | 1 233,6381 Md€ | |
| ACT_N / PEN_N / ACT_B 2024 (Σ tranches) | 1 087,9763 / 406,3762 / 1 205,4993 Md€ | ACT_N + PEN_N = 1 494,3525 = Σ assiette3 ✓ |
| Σ W_A·ACTIV_A / Σ W_A·SAL_A | 1 074,9396 / 951,4233 Md€ | |
| Σ W·Z·LAB | 1 153,8290 Md€ | |
| R_A moyen | 0,90251 | |
| PER déduit (Σ W_A·DED_PER) | 10,82334 Md€ | = PER_TOTAL ✓ |

### 4.4 Recalage 2025 de la charge (`modele_purs.py:201-230`)

Formule, par tranche t (Md€) :
- `c_r`, `c_a` = charge 2024 des retraités / actifs de la tranche (Σ poids·CURT_2024, §4.6) ;
- `s_r = min(t_pens·F_PENS·pens + 0,005·F_PENS·pens·[t_pens>0], c_r)` (CSG-CRDS des retraités) ;
- `ir_r = c_r − s_r` ; `ir_a = max(ir_trav − ir_r, 0)` ; `s_a = c_a − ir_a` ;
- `cible = Σir_trav·F_IR + (Σcsg − csg_pens − 0,561)·G_ACT + (csg_pens + 0,561)·G_REMP + Σcrds·F_CRDS` ;
- `g_sa = (cible − Σ(ir_r + ir_a)·F_IR − Σ s_r·G_REMP)/Σ s_a` ;
- `phi_r = (ir_r·F_IR + s_r·G_REMP)/c_r`, `phi_a = (ir_a·F_IR + s_a·g_sa)/c_a` ;
  `CURT = CURT_2024·phi` (par tranche, recopié sur les points).

| Grandeur | Valeur | Contrôle |
|---|---|---|
| Partage 2024 : IR retraités / CSG-CRDS retraités / IR actifs / CSG-CRDS actifs | 20,5962 / 27,4603 / 61,2359 / 111,3634 Md€ | somme 220,6558 ✓ |
| g_sa (G_SA) | 1,0226048 | |
| cible 2025 (CIBLE_MODELE = M.CIBLE) | **226,8440 Md€** | voir ligne suivante |
| RECETTES 2025 | IR 82,0919 ; CSG activité 109,8152 ; CSG pensions 26,6768 ; CSG chômage 0,5795 ; CRDS 7,6807 ; CSG 137,0715 ; total 226,8440 ; IR hors barème (ir_ircom − ir) 12,7259 | 79,409·1,0337858 = 82,0919 ✓ ; 107,3462·1,023 = 109,8152 ✓ ; 25,8246·1,033 = 26,6768 ✓ ; 0,561·1,033 = 0,5795 ✓ ; 7,5150·1,0220507 = 7,6807 ✓ ; 82,0919 + 137,0715 + 7,6807 = 226,8441 ✓ |
| RECETTES 2024 | IR 79,4090 ; CSG activité 107,3462 ; pensions 25,8246 ; chômage 0,561 ; CRDS 7,5150 ; total 220,6557 | |
| Charge 2025 par groupe | actifs 177,1856 ; retraités 49,6585 Md€ | somme 226,8441 ✓ ; 2024 : 172,5993 / 48,0564 |

Remarque : RECETTES applique F_IR à tout l'IR et G_ACT / G_REMP aux composantes, alors que la charge par point passe
par phi (IR des retraités = charge − CSG des pensions). Les deux totaux coïncident (226,8440) par construction de g_sa.

### 4.5 Enfants, parents isolés, quotient familial actuel (`modele_purs.py:133-145`)

- `ENFANTS = 18,0e6` ; `NS_A = CASES_T/Σ W_A·(1 − S) = 0,107866` (part des actifs seuls qui sont parents isolés,
  1 enfant chacun) ; `NC_A = (ENFANTS − CASES_T)/Σ W_A·S = 1,713760` (enfants par couple d'actifs). Les retraités n'ont
  pas d'enfant (H).
- `GAIN_S = P.ir_actuel(RFR_A, seul, 0) − P.ir_actuel(RFR_A, seul, 1)` ; `GAIN_C = P.ir_actuel(RFR_A, couple, 0) −
  P.ir_actuel(RFR_A, couple, 2)` ; `QF_ISOLES = Σ W_A(1−S)·NS_A·GAIN_S = 2,3047` ; `QF_COUPLES = Σ W_A·S·NC_A/2·GAIN_C
  = 11,6260` ; `QF_COUT = 13,9307 Md€`. Ce chiffrage n'entre pas dans la cascade (qui recalcule le QF avec `DR`).

### 4.6 Types de foyers et charge actuelle par type (`modele_purs.py:148-230`)

- 15 types (`modele_purs.py:148-156`) : `seul` (W_A(1−S)(1−NS_A)), `parent_isole` (W_A(1−S)NS_A, 1 enfant), pour
  chaque (s, p) de PARTAGE `couple0_s` (W_A·S·(1 − NC_A/2)·p, 0 enfant) et `couple2_s` (W_A·S·NC_A/2·p, 2 enfants),
  `retraite_seul` (W_R(1−S)), `retraite_couple_s` (W_R·S·p). Parts de revenu des adultes : [s, 1 − s].
- Charge 2024 d'un type : rapports « charge/revenu net » de cas-types OpenFisca (`ir_csg/sorties/courbes_openfisca.csv`,
  colonnes ir + csg + crds) interpolés au revenu ZN_2024 du point : `_U[seul] = ZN·r_seul(ZN)`,
  `_U[parent_isole] = max(ZN·r_seul(ZN) − GAIN_S, 0)`, `_U[couple0] = ZN·r_c0(ZN)`, `_U[couple2] = ZN·r_c2(ZN)`,
  `_U[retraite_seul] = ZN·r_ret(ZN)`, `_U[retraite_couple] = ZN·r_rc(ZN)` (fichier
  `synthese/sorties/couple_retraites_openfisca.csv`) (`modele_purs.py:160-191`).
- Normalisation par point : `_NORM = Σ_types w·_U/W` ; `CURT_2024[type] = CUR·_U[type]/_NORM` (`modele_purs.py:193-197`) :
  la charge moyenne du point reste CUR (§2) ; seule sa répartition entre types suit OpenFisca.
- Puis `CURT = CURT_2024·phi` (§4.4).

Valeurs : tableau T5 bis (annexe A). Couples d'actifs 9 356 421,0 ; couples de retraités 3 693 579,0 (somme
13 050 000 ✓).

Je n'ai pas relu les fichiers OpenFisca (`courbes_openfisca.csv`, `couple_retraites_openfisca.csv`) ni vérifié leur
génération ; ils sont pris tels quels.

---

## 5. Recette à tenir de premier niveau : CEHR du barème et avantages gardés (`note8p/calculs/ircsg_modele.py`)

**Ce que ça calcule.** Ajoute à la charge observée 2025 (226,844) la part de CEHR due sur des revenus du barème (que
le nouveau taux supérieur absorbe) et le coût des avantages invalidité-dépendance gardés.

| Paramètre | Valeur | Source citée | Fichier:ligne | Statut |
|---|---|---|---|---|
| CEHR_TOTAL_2025 | 1,39 Md€ | pfu/README.md, DGFiP n° 43 | `ircsg_modele.py:36` | O |
| CDHR_TOTAL_2025 | 0,62 Md€ (non utilisé dans la cible) | idem | `ircsg_modele.py:37` | O |
| GARDES | demi-part des invalides 0,538 ; personnes à charge invalides 0,177 ; dépendance en établissement 0,312 (Σ 1,027) | Voies et moyens t. II, PLF 2026 | `ircsg_modele.py:41` | O |

Formules (`ircsg_modele.py:44-62`) : `mo_t = rfr_t·1e9/foyers_t` ; `s_t` = moyenne de S sur les points de la tranche ;
`c(r, seuil) = 3 %·max(min(r, 2·seuil) − seuil, 0) + 4 %·max(r − 2·seuil, 0)` ;
`cehr_t = foyers_t·((1 − s_t)·c(mo_t, 250 000) + s_t·c(mo_t, 500 000))/1e9` ;
`part_bar_t = clip(1 − capital_t/rfr_t, 0, 1)` ; `k = 1,39/Σcehr_t` ; `CEHR_BAR = k·Σ cehr_t·part_bar_t` ;
`CIBLE (R) = CIBLE_MODELE + CEHR_BAR + Σ GARDES`.

| Grandeur | Valeur | Contrôle |
|---|---|---|
| CEHR théorique (Σ cehr_t, avant calage) | 1,9044 Md€ | |
| CEHR_BAR | **0,5966 Md€** | |
| CIBLE (R) | **228,4676 Md€** | 226,8440 + 0,5966 + 1,027 = 228,4676 ✓ |

L'audit (`note8p/audit/audit_chiffrages.tex:133,147,245`) écrit « 0,55 » pour la CEHR du barème ; le code donne 0,5966
(voir §19).

Le nouvel impôt individuel est défini par `R.impot_adultes` (`ircsg_modele.py:88-110`), qui remplace
`M.impot_adultes` (`ircsg_modele.py:113`) ; voir §12.


---

## 6. Familles de 1 à 4 enfants, parents isolés et concubins (`note8p/calculs/ircsg3_modele.py:39-121`)

**Ce que ça calcule.** Remplace les 15 types par 34 types : enfants de 1 à 4 selon une loi fixe, part des couples
d'actifs avec enfants calée sur « 43 % des couples ont une personne à charge », enfants restants attribués à des
déclarants seuls sans case T (« concubins »). Corrige la charge actuelle de chaque nouveau type par la différence de
charge que fait le quotient familial actuel, puis recale pour garder la charge totale des actifs de chaque point.

### 6.1 Paramètres

| Paramètre | Valeur | Source citée | Fichier:ligne | Statut |
|---|---|---|---|---|
| PK (part des familles à 1, 2, 3, 4 enfants) | 0,435 / 0,386 / 0,131 / 0,048 | (pas de source dans le code) | `ircsg3_modele.py:45` | H (source non indiquée) |
| MOY | Σ k·PK = 0,435 + 0,772 + 0,393 + 0,192 = 1,792 enfants | — | `ircsg3_modele.py:46` | D |
| part des couples sans personne à charge | 57 % (donc 43 % avec) | DGFiP Analyses n° 8, janvier 2025, revenus 2022 | `ircsg3_modele.py:50-55,60` | O |
| FR_TOTAL (frais réels déclarés) | (26 539 791 171 + 8 642 079 803)·1,023 = 35 991 054 006 € | cases 1AK + 1BK revenus 2024, portées en 2025 | `ircsg3_modele.py:40` | O/D |

### 6.2 Formules

- Frais réels « droit actuel » de la v3 (servent à SIMF et à la cascade avant leur remplacement, §8) :
  `FR = ACTIV_A·FR_TOTAL/Σ(W_A·ACTIV_A)` (€ par foyer d'actifs, proportionnel aux revenus d'activité, H) ;
  `DED_PER0 = M.DED_PER` (épargne retraite seule) ; `M.DED_PER = DED_PER0 + FR` (`ircsg3_modele.py:39-42`).
  Cette valeur de `M.DED_PER` et de `N.FR` est **écrasée** plus tard par `V.applique_frais` (§8.4).
- `ENF_PI = CASES_T·MOY` (enfants des parents isolés) ;
  `F_C = (ENFANTS − ENF_PI)/(MOY·Σ W_A·S)` (`ircsg3_modele.py:48-49`) ;
  si `IRCSG_FAM=concubins` (défaut) : `F_C = min(F_C, 0,43·couples_tot/couples_A)` avec
  `couples_tot = Σ W_A·S + Σ W_R·S` (13,05 M) et `couples_A = Σ W_A·S` ;
  `enf_conc = ENFANTS − ENF_PI − F_C·MOY·couples_A` ; `SH_CONC = (enf_conc/MOY)/Σ poids(seul)` (`ircsg3_modele.py:56-63`).
- Types (`_types_familles`, `ircsg3_modele.py:71-117`) :
  - `seul` → poids·(1 − SH_CONC), charge inchangée ; `concubin_ke` (k = 1..4) → poids(seul)·SH_CONC·PK[k], famille
    « parents_isoles », parts [1,0], charge `max(CURT0[seul] + u(k) − u(0), 0)` où `u(k) = DR.charge([("A", ZNA, R_A)],
    k, isole=False)["total"]` (célibataire avec k enfants, sans case T) ;
  - `couple0_s` → `base_s·(1 − F_C)` avec `base_s` = poids(couple0_s) + poids(couple2_s) (tous les couples de partage s),
    charge CURT0[couple0_s] ;
  - `couple{k}e_s` → `base_s·F_C·PK[k]`, charge `max(CURT0[couple2_s] + u_s(k) − ub_s, 0)` avec
    `u_s(k) = DR.charge([("A", s·ZNA, R_A), ("A", (1−s)·ZNA, R_A)], k, False)["total"]` et `ub_s = Σ_k PK[k]·u_s(k)` ;
  - `parent_isole_ke` → poids(parent_isole)·PK[k], charge `max(CURT0[parent_isole] + u_PI(k) − ub_PI, 0)`, avec
    `isole=True` ;
  - retraités : inchangés (pas d'enfant).
  - Recalage par point (`ircsg3_modele.py:109-116`) : `k_ = tot0/tot1` avec tot0 = Σ_types actifs d'origine w·CURT0,
    tot1 = Σ_types actifs nouveaux w·C ; toutes les charges des types actifs × k_.

### 6.3 Valeurs

| Grandeur | Valeur | Contrôle |
|---|---|---|
| ENF_PI | 3 521 887,5 enfants | 1 965 339 × 1,792 ✓ |
| F_C initial | 0,86350 | (18e6 − 3 521 887,5)/(1,792 × 9 356 421,0) = 14 478 112,5/16 766 706,5 = 0,86350 ✓ |
| F_C retenu | 0,599749 | 0,43 × 13 050 000/9 356 421,0 = 5 611 500/9 356 421,0 = 0,59975 ✓ |
| Couples d'actifs avec enfants | 5 611 500 foyers ; 10 055 808 enfants | 5 611 500 × 1,792 ✓ |
| Enfants des concubins | 4 422 304,5 | 18e6 − 3 521 887,5 − 10 055 808 ✓ |
| Foyers « concubins » | 2 467 804 | 4 422 304,5/1,792 ✓ |
| SH_CONC | 0,151820 | 2 467 804/16 254 828,2 ✓ |
| Actifs seuls sans enfant restants | 13 787 024 | 16 254 828,2 × (1 − 0,151820) ✓ |
| Parents isolés (case T) | 1 965 339 foyers ; 3 521 887,5 enfants | |
| Σ enfants du modèle (ENFANTS_MODELE) | 18 000 000 | ✓ |
| Charge 2025 totale : actifs / retraités | 177,1856 / 49,6585 Md€ (total 226,8440) | identique à avant l'éclatement ✓ (recalage) |

Liste complète des 34 types et de leurs poids : tableau T5 (annexe A).

**Point d'attention.** La catégorie « parents_isoles » regroupe 1,965 M de vrais parents isolés (case T) et 2,468 M de
« concubins » : les résultats publiés pour « parents isolés » (4,4 M de foyers, −461 €) mêlent les deux (l'annexe le
dit : `annexe_ircsg.tex:134` « déclarants seuls avec enfants (parents isolés, concubins) »).

---

## 7. Simulateur du droit actuel 2025 (`note8p/calculs/ircsg3_droit.py`)

**Ce que ça calcule.** IR + CSG + CRDS d'un foyer du modèle selon le droit 2025, avec 7 drapeaux qui permettent de
retirer les mesures une à une (cascade, §14) : abattement pensions, abattement âge, CSG réduite des pensions, quotient
conjugal, quotient familial, CSG déductible, forfait de 10 %.

### 7.1 Paramètres (`ircsg3_droit.py:21-31`)

| Paramètre | Valeur | Source citée | Statut |
|---|---|---|---|
| SEUILS_IR / TAUX_IR | 0 / 11 600 / 29 579 / 84 577 / 181 917 € ; 0 / 11 / 30 / 41 / 45 % | OpenFisca-France 176.1, revenus 2025 | O |
| PLAF_QF, PLAF_ISOL | 1 807 €, 4 262 € | idem | O |
| DEC_S, DEC_C, DEC_T | 897 €, 1 483 €, 45,25 % | idem | O |
| ABATPRO | 10 %, min 509 €, max 14 555 € par personne | idem | O |
| ABATPEN | 10 %, min 454 € par pensionné, max 4 439 € par foyer | idem | O |
| AGE (art. 157 bis) | 2 822 € si revenu net global ≤ 17 670 € ; 1 411 € si ≤ 28 430 € ; par personne de 65 ans ou plus | idem | O |
| CSG_P (taux, déductible, CRDS) | (0 ; 0 ; 0), (3,8 % ; 3,8 ; 0,5), (6,6 % ; 4,2 ; 0,5), (8,3 % ; 5,9 ; 0,5) | idem | O |
| CSG_S1 (seuil 1 part ; par demi-part) | (12 817 ; 3 422), (16 755 ; 4 474), (26 004 ; 6 941) | idem | O |
| ACT (assiette CSG activité) | 0,9825 du brut | idem | O |
| CSG/CRDS activité | (9,2 % + 0,5 %)·0,9825·brut ; déductible 6,8 %·0,9825·brut | idem | O |

### 7.2 Formules (`ircsg3_droit.py:34-165`)

- `bareme_ir(r)` = Σ taux·tranche (`:34-40`) ; `parts_enfants(k) = 0,5·min(k,2) + 1·max(k−2,0)` (`:43-44`).
- `ir_foyer(r, couple, kids, isole, qf)` (`:47-58`) : `p0 = 2` (couple) ou 1 ; `p = p0 + parts_enfants(k) +
  0,5·[isole et k ≥ 1 et non couple]` ; plafond `cap = PLAF_ISOL + 2·PLAF_QF·(p − p0 − 1)` pour un parent isolé,
  `2·PLAF_QF·(p − p0)` sinon ; `i = max(p·bareme(r/p), p0·bareme(r/p0) − cap)` ; décote
  `dec = max(DEC − 0,4525·i, 0)` ; IR = `max(i − dec, 0)`.
- `charge(adultes, kids, isole, fl, frais_reels, deduc)` (`:66-155`), pour chaque adulte actif (z = revenu après
  cotisations, ra = z/brut) : `brut = z/ra` ; sans chômage : `c = 9,7 %·0,9825·brut`, `ded = 6,8 %·0,9825·brut`
  (si csg_ded) ; avec la correction v8 (`pc = (PCHO_B, T_CHO, D_CHO)`) : `c = 9,7 %·0,9825·brut·(1 − sc) +
  T_CHO·brut·sc`, `ded = 6,8 %·0,9825·brut·(1 − sc) + D_CHO·brut·sc` ; `x = z − ded − deduc` ; si forfait :
  `x −= min(x', clip(10 %·x', 509, 14 555))` avec `x' = pf·x` (pf = PFORF = part salaires-gérants-chômage) ;
  sinon `x = max(x − frais_reels, 0)`.
- Pensions : si CSG réduite, on teste k = 3, 2, 1, 0 (du taux le plus haut au plus bas) et on retient le premier k tel
  que `rfr > CSG_S1[k−1][0] + 2·(n − 1)·CSG_S1[k−1][1]` (n = nombre d'adultes du foyer ; rfr = pensions moins CSG
  déductible et abattement, plus revenus des actifs du foyer) ; CSG + CRDS = `(t + cr)·Σpensions`. Sinon :
  `CSG + CRDS = 9,7 %·Σpensions`, déductible 6,8 % (si csg_ded). Abattement de 10 % : `ab = min(p, max(10 %·p, 454))`
  par pensionné, réduit proportionnellement si Σab > 4 439 (`:158-165`).
- Âge : si conjugal (ou personne seule), abattement `nret·(2 822 ou 1 411)` sur le revenu global, réparti au prorata ;
  sinon, abattement individuel selon le revenu de chaque retraité (`:136-145`).
- Unité d'imposition (`:147-154`) : couple et conjugal → `ir_foyer(r1 + r2, couple=True, kids)` ; couple sans
  conjugal → **les enfants vont à l'adulte au revenu imposable le plus élevé** (`haut = r0 ≥ r1`), imposé comme
  célibataire avec `isole=False` (donc sans demi-part de parent isolé ni plafond 4 262 €), l'autre adulte sans enfant ;
  personne seule → `ir_foyer(r, False, kids, isole)`.

Hypothèses du simulateur (docstring `ircsg3_droit.py:1-17`) : tout revenu d'activité traité comme un salaire (corrigé
en v8 pour la part indépendants/loyers via pf et pour le chômage via pc) ; tous les retraités ont 65 ans ou plus ;
taux de CSG des pensions « de régime stable » ; pas de CEHR ; pas de seuil de recouvrement.

### 7.3 Corrections v8 de la composition du revenu des actifs (`ircsg3_cascade.py:37-60`)

| Grandeur | Formule | Valeur |
|---|---|---|
| PCHO_N | `G_REMP·F_CHO_N·cho/(G_ACT·(ACT_N − cho_n) + G_REMP·cho_n)` par tranche | (vecteur) |
| PIND_N | `G_ACT·F_AUT_N·ind/den_n` | (vecteur) |
| PFORF | `1 − PIND_N` | (vecteur) |
| PCHO_B | idem sur le brut | (vecteur) |
| CSG_CHO_2025, CRDS_CHO_2025 | 0,560 ; 0,560·0,5/6,2 = 0,045161 Md€ (CCSS octobre 2026, fiche 1.3, tableau 3) | O / H |
| CHO_BRUT_MD | Σ W_A·Z_A·PCHO_B | 39,9703 Md€ |
| T_CHO | (0,560 + 0,045161)/39,9703 | 0,0151403 |
| D_CHO | 0,560·3,8/6,2/39,9703 | 0,0085870 |

Contrôle : 0,605161/39,9703 = 0,015140 ✓ ; 0,343226/39,9703 = 0,008587 ✓.

`ircsg6_rapprochement.json` (JSON) donne la CSG + CRDS simulée par `DR` : actifs 114,3647, retraités 30,9144, total
145,2791 Md€, contre 144,7521 observés (137,0715 + 7,6807) : écart CSG 0,5269 Md€. IR simulé au barème 106,4408,
réductions et crédits simulés 17,3585, IR net simulé 89,0823 contre 82,0919 : écart IR 6,9904 Md€. Total
6,9904 + 0,5269 = **7,5174 Md€ = écart inexpliqué** (§9.6) ✓.

---

## 8. Frais professionnels : modèle de frais et forfait de 500 € (`ircsg4_frais.py`, `ircsg4_modele.py:59-96,236-315`)

**Ce que ça calcule.** (a) Un modèle de frais réels par salarié calé sur les déclarations (sert à mesurer ce que les
frais réels au-delà du forfait coûtent en droit actuel : FREX, §9) ; (b) la déduction retenue pour le nouvel impôt :
**forfait de 500 € par adulte salarié, sans frais réels** (option `forfait_seul_500`).

### 8.1 Paramètres du modèle de frais (`ircsg4_frais.py:22-45`)

| Paramètre | Valeur | Source citée | Statut |
|---|---|---|---|
| KM (barème kilométrique 5 CV) | d×0,636 (≤ 5 000 km) ; d×0,357 + 1 395 (≤ 20 000) ; d×0,427 | legifiscal.fr, brochure 2025 | O |
| CIBLE_N (déclarants) | 4 274 102 + 1 543 451 + 42 556 + 5 048 = 5 865 157 | cases 1AK–1DK, revenus 2024 | O |
| CIBLE_MD | (26 539 791 171 + 8 642 079 803 + 111 571 774 + 12 513 328)·1,023/1e9 = 36,1180 Md€ | idem, × 1,023 | O/D |
| GRID | 90 points log-espacés de 500 à 700 000 € | — | H |
| NDRAW, graine | 6 000 tirages, `default_rng(20261119)` | — | H |
| distance médiane, élasticité au salaire, plafond | 8 km ; 0,2 ; 40 km | Insee Première 1948 ; H ; règle fiscale | O/H/O |
| voiture | 74 % | Insee Première 1835 | O |
| jours, temps partiel | 205 jours ; plein temps à 16 000 € | — | H |
| autres modes | 300 €/an | — | H |
| repas | 25 % des salariés, 1 025 €/an | — | H |
| calage σ, gt | grilles σ ∈ [0,80 ; 1,60] pas 0,05 ; gt ∈ [40 ; 240] pas 10 | minimisation de l'erreur quadratique relative (déclarants, montant) | C |

Formules : `frais(w) = [U1 < 0,74]·km(2·d·205·pt) + [U1 ≥ 0,74]·300·pt + [U2 < 0,25]·1 025·pt`,
`pt = min(1, w/16 000)`, `d = min(8·(w/24 000)^0,2·exp(σ·Z), 40)` (`ircsg4_frais.py:36-39`) ; droit actuel : forfait
`fo = min(max(10 %·w, 509), 14 555, w)` ; on déclare si `(F − fo)·τ(w − fo) > gt` (τ = taux marginal d'une personne
seule, `ircsg4_frais.py:42-45`) ; déduction = F si déclaration, sinon fo (`ircsg4_frais.py:47-69`).

Salaire net imposable des adultes (`ircsg4_modele.py:60-66`) : pour chaque type d'actifs et chaque adulte j de part
sh : `wi = sh·SAL_A·(1 − 0,068·0,9825/R_A)` ; poids = poids du type.

Valeurs du calage (exécution) : **σ = 1,45, gt = 170 €** ; droit actuel simulé : 5,8413 M de déclarants (cible
5,8652), 35,9122 Md€ de frais réels (cible 36,1180), forfait 72,9459 Md€, déduction totale 108,8581 Md€.

### 8.2 Options comparées (sortie `[FRAIS]` de l'exécution, barème v3 S3, Md€)

| Option | Déduction | Frais réels | Déclarants (M) | Recette au barème S3 |
|---|---|---|---|---|
| actuel_v3 (frais réels FR, §6.2) | 36,0 | 36,1 | 5,9 | 232,22 |
| suppression (frais réels seuls) | 65,2 | 65,2 | 18,0 | 226,75 |
| fixe_500 (500 € ou frais réels) | 71,4 | 61,3 | 15,0 | 225,77 |
| fixe_1000 | 79,6 | 56,6 | 12,1 | 224,42 |
| pct5_plaf2000 | 79,1 | 55,1 | 11,2 | 223,48 |
| franchise_1000 | 44,5 | 56,6 | 12,1 | 231,42 |
| **forfait_seul_500 (retenu)** | **17,6** | 0,0 | 0,0 | **238,37** |
| sensibilité « suppression », gt doublé | 56,8 | — | 12,9 | coût 3,93 vs actuel_v3 |

### 8.3 Règle retenue : forfait de 500 € (`ircsg4_modele.py:76-82`)

`ded_par_adulte(("forfait_seul", 500)) = min(500, wi)·[wi > 500]` : 500 € exactement pour tout adulte dont le
salaire net imposable dépasse 500 €, 0 sinon (y compris le second adulte d'un couple de partage 1,0/0,0, dont wi = 0).

| Grandeur | Valeur | Contrôle |
|---|---|---|
| Σ poids des adultes de types actifs | 36 933 009 | |
| dont wi > 500 € | 35 144 510 | |
| Déduction totale | 17,5723 Md€ | 35 144 510 × 500 = 17,5723 ✓ |

### 8.4 Passage de l'adulte au foyer (`ircsg4_modele.py:85-96, 245-249`) — approximation importante

`ded_par_point(ded)` : `dp(point) = Σ_adultes poids·d / Σ_types actifs poids` = déduction **moyenne par foyer d'actifs**
du point, la même pour tous les types du point. `applique_frais` : `M.DED_PER = DED_PER0 + dp` et `N.FR = dp`. Puis
`M.adultes` donne à chaque adulte `zs = sh·(ZNA − DED_PER)` : la déduction du foyer est partagée au prorata de la part
de revenu sh.

Conséquences mesurées : dp vaut 541 € (quantile 5 % des points), 696 € (25 %), 919 € (médiane), 924 € (75 %),
925 € (95 %) ; moyenne par foyer d'actifs 637,2 €. Une personne seule d'un point où les couples dominent déduit donc
jusqu'à ~925 € et non 500 € ; un adulte de couple déduit sh·dp (par exemple 0,55·919 = 505 € et 0,45·919 = 414 €).
Le total (17,57 Md€) est exact ; sa répartition entre foyers ne suit pas la règle « 500 € par salarié ».

`regle_frais` est appelé 3 fois dans la boucle de calage (`ircsg4_modele.py:311-315`) ; pour `forfait_seul` le
résultat ne dépend pas du barème, la boucle est donc sans effet sur dp.


---

## 9. Résidu « droit simulé sans niche − charge observée » et écart inexpliqué (`ircsg4_modele.py:98-229`)

**Ce que ça calcule.** Le simulateur du droit 2025 sans aucune niche (SIMF) donne plus que la charge observée (OBS). Le
résidu RES = SIMF − OBS est découpé en : frais réels au-delà du forfait (FREX), niches supprimées (SUPP), avantages
gardés invalidité-dépendance (GARD), niches non supprimables ou en stock (KEPT) et un reste, **l'écart inexpliqué**
(UNEX). Tout est calculé par type et par point (€ par foyer), puis agrégé.

### 9.1 Définitions exactes

| Symbole | Définition (code) | Fichier:ligne |
|---|---|---|
| OBS[type] | `M.CURT[type]` : charge actuelle 2025 observée (IR net des réductions et crédits + CSG + CRDS), §4 et §6 | `ircsg4_modele.py:98` |
| SIMF[type] | `C.charges({})` : `DR.charge` avec tous les drapeaux du droit actuel, forfait de 10 % pour tous (sur la part pf), épargne retraite déduite, **aucune** réduction ni crédit, aucune demi-part spéciale | `ircsg4_modele.py:99` |
| SIMA[type] | actifs : `DR.charge(..., forfait=False, frais_reels = DED_ACT + min(10 %·reste_chômage, 14 555))` où DED_ACT = déduction du modèle de frais en droit actuel (max(forfait, frais réels déclarés)) et reste_chômage = part chômage du revenu non salarial ; retraités : SIMF | `ircsg4_modele.py:100-119` |
| FREX | SIMF − SIMA (gain d'impôt des frais réels au-delà du forfait) | `ircsg4_modele.py:120` |
| NICHES[c] | coût Voies et moyens 2025 réparti en € par foyer et par type (§9.2) | `ircsg4_modele.py:159-187` |
| SUPP | Σ NICHES supprimées | `ircsg4_modele.py:199` |
| GARD | dependance + demi_part_invalides (gardées) | `ircsg4_modele.py:200` |
| KEPT | autres niches non supprimées : locatif_stock, autres_rici_garde, source_etrangere | `ircsg4_modele.py:201` |
| HSUP | niches « hors modèle » : épargne salariale, IJ ALD, impatriés (revenus absents de l'assiette du modèle) | `ircsg4_modele.py:190-197,202` |
| RES | SIMF − OBS | `ircsg4_modele.py:203` |
| **UNEX (écart inexpliqué)** | **RES − FREX − SUPP − GARD − KEPT** (HSUP n'en est pas retiré) | `ircsg4_modele.py:204` |

Au total, l'écart inexpliqué = (IR + CSG + CRDS simulés sans niche) − (observé) − (ce que les niches recensées et les
frais réels expliquent). Il mesure à la fois les erreurs du modèle (assiette, composition familiale, taux) et les
avantages du droit actuel absents du recensement.

### 9.2 Répartition des coûts des niches (`ircsg4_modele.py:136-197`)

`repartit(cout, partsC, rho, eligible, poids)` : le coût (Md€) est partagé entre actifs (1 − rho) et retraités (rho) ;
dans chaque groupe, entre 5 groupes de RFR du CPO (`GRP` = groupe du point selon Q et `D4.BORNES_C`) selon `partsC`
normalisées ; dans chaque cellule, également entre foyers éligibles (ou au prorata de `poids`).

| Niche | Coût VM 2025 (Md€) | Clé de répartition par groupe C | rho (part retraités) | Éligibles | Supprimée ? |
|---|---|---|---|---|---|
| emploi_domicile | 7,029 | FICHES repC | part_retraites = 0,5517 | tous | oui |
| garde | 1,799 | FICHES repC | 0 | enfants > 0 | oui |
| dons | 2,204 | FICHES repC | 0,4399 | tous | oui |
| outre_mer (Girardin) | 0,825 + 0,037 + 0,020 + 0,012 = 0,894 | FICHES repC | 0,1310 | tous | oui |
| scolarite | 0,454 | FICHES repC | 0 | enfants > 0 | oui |
| pme | 0,161 | CPO_T15 réductions | 0,2036 | tous | oui |
| syndicales | 0,156 | CPO_T15 crédits | 0 | tous | oui |
| prestation_comp | 0,056 | CPO_T15 réductions | 0,3 | tous | oui |
| autres_rici_supp | 0,55 × 0,293 = 0,16115 | CPO_T15 réductions | 0,2 | tous | oui |
| dom | 0,426 | CPO_T15 impôt avant RICI | 0,3 | tous | oui |
| locatif_stock | 1,658 | FICHES locatif repC | 0,0850 | tous | non (KEPT) |
| autres_rici_garde | 0,45 × 0,293 = 0,13185 | CPO_T15 réductions | 0,2 | tous | non (KEPT) |
| source_etrangere | 0,5 × 3,833 = 1,9165 | CPO_T15 double imposition | 0,3 | tous | non (KEPT) |
| dependance | 0,312 | FICHES repC | 0,9541 | tous | non (GARD) |
| heures_sup | 2,212 | ∝ SAL_A × TAUIR (taux marginal d'IR simulé) | actifs seulement | | oui |
| demi_parts | 0,684 + 0,475 + 0,115 = 1,274 | ∝ min(IRSIM, 1 100 €) | retraités seuls seulement | | oui |
| demi_part_invalides | 0,538 + 0,177 = 0,715 | ∝ min(IRSIM, 1 900 €) | tous | | non (GARD) |
| HORS épargne salariale | 2,890 × 0,85 = 2,4565 | ∝ SAL_A·(0,5 + Q) | actifs | | (hors modèle) |
| HORS ij_ald | (0,621 + 0,015) × 1,0 = 0,636 | ∝ SAL_A | actifs | | (hors modèle) |
| HORS impatriés | (0,394 + 0,369) × 0,25 = 0,19075 | ∝ SAL_A·(0,5 + Q)·[Q ≥ 0,99] | actifs | | (hors modèle) |

Sources : coûts et classements `ircsg4_donnees.py:113-178` (TABLEAU, Voies et moyens PLF 2026 t. II) ; `part_retraites`
= répartition par âge (`D4.population_par_age`, NNLS) des bénéficiaires ; valeurs de rho obtenues à l'exécution. Je n'ai
pas revérifié les tableaux CPO (`CPO_T15`, `FICHES`) contre la publication.

Population par âge (exécution, M) : 18-29 : 6,5468 ; 30-49 : 13,6259 ; 50-64 : 10,0022 ; 65-79 : 7,7526 ; 80+ : 3,5726.

### 9.3 Valeurs (Md€ 2025)

| Composante | Total | Actifs | Retraités | 10e décile | Déciles 1-5 |
|---|---|---|---|---|---|
| OBS | 226,8440 | 177,1856 | 49,6585 | | |
| SIMF | 258,4463 | | | | |
| SIMA | 255,9209 | | | | |
| **RES = SIMF − OBS** | **31,6022** | 22,1732 | 9,4291 | 16,49 | 3,89 |
| FREX | 2,5254 | 2,53 | 0,00 | 0,69 | 0,44 |
| SUPP | 16,8262 | 10,38 | 6,45 | 6,86 | 2,97 |
| GARD | 1,0270 | 0,50 | 0,52 | 0,28 | 0,08 |
| KEPT | 3,7064 | 2,96 | 0,74 | 2,90 | 0,09 |
| **UNEX (écart inexpliqué)** | **7,5174** | 5,801 | 1,716 | 5,76 | 0,31 |
| HSUP (hors modèle) | 3,2832 | 3,28 | 0,00 | 1,38 | 0,44 |

Contrôles :
- SUPP = 7,029 + 1,799 + 2,204 + 0,894 + 0,454 + 0,161 + 0,156 + 0,056 + 0,16115 + 0,426 + 2,212 + 1,274 = 16,82615 ✓.
- KEPT = 1,658 + 0,13185 + 1,9165 = 3,70635 ✓ ; GARD = 0,312 + 0,715 = 1,027 ✓ (= Σ GARDES de §5) ;
  HSUP = 2,4565 + 0,636 + 0,19075 = 3,28325 ✓.
- UNEX = 31,6022 − 2,5254 − 16,8262 − 1,0270 − 3,7064 = 7,5172 ✓ (7,51736 avec toutes les décimales).
- RES par décile : 0,1 / 0,2 / 1,2 / 2,0 / 0,4 / 1,2 / 0,8 / 4,3 / 5,0 / 16,5 ; SUPP par décile : 0,38 / 0,41 / 0,41 /
  0,51 / 1,26 / 1,38 / 1,48 / 1,57 / 2,57 / 6,86 ; UNEX par décile : −0,32 / −0,16 / 0,76 / 1,29 / −1,25 / −0,60 /
  −1,16 / 2,08 / 1,14 / 5,76 (somme 7,54 avec les arrondis ; 7,5174 exact).
- IRSIM (IR simulé sans niche, Σ) = 113,1672 Md€.
- Rapprochement indépendant (`ircsg6_rapprochement.json`, §7.3) : écart IR 6,9904 + écart CSG 0,5269 = 7,5174 ✓.

### 9.4 Lecture

L'écart inexpliqué est **positif** (le modèle surestime le droit actuel) et concentré au 10e décile (5,76 sur 7,52) ;
il est négatif dans les déciles 1, 2, 5, 6 et 7. Il n'est compté ni comme recette ni comme coût : il est **ajouté à la
recette à tenir** (§10), si bien que le barème rend, dans le modèle, ce que rend le droit actuel simulé. Si l'écart
venait d'avantages réels absents du recensement, la réforme relèverait l'impôt d'autant (dit dans
`annexe_ircsg.tex:24`). Sensibilité (`note8p/sorties/ircsg7_assiette.md`, JSON non réexécuté) : selon les variantes
d'assiette, l'écart va de 0,6 à 10,8 Md€ et les taux bougent de ±0,06 point.

Dans la répartition par foyer (§13), l'écart inexpliqué de chaque point est retiré du « net » du foyer (identité
NET = NEW − OBS − GARD − KEPT − UNEX − CEHR_I + HSUP, §13.3) : un foyer dont la charge actuelle est surestimée par le
modèle n'apparaît pas perdant pour autant.

---

## 10. Recette à tenir (« cible ») : 237,66 Md€ (`ircsg4_modele.py:231-265, 340-381`)

### 10.1 Définition exacte

```
cible(F) = N.CIBLE + CORR − HORS_MD + PRUD − F                     (ircsg4_modele.py:263-264)
N.CIBLE  = R.CIBLE = CIBLE_MODELE + CEHR_BAR + Σ GARDES             (ircsg_modele.py:62 ; ircsg3_modele.py:123)
CORR     = KEPT + max(UNEX, 0)                                      (ircsg4_modele.py:232)
HORS_MD  = HSUP                                                     (ircsg4_modele.py:233)
PRUD     = PART_PRUDENTE × IR_NON_ATTRIBUE = 0,0 × 4,0 = 0          (ircsg4_modele.py:41, 234)
F        = financement externe reçu par le barème (négatif = le bloc rend de l'argent)
```

Valeurs de F :
- `FIN = parametres.json["financement_externe_ir"] = −1,045` (`ircsg4_modele.py:38`) : la réforme doit **rapporter**
  1,045 Md€ (Girardin 0,894 qui s'éteint avant 2032 en droit actuel + 0,151 d'abattement d'âge surestimé ; clé
  `ajustement_droit_2032 = 1,045` dans `parametres.json`, décomposée « Girardin 0,894 + âge (0,57 − 0,419) »).
- ASPA (minimum vieillesse calculé sur la pension nette, §11.4) : `ASPA_C["central"] = 0,21173` (calculé sur le
  barème S5).
- `F_BAR = FIN_TOT − ASPA_central = −1,045 − 0,21173 = −1,25673` (`ircsg4_modele.py:381`).

### 10.2 Valeurs

| Terme | Valeur (Md€) | Origine |
|---|---|---|
| CIBLE_MODELE (charge observée 2025) | 226,84404 | §4.4 |
| + CEHR_BAR | 0,59656 | §5 |
| + Σ GARDES | 1,02700 | §5 |
| = N.CIBLE | 228,46760 | |
| + KEPT | 3,70635 | §9 |
| + max(UNEX, 0) | 7,51736 | §9 |
| − HORS_MD | −3,28325 | §9 |
| + PRUD | 0 | |
| = cible(0) | **236,40806** | (JSON `cible_sans_financement` 236,40805696535915 ✓) |
| − FIN (= +1,045) | cible(FIN) = 237,45306 | |
| − F_BAR (= +1,25673) | **cible(F_BAR) = 237,66478** | JSON `cible_finale` 237,66478208398587 ✓ |

Contrôle : 228,46760 + 3,70635 + 7,51736 − 3,28325 + 1,25673 = 237,66479 ✓.

Lecture : la recette à tenir = charge observée + ce que l'ancien système fait encore payer ailleurs et que le nouveau
absorbe (CEHR du barème) + avantages qui restent (gardés, non supprimables : ils continueront à réduire l'impôt et ne
sont pas simulés dans le nouvel impôt) + écart inexpliqué − recettes des niches hors modèle (le nouvel impôt les
taxera mais elles ne sont pas dans l'assiette du modèle) + ce que le bloc doit rendre (1,045) + le coût de l'ASPA.

---

## 11. Calage du barème (`ircsg3_modele.py:127-146` ; `ircsg4_modele.py:236-264, 308-330, 393-412`)

### 11.1 Forme du barème : taux marginal affine par morceaux (`N.continu`)

`continu(points, taux)` (`ircsg3_modele.py:127-146`) : `tm(z) = interp(z, points, taux)` (constant au-delà du dernier
point) ; `T(z)` = intégrale exacte : sur le segment k (z_k ≤ z < z_{k+1}),
`T(z) = cum_k + t_k·(z − z_k) + ½·(t_{k+1} − t_k)/(z_{k+1} − z_k)·(z − z_k)²`, avec
`cum_k = Σ_{j<k} (z_{j+1} − z_j)·(t_j + t_{j+1})/2` ; au-delà du dernier point, `T = cum_K + t_K·(z − z_K)`. T(z) = 0
pour z ≤ 0.

Points et taux de départ (lus dans `note8p/sorties/ircsg3.json["final"]`, `ircsg4_modele.py:37`) :

| k | P0 (€) | repère | T0 (taux de départ) |
|---|---|---|---|
| 0 | 0 | 1er euro | 0,0147166 |
| 1 | 19 176,48 | 1 Smic après cotisations (SMIC_Z, `ircsg3_modele.py:35`) | 0,1547166 |
| 2 | 28 764,72 | 1,5 Smic | 0,2247166 |
| 3 | 38 352,96 | 2 Smic | 0,2873583 |
| 4 | 67 117,68 | 3,5 Smic | 0,3636453 |
| 5 | 163 424,6714 | plafond | 0,48 |

Origine de P0/T0 (non réexécutée) : `ircsg3_proposition.py` / `ircsg3_final.py`, version v3 (financement externe
5,5 Md€, base antérieure aux corrections de décembre 2026 : commit bc6ba89) ; candidat « C2_plafond48 » (taux 2/16/23/
29/36 % puis 48 %) ; point haut zp calé par bissection (60 000–900 000 €) ; ajustement final avec poids [1,1,1,0,5,0,0].
**Seul le niveau** des taux est recalé ci-dessous ; les **écarts entre taux** (0,14 ; 0,07 ; 0,0626 ; 0,0763 points…)
et le point plafond 163 424,67 € viennent de cette version antérieure.

### 11.2 Premier calage : déplacement uniforme (W_UNI)

- `W_UNI = [1, 1, 1, 1, 1, 0]` (`ircsg4_modele.py:236`, variable `W_AJ`) : les 5 premiers taux bougent d'autant, le
  plafond de 48 % ne bouge pas.
- `bareme(d) = continu(P0, T0 + d·W_UNI)` (`ircsg4_modele.py:252-253`).
- `cale(cible, lo = −0,03, hi = 0,05)` : 40 itérations ; `m = (lo + hi)/2` ; si `recette(bareme(m)) < cible` alors
  lo = m sinon hi = m ; résultat (lo + hi)/2 (`ircsg4_modele.py:256-260`). La recette est croissante en d.
- Boucle (`ircsg4_modele.py:311-315`) répétée 3 fois : `regle_frais(forfait_seul_500, S)` → `applique_frais` →
  `DFIN = cale(cible(FIN))` → `S = bareme(DFIN)`. Puis `D0 = cale(cible(0))`.

| Grandeur | Valeur |
|---|---|
| DFIN (cible(FIN) = 237,45306) | −0,00066754 (−0,067 point) |
| TT5 = T0 + DFIN·W_UNI | 0,0140490 / 0,1540490 / 0,2240490 / 0,2866907 / 0,3629778 / 0,48 |
| recette(S5) | 237,45306 = cible(FIN) ✓ |
| D0 (cible(0) = 236,40806) | −0,00142679 (−0,143 point) ; recette(S0) = 236,40806 ✓ |
| recette au barème de départ S3 = continu(P0, T0) | 238,37184 |

### 11.3 Exploration « progressivité » (sans effet sur le résultat final)

`cale_zp(F)` (`ircsg4_modele.py:368-373`) : bissection sur le point plafond zp ∈ [P0[5] = 163 424,67 ; 5e6], 50
itérations, barème `design(zp) = continu(P0[:5] + [zp], TT5)` ; si `recette(design(m)) > cible(F)` alors lo = m.
Comme F < 0, la cible dépasse la recette de S5 pour tout zp ≥ 163 424,67 : la bissection reste collée à la borne basse.
Résultats : ZP_EXPLORE = 163 424,6714 et ZP_TOUT = 163 424,6714 (JSON `variante_ecartee_plafond_recule` et
`tout_sur_progressivite` : écart de taux moyen Smic–200 k€ 28,28 points). Variantes « pour atteindre » un écart de
taux moyen donné (JSON `pour_atteindre`) : 24,0 points → zp = 826 944 €, coût 2,789 Md€ ; 23,5 points →
zp = 2 939 058 €, coût 3,860 Md€.

### 11.4 Minimum vieillesse (ASPA) (`ircsg4_modele.py:344-361`)

Paramètres : `ASPA_PLAF = 12 411,44 €` (plafond 2025) ; `ASPA_ALLOC = 752 800` (DREES, MS 2025, fiche 28) ;
`ASPA_RECOURS = 0,5` (DREES, fin 2016). Formules (barème S5) :
- `stock = 752 800 × moyenne(T(ps))/1e9`, ps = 401 pensions également espacées de 0 à 12 411,44 € (H : pension propre
  uniforme) ;
- `ent = Σ_{retraités seuls} w·max(12 411,44 − (pz − T(pz)), 0)·[pz > 12 411,44]/1e9` (pz = ZNR) ;
- `central = stock + 0,5·ent` ; `bas = 0,9·stock + 0,5·ent` ; `haut = 1,1·stock + ent`.

| Grandeur | Valeur (Md€) | Contrôle |
|---|---|---|
| stock | 0,206910 | impôt moyen par allocataire = 0,206910e9/752 800 = 274,9 € |
| entrants à plein recours | 0,009630 | |
| central | 0,211725 | 0,206910 + 0,5 × 0,009630 = 0,211725 ✓ |
| bas / haut | 0,191034 / 0,237231 | |

### 11.5 Calage final « bas et milieu » (W_BM)

- `W_BM = [1, 1, 1, 1, 0,5, 0]` (`ircsg4_modele.py:395`) : les taux à 0, 1, 1,5 et 2 Smic bougent de e, celui de
  3,5 Smic de e/2, le plafond de 48 % ne bouge pas.
- `bm(e) = continu(P0, TT5 − e·W_BM)` (`ircsg4_modele.py:399-400`).
- Bissection : lo = −0,05, hi = 0,05, **45 itérations** ; `m = (lo + hi)/2` ; si `recette(bm(m)) > cible(F_BAR)`
  alors lo = m sinon hi = m ; `E_BM = (lo + hi)/2` (`ircsg4_modele.py:403-407`). La recette décroît en e.
- `S = bm(E_BM)` ; `TT = TT5 − E_BM·W_BM` ; `P_FIN = P0` ; `FIN = F_BAR` (`ircsg4_modele.py:408-412`).

| Grandeur | Valeur |
|---|---|
| cible(F_BAR) | 237,66478208398587 |
| E_BM | −0,000161432 (le barème **monte** de 0,016 point) |
| recette(S) | 237,6647820839856 (écart à la cible 2,6e-13) ✓ |

### 11.6 Barème final

| k | Point (€) | Taux T0 (départ) | TT5 (après W_UNI) | **TT (final)** | Affiché | Contrôle |
|---|---|---|---|---|---|---|
| 0 | 0 | 0,0147166 | 0,0140490 | **0,0142105** | 1,42 % | 0,0140490 + 0,000161432 = 0,0142105 ✓ |
| 1 | 19 176,48 | 0,1547166 | 0,1540490 | **0,1542105** | 15,42 % | |
| 2 | 28 764,72 | 0,2247166 | 0,2240490 | **0,2242105** | 22,42 % | |
| 3 | 38 352,96 | 0,2873583 | 0,2866907 | **0,2868522** | 28,69 % | |
| 4 | 67 117,68 | 0,3636453 | 0,3629778 | **0,3630585** | 36,31 % | 0,3629778 + 0,5 × 0,000161432 ✓ |
| 5 | 163 424,6714 | 0,48 | 0,48 | **0,48** | 48 % | |

Impôt d'une personne seule (exécution, `S = continu(P_FIN, TT)`) :

| z (€) | T(z) (€) | taux marginal | Contrôle à la main |
|---|---|---|---|
| 18 676,48 | 1 538,67 | 15,056 % | |
| 19 176,48 | 1 614,86 | 15,421 % | 19 176,48 × (0,0142105 + 0,1542105)/2 = 19 176,48 × 0,0842105 = 1 614,86 ✓ |
| 30 000 | 3 711,00 | 23,228 % | 1 614,86 + 9 588,24 × 0,1892105 (= 1 814,20) + [1 235,28 × 0,2242105 + ½ × 6,5332e-6 × 1 235,28²] (= 276,96 + 4,98) = 3 711,00 ✓ ; tm = 0,2242105 + 6,5332e-6 × 1 235,28 = 0,232281 ✓ |
| 50 000 | 9 399,82 | 31,771 % | |
| 100 000 | 27 821,06 | 40,299 % | |
| 200 000 | 73 378,77 | 48,000 % | |

Écart de taux moyen T(200 000)/200 000 − T(19 176,48)/19 176,48 : JSON `ecart_taux_moyen_smic_200k` = 28,27 points
(droit actuel 26,78) ; contrôle : 36,689 % − 8,421 % = 28,268 ✓. Ce calcul porte sur l'impôt du nouveau barème
seul ; le JSON `progressivite` donne 26,78 → 28,33 sur l'ensemble « charge actuelle → nouvelle ».

Le relèvement de 0,016 point s'explique ainsi : le premier calage (W_UNI) tient cible(FIN) = 237,453 ; le second doit
tenir 237,665 (+0,212 d'ASPA), donc monter les taux bas.

---

## 12. Nouvel impôt d'un foyer (`ircsg_modele.py:82-110`, `modele_purs.py:288-308`)

**Règle « franchise » (scénario central).** Options : `N.options(fe = FE_DEFAUT)` → `R.options(fe = 4 700)` :
`F = 0, abat_pens = 0, Fp = 0, fam = "franchise", fe = 4 700, qc_plafond = 0, per = True` (`ircsg_modele.py:82-85`,
`ircsg3_modele.py:149-154`). `FE_DEFAUT = parametres.json["franchise_enfant"] = 4 700` (repli 6 000 si le fichier
manquait).

Pour un type (groupe g, parts sh_j, k enfants) en un point :
1. `zs_j = sh_j·(ZNG[g] − DED)` avec DED = M.DED_PER = DED_PER0 + dp pour les actifs (épargne retraite + forfait de
   500 € moyen du point, §8.4), 0 pour les retraités (`modele_purs.py:288-304`).
2. `tax_j = max(zs_j, 0)`.
3. Si k > 0 et fe > 0 : l'adulte `haut = argmax_j zs_j` (pour une personne seule : l'unique adulte) reçoit
   `tax_haut = max(tax_haut − 4 700·k, 0)` (`ircsg_modele.py:98-100`). **La franchise est perdue pour la part qui dépasse
   le revenu de cet adulte** (pas de report sur le conjoint).
4. Impôt du foyer = Σ_j T(tax_j) ; taux marginal de chaque adulte tm(tax_j) (`ircsg_modele.py:99-110`).
5. Pas de quotient conjugal ni familial, pas de décote, pas de CEHR, pas de CSG séparée.

Concubins : déclarants seuls (parts [1,0]) avec k enfants : la franchise s'applique à leur revenu. Le second parent
(non modélisé) n'existe pas dans le modèle.

`recette(sched, o) = Σ_types Σ_points w·impot_adultes(...)/1e9` (`modele_purs.py:307-309`).


---

## 13. Effets par foyer : nouveau système, niches, net (`ircsg4_modele.py:424-470`)

### 13.1 Formules

Pour chaque type et chaque point (€ par foyer et par an ; + = le foyer paie plus) :

```
NEW    = R.impot_adultes(*S, O, *M.adultes(g, parts, O), k)[0]       nouvel impôt (barème final S)      :424
_c     = 3 %·max(min(ZNG, 500 000) − 250 000, 0) + 4 %·max(ZNG − 500 000, 0)                           :426-427
CEHR_I = _c × CEHR_BAR·1e9/Σ(w·_c)                                   CEHR actuelle des revenus du barème :428-429
GAIN   = NEW − SIMF + FREX − CEHR_I                                   « gain du nouveau système »        :430
PERTE  = SUPP + HSUP                                                  valeur des niches supprimées       :431
NET    = GAIN + PERTE                                                                                    :432
```

Remarque : CEHR_I applique les seuils d'une personne seule (250 000 / 500 000 €) au revenu **du foyer** ZNG (couples
compris), puis est calée sur CEHR_BAR = 0,5966 ; la répartition diffère donc de celle de §5 (qui distinguait couples
et personnes seules).

### 13.2 Valeurs agrégées (Md€)

| Grandeur | Tous | Actifs | Retraités |
|---|---|---|---|
| Σ NEW | 237,6648 | | |
| Σ CEHR_I | 0,5966 | 0,5792 | 0,0174 |
| Σ GAIN | | −22,1495 | +3,2968 |
| Σ PERTE | | +13,6613 | +6,4481 |
| **Σ NET** | **+1,2567** | **−8,4881** | **+9,7449** |
| NETX1 = NET + CEHR_I | | −7,9090 | +9,7623 |
| NETX0 (barème S0 sans financement, hors CEHR) | | −8,7855 | +9,3821 |

### 13.3 Contrôles

- Σ NET = Σ NEW − Σ SIMF + Σ FREX − Σ CEHR_I + Σ SUPP + Σ HSUP = 237,6648 − 258,4463 + 2,5254 − 0,5966 + 16,8262 +
  3,2832 = 1,2567 ✓ = −F_BAR (le bloc rend 1,045 + 0,212 d'ASPA).
- Identité : comme SIMF = OBS + FREX + SUPP + GARD + KEPT + UNEX,
  `NET = NEW − OBS − GARD − KEPT − UNEX − CEHR_I + HSUP` ; Σ : 237,6648 − 226,8440 − 1,0270 − 3,7064 − 7,5174 − 0,5966 +
  3,2832 = 1,2566 ✓.
- Actifs + retraités : −8,4881 + 9,7449 = 1,2568 ✓.
- Moyennes par foyer : actifs −8,4881e9/27 576 588 = −307,8 € ✓ ; retraités 9,7449e9/14 058 671 = +693,2 € ✓ ;
  « 9,7 Md€ » des retraités = Σ NET retraités ✓.

### 13.4 Moyennes par catégorie (€ par foyer et par an ; JSON `moyennes_categories`, identiques à l'exécution)

| Catégorie (filtre du code, `ircsg4_modele.py:443-454`) | Foyers (M) | GAIN | PERTE | NET |
|---|---|---|---|---|
| Tous les foyers | 41,635 | −452,8 | +483,0 | +30,2 |
| Actifs (g = A) | 27,577 | −803,2 | +495,4 | **−307,8** |
| Retraités (g = R) | 14,059 | +234,5 | +458,7 | **+693,2** |
| Actifs seuls sans enfant (A, famille « seuls ») | 13,787 | −712,7 | +271,3 | −441,5 |
| Couples d'actifs sans enfant (A, « couples0 ») | 3,745 | −516,8 | +718,6 | +201,8 |
| Couples, 1 enfant | 2,441 | −908,2 | +934,7 | +26,5 |
| Couples, 2 enfants | 2,166 | −1 302,2 | +922,6 | −379,6 |
| Couples, 3 enfants ou plus | 1,004 | −1 251,9 | +896,3 | −355,6 |
| Couples à un seul revenu (A, nom se termine par « _1.0 ») | 1,403 | +2 348,8 | +842,2 | +3 191,1 |
| « Parents isolés » (famille « parents_isoles » = vrais parents isolés 1,965 M **+ concubins 2,468 M**) | 4,433 | −923,1 | +462,3 | −460,8 |
| Retraités seuls | 10,365 | +99,5 | +353,9 | +453,4 |
| Couples de retraités | 3,694 | +613,3 | +752,5 | +1 365,9 |

### 13.5 Par décile de foyers (Q, au sens de Z) (JSON `deciles`)

| Décile | GAIN | PERTE | NET | Part d'actifs |
|---|---|---|---|---|
| 1 | −76,3 | +96,5 | +20,3 | 0,546 |
| 2 | −135,7 | +102,7 | −33,0 | 0,547 |
| 3 | −175,1 | +118,2 | −56,9 | 0,587 |
| 4 | −360,1 | +157,3 | −202,8 | 0,698 |
| 5 | −451,5 | +343,5 | −108,0 | 0,690 |
| 6 | −539,7 | +393,9 | −145,8 | 0,688 |
| 7 | −528,1 | +424,1 | −104,0 | 0,668 |
| 8 | −661,7 | +469,4 | −192,2 | 0,659 |
| 9 | −666,6 | +747,4 | +80,8 | 0,731 |
| 10 | −920,2 | +1 938,0 | +1 017,8 | 0,807 |

Taux effectifs moyens par décile, niches comprises (impôt/revenu après cotisations, JSON `progressivite`) :
aujourd'hui → nouveau : D1 4,84 → 5,83 ; D2 4,87 → 4,46 ; D3 5,68 → 5,34 ; D4 7,23 → 6,29 ; D5 10,20 → 9,78 ;
D6 10,93 → 10,45 ; D7 12,49 → 12,21 ; D8 13,13 → 12,72 ; D9 15,26 → 15,39 ; D10 21,47 → 22,35 (%).

---

## 14. Cascade « où vont les recettes » (`ircsg3_cascade.py:27-133`, appelée par `ircsg4_modele.py:536`)

### 14.1 Algorithme exact

`C.cascade(S, O, fe = 4 700)` :
1. `obs = M.CURT` ; « observé » = Σ w·obs.
2. `prev = charges({})` (tous drapeaux du droit actuel, `DR.charge` par type) ; marche « niches » = Σ w·(prev − obs).
3. Pour chaque étape i de ETAPES[1:] (ordre fixe) : on **ajoute** son drapeau aux précédents, `cur = charges(fl)`,
   marche = Σ w·(cur − prev), `prev = cur`. Drapeaux : abatpen=False ; age=False ; csg_reduit=False ; conjugal=False ;
   qf=False ; csg_ded=False ; forfait=False.
4. CEHR : −CEHR_BAR ; invalidité : −Σ GARDES (constantes, pas de simulation).
5. Franchise : `cur = charges(fl_tous, fe = 4 700)` : la franchise est ajoutée aux « frais réels » de l'adulte au
   revenu le plus élevé (`_foyer`, `ircsg3_cascade.py:73-76`) ; marche = Σ w·(cur − prev), **évaluée au barème
   actuel individualisé** (0/11/30/41/45 %, décote individuelle, CSG 9,7 % pour tous).
6. Barème : `nv = R.impot_adultes(S, O, ...)` (= NEW) ; marche = Σ w·(nv − cur).
7. Net = Σ w·(nv − obs) (hors CEHR et invalidité).

Dans `_foyer` (`ircsg3_cascade.py:63-77`), pour un actif : adultes `("A", sh·ZNA, R_A, PFORF, (PCHO_B, T_CHO, D_CHO))`,
frais réels `sh·N.FR`, épargne retraite `sh·DED_PER0` déduite à **toutes** les étapes. Au moment où la cascade est
appelée, `N.FR = dp` (forfait moyen de 500 € par salarié, §8.4) : l'étape libellée « Forfait de 10 % (frais réels
gardés) » (`ircsg3_cascade.py:34`) remplace en fait l'abattement de 10 % par **le forfait de 500 €** ; les frais réels
ne sont pas gardés.

### 14.2 Valeurs (Md€ 2025 ; exécution = JSON `cascade_brute`)

| Étape | Total | Actifs | Retraités | 1 % du haut | Cumul |
|---|---|---|---|---|---|
| Charge observée | 226,8440 | 177,1856 | 49,6585 | | 226,8440 |
| Niches (SIMF − OBS) | +31,6022 | +22,1732 | +9,4291 | +3,7492 | 258,4463 |
| Abattement de 10 % des pensions | +7,3274 | 0 | +7,3274 | +0,0722 | 265,7737 |
| Abattement des personnes âgées | +0,5874 | 0 | +0,5874 | 0 | 266,3611 |
| CSG des retraités alignée | +7,5467 | 0 | +7,5467 | +0,0518 | 273,9078 |
| Fin du quotient conjugal | +13,1828 | +9,2000 | +3,9828 | +1,6369 | 287,0906 |
| Fin du quotient familial | +14,8214 | +14,8214 | 0 | +0,7987 | 301,9120 |
| Fin de la CSG déductible | +24,0297 | +17,6770 | +6,3526 | +3,1316 | 325,9417 |
| « Forfait de 10 % (frais réels gardés) » = passage au forfait de 500 € | +20,5715 | +20,5715 | 0 | +2,3225 | 346,5132 |
| Franchise de 4 700 € par enfant | −13,7752 | −13,7752 | 0 | −0,7637 | 332,7380 |
| Passage au nouveau barème | −95,0732 | −72,5905 | −22,4827 | −8,0879 | 237,6648 |
| **Net (nouveau − observé)** | **+10,8207** | −1,9226 | +12,7433 | +2,9114 | |
| CEHR absorbée (hors cumul) | −0,5966 | | | | |
| Invalidité-dépendance gardées (hors cumul) | −1,0270 | | | | |

Contrôles :
- 226,8440 + 31,6022 + 7,3274 + 0,5874 + 7,5467 + 13,1828 + 14,8214 + 24,0297 + 20,5715 − 13,7752 − 95,0732 = 237,6647 ✓
  = Σ NEW = recette(S).
- Net = 237,6648 − 226,8440 = 10,8208 ✓.
- Actifs : 22,1732 + 9,2000 + 14,8214 + 17,6770 + 20,5715 − 13,7752 − 72,5905 = −1,9226 ✓.
- Retraités : 9,4291 + 7,3274 + 0,5874 + 7,5467 + 3,9828 + 6,3526 − 22,4827 = 12,7433 ✓.
- Le net de la cascade (+10,82) diffère du net distributif (+1,26) : le net de la cascade compare au **observé**, sans
  retirer GARD, KEPT, UNEX ni CEHR, ni ajouter HSUP : 10,8208 − 1,0270 − 3,7064 − 7,5174 − 0,5966 + 3,2832 = 1,2566 ✓.

### 14.3 Regroupement publié (SRC, `ircsg4_modele.py:538-550`)

| Ligne SRC | Formule | Valeur (Md€) |
|---|---|---|
| vraies_niches | SUPP + HORS_MD | 16,8262 + 3,2832 = **20,1094** |
| alignement_pensions | abatpen + age + csg_ret | 7,3274 + 0,5874 + 7,5467 = **15,4616** |
| unite_fiscale | conjugal | **13,1828** |
| technique_csg_deductible | csg_ded | **24,0297** |
| technique_frais | forfait + FREX | 20,5715 + 2,5254 = **23,0969** |
| quotient_familial_vers_franchise | qf + franchise | 14,8214 − 13,7752 = **1,0462** |
| cehr_absorbee | −CEHR_BAR | **−0,5966** |
| financement_externe | FIN_TOT | **−1,045** |
| aspa_nette | −ASPA central | **−0,2117** |
| bareme | −Σ des lignes précédentes | **−95,0732** |
| solde | | 0 |

Contrôle : la ligne « barème » de SRC (solde) égale la marche « barème » de la cascade à 3e-13 près. Ce n'est pas une
coïncidence : l'égalité équivaut à Σ NET = −F_BAR (§13.3), car (cascade) barème = 10,8208 − (31,6022 + … − 13,7752) et
SRC remplace 31,6022 (RES) par SUPP + HSUP + FREX, et ajoute −0,5966 − 1,045 − 0,2117.

### 14.4 Passage aux tableaux publiés (`note8p/calculs/figure_bilan_v5.py`, `note8p/sorties/bilan_v5.json`, `tableaux/tab2.tex`)

`figure_bilan_v5.py:45` fixe en dur `GIR = 0,894` (Girardin), `AGE_VM = 0,419` (abattement d'âge, Voies et moyens),
`CSG_ABAT = 1,33` (part de l'abattement de 10 % réattribuée à la CSG). Lignes de `bilan_v5.json` (bloc « Nouvel impôt
sur le revenu ») :

| Ligne publiée (tab2 / bilan) | Formule | Valeur | tab2 |
|---|---|---|---|
| Niches (7 lignes) | SUPP + HSUP − GIR = 20,1094 − 0,894 | 7,029 + 2,457 + 2,212 + 2,204 + 1,799 + 1,274 + 2,2404 = 19,2154 | +19,2 |
| Retraités : abattement 10 % | abatpen − 1,33 | 5,9974 | |
| Retraités : CSG alignée | csg_ret + 1,33 | 8,8767 | |
| Retraités : âge | AGE_VM | 0,419 | |
| (somme pensions) | | 15,2931 | +15,3 |
| Forfait de 500 € | technique_frais | 23,0969 | +23,1 |
| CSG déductible | | 24,0297 | +24,0 |
| Quotient conjugal | | 13,1828 | +13,2 |
| Quotient familial | | 14,8214 | +14,8 |
| Franchise | | −13,7752 | −13,8 |
| Barème | | −95,0732 | −95,1 |
| ASPA + CEHR | −(0,2117 + 0,5966) | −0,8083 | −0,8 |
| **Sous-total** | | **−0,0174** | « 0,0 » |

Le sous-total n'est pas nul : le barème a été calé pour **rendre 1,045** (FIN), alors que le tableau retire 0,894
(Girardin) et 0,5874 − 0,419 = 0,1684 (âge), soit 1,0624. Écart 1,0624 − 1,045 = 0,0174 : il vient de ce que
`ajustement_droit_2032 = 1,045` a été calculé avec un abattement d'âge modèle de 0,57 (`parametres.json`, note),
alors que le modèle donne maintenant 0,5874.

Les montants publiés pour les retraités dans l'audit (`audit_chiffrages.tex:237` : 6,0 / 8,9 / 0,42) sont ceux de ce
tableau, pas ceux de la cascade (7,33 / 7,55 / 0,59) : la réattribution de 1,33 Md€ et le 0,419 sont des corrections
manuelles non recalculées par le code de la cascade.

---

## 15. Du total 260,2 Md€ au périmètre fusionné 226,8 Md€ (tableau 1)

### 15.1 Chiffres et formules

Tableau 1 (`tableaux/tab1.tex:11-12`, produit par `tableaux_v7.py` → `note8p/sorties/tableaux_v7.json`) :

| Ligne | Valeur (Md€) | Origine |
|---|---|---|
| IR net (Insee, comptes nationaux 2025) | 94,31 | 103,626 − 7,173 − 2,143 = 94,310 (impôt, crédits imputés, crédits restitués) |
| CSG | 156,583 | Insee |
| CRDS | 9,27 | Insee |
| **Total** | **260,163** | 94,31 + 156,583 + 9,27 ✓ |
| dont remplacés (périmètre du modèle) | 226,844 | M.RECETTES["2025"]["total"] = 82,0919 + 137,0715 + 7,6807 ✓ |
| dont maintenus | 33,319 | 260,163 − 226,844 ✓ |

### 15.2 Pont détaillé (audit, `audit_chiffrages.tex:129-145`) et contrôle avec les JSON

| Poste retiré | Md€ | Contrôle |
|---|---|---|
| IR hors barème (PFU, PV, taux proportionnels) | 8,43 | `ircsg6_rapprochement.json` dgfip_2025.hors_bareme = 8,43 ✓ |
| CEHR | 1,39 | dgfip_2025.cehr ✓ (dont 0,5966 sur des revenus du barème, absorbée) |
| CDHR | 0,62 | dgfip_2025.cdhr = 0,623 ✓ |
| Autres | 0,10 | dgfip_2025.autres = 0,103 ✓ |
| Calendrier (encaissé − dû) | 1,67 | 94,31 − 92,641 = 1,669 ✓ (92,641 = total DGFiP 2025) |
| **Sous-total IR** | 12,21 | 94,31 − 82,0919 = 12,218 ✓ |
| CSG du capital (patrimoine 7,44 + placements 10,15) | 17,59 | CCSS 2025 capital 17 590 M€ ✓ |
| Écart Insee / CCSS | 0,06 | 156,583 − (110,670 + 28,259 + 17,590) = 0,064 ✓ |
| CSG sur revenus absents des déclarations | 1,86 | (110,670 + 28,259) − 137,0715 = 1,857 ✓ |
| **Sous-total CSG** | 19,51 | 156,583 − 137,0715 = 19,512 ✓ |
| CRDS hors périmètre | 1,59 | 9,27 − 7,6807 = 1,589 ✓ |
| **Total retiré** | 33,31 | 260,163 − 226,844 = 33,319 ✓ (écart d'arrondi 0,01) |

L'audit (`audit_chiffrages.tex:150`) signale lui-même que la CSG des loyers (environ 3,5 Md€) est retirée dans les
17,59 alors que le modèle fusionne les loyers : la répartition « capital » / « hors déclarations » des 33,3 est
inexacte, mais le total 226,8 n'en dépend pas.

---

## 16. Trajectoire 2027-2040 (`ircsg4_modele.py:553-595`)

### 16.1 Formules

- `MONTEE = {2027: 0,25 ; 2028: 0,5 ; 2029: 0,75}`, 1 ensuite (`ircsg4_modele.py:40`) = λ (part du nouvel impôt).
- `f = PALIERS.get(an, FIN_TOT si an ≥ 2040 sinon 0)` avec `PALIERS = {2029…2039: FIN_TOT}` (`ircsg4_modele.py:343`) :
  f = 0 en 2027-2028, −1,045 ensuite.
- `asp = λ·ASPA_central si f > 0, sinon 0` ; `kf = (f − asp)/(λ·F_BAR)`.
- `ircsg_actifs = λ·((1 − kf)·g0_A + kf·g1_A)` ; idem retraités, avec g0 = Σ NETX0, g1 = Σ NETX1 (§13.2) ;
  CEHR = −λ·CEHR_BAR ; ASPA = −asp ; lignes d'extinction des niches à reports (Girardin, PME) ± λ·manque.
- `ircsg_ecart_calage = −f − Σ(autres lignes)` ; `ircsg_total = Σ lignes = −f` (par construction).
- Barème de l'année : `tm_inter(kf)` = (1 − kf)·taux de S0 + kf·taux de S aux points.

### 16.2 Valeurs (JSON `annuel_final`)

| Année | λ | f | kf | Actifs | Retraités | CEHR | ASPA | Total |
|---|---|---|---|---|---|---|---|---|
| 2027 | 0,25 | 0 | 0 | −2,1964 | +2,3455 | −0,1491 | 0 | 0,0 |
| 2029 | 0,75 | −1,045 | 1,1087 | −5,8603 | +7,3527 | −0,4474 | 0 | +1,045 |
| 2034 | 1 | −1,045 | 0,8315 | −8,0567 | +9,6982 | −0,5966 | 0 | +1,045 |
| 2040 | 1 | −1,045 | 0,8315 | −8,0567 | +9,6982 | −0,5966 | 0 | +1,045 |

Contrôles : kf(2029) = −1,045/(0,75 × −1,25673) = 1,1087 ✓ ; kf(≥ 2030) = −1,045/−1,25673 = 0,8315 ✓ ;
actifs 2040 = 0,1685 × (−8,7855) + 0,8315 × (−7,9090) = −8,0567 ✓ ; retraités = 0,1685 × 9,3821 + 0,8315 × 9,7623 =
9,6982 ✓ ; total = −8,0567 + 9,6982 − 0,5966 = 1,0449 ✓.

**Incohérences.** (1) Comme f < 0, la condition `f > 0` exclut l'ASPA : la trajectoire ne dépense pas les 0,21 Md€
d'ASPA et n'applique pas le barème final (kf = 0,83 au lieu de 1 ; en 2029, kf = 1,11 > 1 : extrapolation au-delà du
barème final). Le régime de croisière de la trajectoire (actifs −8,06, retraités +9,70) diffère donc de la
distribution publiée (actifs −8,49, retraités +9,74). (2) Le texte de l'annexe (`annexe_ircsg.tex:187`) donne une
trajectoire périmée : financement 1,43 (2029) … 5,87 (2040), « actifs −14,4, retraités +9,3, total −5,9 », alors
que le JSON donne actifs −8,06, retraités +9,70, total +1,045.


---

## 17. Variantes franchise / forfait / quotient familial (`note8p/calculs/ircsg8_variantes.py`, tableau 6)

### 17.1 Ce que ça calcule

Huit combinaisons de trois interrupteurs (franchise de 4 700 € par enfant oui/non ; forfait de 500 € oui/non ;
quotient familial oui/non), chacune à recette constante : (a) coût statique au barème central ; (b) déplacement du
barème qui rétablit la recette.

Le script importe `ircsg4_modele` (sortie capturée), puis réécrit les octets de `note8p/sorties/ircsg4*` qu'il avait
lus avant l'import (`ircsg8_variantes.py:27-32`).

### 17.2 Règle de quotient familial (`impot_qf`, `ircsg8_variantes.py:40-52`)

Appliquée **après** la règle individuelle (franchise comprise si elle est active) :
1. `imp, mg, tax = R.impot_adultes(...)` (impôt individuel, franchise sur l'adulte au revenu le plus élevé si fe > 0).
2. Si `o["qf"]` et k > 0 : `haut = argmax_j zs_j` (personne seule : l'unique adulte) ; `seul = (nombre d'adultes du
   type == 1)`.
3. Parts : `parts = 1 + (1 + 0,5·(k − 1))` si seul, `parts = 1 + 0,5·k` si couple (le QF ne porte que sur le revenu du
   parent « haut », compté pour 1 part ; pas de quotient conjugal).
4. Plafond : `cap = PLAF_ISOL + PLAF·(k − 1)` si seul (écrit `PLAF_ISOL + 2·PLAF·0,5·(k − 1)`), `cap = PLAF·k` si couple ;
   PLAF = 1 807 €, PLAF_ISOL = 4 262 € (`PM.P.PLAF`, réécrits par `modele_purs.py:86`).
5. `th` = revenu taxable (après franchise) de l'adulte « haut » ; `gain = min(T(th) − parts·T(th/parts), cap)` ;
   impôt = `imp − gain`. Les taux marginaux `mg` ne sont pas modifiés ; pas de décote.

Exemples de parts : seul (personne seule ou **concubin** ou parent isolé), 1 enfant : 2 parts, plafond 4 262 € ;
2 enfants : 2,5 parts, 6 069 € ; 3 enfants : 3 parts, 7 876 €. Couple, 1 enfant : 1,5 part, 1 807 € ; 2 enfants :
2 parts, 3 614 € ; 3 enfants : 2,5 parts, 5 421 €.

Écarts avec le droit actuel (`ircsg3_droit.py:43-58`, `proposition.py:54-63`) : (i) les **concubins** (2,468 M de
foyers, déclarants seuls sans case T dans le modèle) reçoivent ici la part entière et le plafond de 4 262 € d'un
parent isolé, alors que le simulateur du droit actuel les traite en célibataires (0,5 part par enfant, plafond 1 807 €
par demi-part) ; (ii) à partir du 3e enfant, 0,5 part par enfant au lieu de 1 ; (iii) pas de décote.

### 17.3 Calage de chaque variante (`ircsg8_variantes.py:56-90`)

- `DED_FORFAIT = M.DED_PER` (épargne retraite + forfait moyen dp) ; `DED_SANS = N.DED_PER0` (épargne retraite seule).
- `CIBLE = recette(V.S, V.O) = 237,6647820839856` (scénario central).
- `regle(fr, fo, qf)` : `o = N.options(fe = 4 700 si fr sinon 0)` ; `o["qf"] = qf` ; `M.DED_PER = DED_FORFAIT si fo sinon
  DED_SANS`.
- `rec = recette(V.S, o)` ; coût statique = CIBLE − rec.
- `bm(e) = continu(V.P_FIN, TT − e·W_BM)` avec TT = barème final et W_BM = [1, 1, 1, 1, 0,5, 0].
- Bissection : lo = −0,10, hi = 0,10, 45 itérations ; si `recette(bm(m), o) > CIBLE` alors lo = m sinon hi = m ;
  `e = (lo + hi)/2` ; `deplacement_points = −100·e` ; taux = TT − e·W_BM.

### 17.4 Résultats (JSON `ircsg8.json`, reproduits pour deux lignes)

| Franchise | Forfait | QF | Recette au barème central | Coût statique | Déplacement (points) | Taux 0 / 1 / 1,5 / 2 / 3,5 Smic / plafond (%) |
|---|---|---|---|---|---|---|
| oui | oui | non | 237,664782 | 0,000000 | 0,000000 | 1,42 / 15,42 / 22,42 / 28,69 / 36,31 / 48 |
| oui | oui | oui | 224,757899 | +12,906883 | +0,983874 | 2,40 / 16,40 / 23,40 / 29,67 / 36,80 / 48 |
| oui | non | non | 241,313488 | −3,648706 | −0,274982 | 1,15 / 15,15 / 22,15 / 28,41 / 36,17 / 48 |
| oui | non | oui | 228,114656 | +9,550126 | +0,719569 | 2,14 / 16,14 / 23,14 / 29,40 / 36,67 / 48 |
| non | oui | non | 254,213932 | −16,549150 | −1,197270 | 0,22 / 14,22 / 21,22 / 27,49 / 35,71 / 48 |
| non | oui | oui | 235,962417 | +1,702365 | +0,123110 | 1,54 / 15,54 / 22,54 / 28,81 / 36,37 / 48 |
| non | non | non | 258,105351 | −20,440569 | −1,462303 | **−0,04** / 13,96 / 20,96 / 27,22 / 35,57 / 48 |
| non | non | oui | 239,495401 | −1,830619 | −0,130908 | 1,29 / 15,29 / 22,29 / 28,55 / 36,24 / 48 |

Reproduction (mon exécution) : franchise + forfait + QF : recette 224,757899 ✓ ; sans franchise, avec forfait et QF :
235,962417 ✓. Contrôle des taux : 36,31 + 0,5 × 0,98 = 36,80 ✓.

Décomposition par famille que j'ai calculée (variante franchise + forfait + QF, barème central, Md€) : coût du QF
= couples 7,7940 + vrais parents isolés 2,2667 + concubins 2,8462 = 12,9069 ✓ (= coût statique). Coût de la
franchise au barème final (Σ w·(impôt sans franchise − impôt avec)) : couples 10,7166 + parents isolés 2,5857 +
concubins 3,2468 = 16,5491 ✓ (= −coût de la variante « non / oui / non »). Avec la franchise évaluée au barème
actuel dans la cascade : 13,78 (§14).

Le tableau 6 (`tableaux/tab6.tex`) reprend ces chiffres arrondis (coûts +12,9 / −3,6 / +9,6 / −16,5 / +1,7 / −20,4 /
−1,8 ; déplacements +0,98 / −0,27 / +0,72 / −1,20 / +0,12 / −1,46 / −0,13 ✓) mais n'affiche que les taux aux 4 seuils
1 / 1,5 / 2 / 3,5 Smic (le taux au premier euro, négatif dans la variante non/non/non, n'apparaît pas). Sa note dit
« points ajoutés aux taux jusqu'à 3,5 Smic (moitié au point suivant) » et « une demi-part par enfant chez le parent
qui gagne le plus, avantage plafonné comme aujourd'hui » : le code ajoute les points **jusqu'à 2 Smic, et la moitié à
3,5 Smic** (le point suivant, le plafond, ne bouge pas), et donne une **part entière** au premier enfant de tout
déclarant seul, concubins compris (plafond 4 262 €). `ircsg8.md` décrit correctement les poids (« quatre premiers
points, moitié au cinquième »).

---

## 18. Correspondance avec les chiffres publiés

| Chiffre publié | Où | Valeur du code | Statut |
|---|---|---|---|
| Taux 1,42 / 15,42 / 22,42 / 28,69 / 36,31 / 48 % | `annexe_ircsg.tex:11` | 1,42105 / 15,42105 / 22,42105 / 28,68522 / 36,30585 / 48 | ✓ |
| Points 0 / 19 200 / 28 800 / 38 400 / 67 100 / 163 400 | `annexe_ircsg.tex:9` | 0 / 19 176,48 / 28 764,72 / 38 352,96 / 67 117,68 / 163 424,67 | ✓ (arrondis) |
| Cible 237,66 | `ircsg8.md`, JSON | 237,66478 | ✓ |
| Observé 226,84 | cascade | 226,84404 | ✓ |
| Niches 31,6 ; abatpen 7,33 ; âge 0,59 ; CSG retraités 7,55 ; conjugal 13,18 ; QF 14,82 ; CSG déd. 24,03 ; forfait 20,57 ; CEHR −0,6 ; invalidité −1,03 ; franchise −13,78 ; barème −95,07 | annexe :117 | 31,6022 ; 7,3274 ; 0,5874 ; 7,5467 ; 13,1828 ; 14,8214 ; 24,0297 ; 20,5715 ; −0,5966 ; −1,0270 ; −13,7752 ; −95,0732 | ✓ |
| Écart inexpliqué 7,52 (7,5 ; dont 5,8 au 10e dixième) | annexe :24 | 7,5174 ; D10 5,76 | ✓ |
| Tableau 1 : 94,3 + 156,6 + 9,3 = 260,2 ; 226,8 remplacés ; 33,3 maintenus | `tab1.tex` | 94,31 + 156,583 + 9,27 = 260,163 ; 226,844 ; 33,319 | ✓ |
| Retraités +693 €/foyer, 9,7 Md€ | annexe :135 | +693,16 € ; 9,7449 Md€ | ✓ |
| Actifs −308 €/foyer | annexe :127 | −307,80 € | ✓ |
| Tableau 2 : 19,2 / 15,3 / 23,1 / 24,0 / 13,2 / 14,8 / −13,8 / −95,1 / −0,8 ; solde 0,0 | `tab2.tex` | 19,2154 / 15,2931 / 23,0969 / 24,0297 / 13,1828 / 14,8214 / −13,7752 / −95,0732 / −0,8083 ; solde −0,0174 | ✓ (solde ≠ 0, §14.4) |
| Frais : (a) coût 5,1 ; (b) 6,1 ; 1 000 € 7,4 ; 5 % 8,3 ; franchise 1 000 € 0,6 ; recours faible 3,6 | `annexe_ircsg.tex:97-103` | 5,468 ; 6,450 ; 7,806 ; 8,742 ; 0,797 ; 3,926 (JSON `frais`) | **écart 0,2 à 0,45** |
| Frais : (c) 500 € : coût −6,2 ; +11,6 par rapport à (a) | annexe :104 | −6,150 ; +11,618 | ✓ |
| Progressivité (tableau `tab:ircsg4_prog`) : financement 5,5 / 5,6 / 5,6 / 5,9 / 9,5 / 10,7 ; plafonds 167 700, 176 700, 837 000, 3,0 M€ | annexe :172-181 | financement du barème −1,257 ; plafond 163 424,67 (aucun recul possible, §11.3) ; 24 points : zp 826 944 €, 2,79 Md€ ; 23,5 points : 2 939 058 €, 3,86 Md€ | **périmé** |
| Trajectoire : 1,43 … 5,87 ; actifs −14,4, retraités +9,3, total −5,9 | annexe :187 | f = −1,045 ; actifs −8,06 ; retraités +9,70 ; total +1,045 | **périmé** |
| « barème à recette constante (taux relevés de 0,19 point) » | annexe :187 | D0 = −0,143 point (taux **baissés**) | **périmé** |
| CEHR du barème 0,55 ; recette à tenir 228,5 | audit :133, :147, :245 | 0,5966 ; 228,4676 | 0,55 ≠ 0,597 (228,5 ✓ arrondi) |
| Pensions 6,0 / 8,9 / 0,42 | audit :237 | cascade 7,33 / 7,55 / 0,59 ; tab2 5,997 / 8,877 / 0,419 | voir §14.4 |
| « 17 Md€ de déduction, ce qui correspond à 34 millions de salariés » | audit :238 | 17,572 Md€ ; 35,14 M d'adultes avec salaire > 500 € | 34 ≠ 35,1 |
| « 19,2 » niches | audit :236, tab2 | SRC vraies_niches 20,109 dont Girardin 0,894 retiré à la main | explication §14.4 |
| exceptions5.md : forfait 500 € « +11,6 », « 0,87 point », « financement externe 7,0 Md€ » | `sorties/exceptions5.md:5,16,42` | +11,618 ✓ ; 0,87 non recalculé ; financement actuel −1,045 | contexte périmé |

---

## 19. Approximations et hypothèses non vérifiées

Base et composition des revenus
1. Parts uniformes des « salaires » IRCOM (PART_SAL, PART_GER, PART_CHO) dans toutes les tranches ; les salaires de
   source étrangère (33,0 Md€, 3,57 %) sont retirés uniformément (l'annexe note qu'ils sont en fait concentrés).
2. Facteurs brut/imposable F_SAL 1,20 ; F_GER 1,35 ; F_CHO 1,04 ; F_PENS 1,055 ; F_AUT 1,15 ; et net/imposable 1,082 /
   1,09 / 1,06 / 1,00 / 1,055 : constants par tranche (H).
3. Revenus au PFU : convention « mixte » (moyenne prorata / remplissage par le haut) ; la répartition réelle par
   tranche n'est pas publiée.
4. Part non imposée des bénéfices, loyers et revenus du capital répartie comme le RFR des non-imposés (H) ; tranches
   sous secret statistique (23, 24) traitées comme entièrement imposées.
5. CEHR répartie par tranche avec le RFR moyen et la moyenne des seuils personne seule/couple (`ir_csg.py`), puis
   autrement (part de couples, `ircsg_modele.py`), puis encore autrement (seuils d'une personne seule sur le revenu du
   foyer, `ircsg4_modele.py:426-429`) : trois conventions différentes pour le même 1,39 Md€.
6. CSG des pensions calée à 25,82 au lieu de 25,4 (escalier, §1.3).
7. Points représentatifs : densité en puissance ajustée à la moyenne ; la tranche ouverte (> 9 M€, 695 foyers,
   16,7 Md€ de RFR) est un seul point de 24,0 M€.
8. Charge actuelle proportionnelle au revenu à l'intérieur d'une tranche (CUR = Z × taux moyen de la tranche).
9. Répartition de la charge entre types : rapports OpenFisca de cas-types de 2024 (fichiers non relus).
10. Foyers « purs » actifs ou retraités ; tous les retraités ont 65 ans ou plus ; pas d'enfants chez les retraités ;
    revenus des indépendants et loyers rattachés aux seuls actifs.
11. Part de couples par tranche : logistique de pente 0,6 calée sur 13,05 M (source du 13,05 non indiquée dans le code).
12. PARTAGE (Insee Première 1492, 2011) identique à tous les revenus.
13. Recalage 2025 : IR × F_IR uniforme ; CSG-CRDS des actifs × g_sa = 1,0226 (bouclage) ; part retraités/actifs fixe.

Familles
14. Loi du nombre d'enfants PK (43,5 / 38,6 / 13,1 / 4,8 %) identique à tous les revenus, sans source citée.
15. 43 % des couples ont des enfants (DGFiP Analyses n° 8), mais **tous** ces couples sont pris parmi les couples
    d'actifs (5,61 M sur 9,36 M, soit 60 %) ; part des couples avec enfants identique à tous les revenus.
16. Enfants « restants » (4,42 M) attribués à 2,47 M de déclarants seuls (« concubins ») en même proportion à tous
    les revenus ; le second parent n'est pas représenté ; en droit actuel ils ont le QF d'un célibataire.
17. Charge actuelle des nouveaux types = charge du type d'origine ± différence de charge simulée par `DR`, puis
    recalage par point.

Droit actuel et niches
18. Simulateur simplifié (pas de seuil de recouvrement, pas de CEHR, CSG des pensions de régime stable, abattement
    d'âge pour tous les retraités).
19. Coûts des niches (Voies et moyens 2025) répartis par groupes de RFR du CPO appliqués aux quantiles du modèle ;
    parts retraités par âge (NNLS) ; clés ad hoc pour heures supplémentaires (SAL_A × taux marginal), demi-parts
    (min(IR, 1 100 €) chez les retraités seuls), demi-parts invalides (min(IR, 1 900 €)), épargne salariale
    (SAL_A × (0,5 + Q)), impatriés (1 % du haut), part supprimable de source étrangère (50 %), autres RICI (55 %).
20. L'écart inexpliqué (7,52) est supposé être une erreur du modèle (ajouté à la cible) ; s'il s'agit d'avantages
    réels, la réforme augmente l'impôt d'autant.

Frais
21. Modèle de frais tiré au hasard (graine fixe), calé sur 2 cibles avec 2 paramètres (σ, gt) ; simulé 35,91 contre
    36,12 Md€ et 5,84 contre 5,87 M.
22. Forfait de 500 € réparti comme une moyenne par foyer du point puis au prorata du revenu (541 à 925 € par foyer
    au lieu de 500 € par salarié).
23. Frais réels de la v3 (FR) proportionnels aux revenus d'activité.
24. Épargne retraite (10,8 Md€) déduite par les seuls foyers de la moitié haute, au prorata des revenus d'activité.

Barème et calage
25. Profil du barème (écarts entre taux, plafond 163 424,67 €) hérité de `ircsg3.json` (version antérieure, base
    non corrigée, financement 5,5 Md€) ; seul le niveau est recalé.
26. ASPA : pensions des allocataires uniformes entre 0 et le plafond ; recours 50 % des nouveaux éligibles ; calculée
    au barème S5 et non au barème final.
27. Franchise perdue au-delà du revenu du parent « haut » (pas de transfert au conjoint).
28. Statique : aucune réaction des comportements dans les chiffres de ce document.

Non vérifié par moi
29. Sources primaires (DGFiP, CCSS, Insee, Voies et moyens, CPO, OpenFisca) : seule la cohérence code ↔ commentaire
    est vérifiée.
30. Contenu de `ircsg3.json` (P0/T0) et le script qui l'a produit (non réexécuté) ; `ircsg7_assiette` (sensibilité)
    et `exceptions5` (non réexécutés) ; tableaux CPO (`CPO_T15`, `FICHES`) et `population_par_age` ;
    `marges_openfisca.csv`, `courbes_openfisca.csv`, `couple_retraites_openfisca.csv`.
31. Les cas-types (`cas_types_nets`, Julie) : lus dans le JSON, non recalculés.

---

## 20. Points où le code et les textes (annexe, audit, tableaux) divergent

1. **CSG des pensions** : commentaire et cible 25,4 Md€ (`ir_csg.py:162`) ; modèle 25,8246 (+0,42) car la bissection
   tombe sur un saut de la fonction en escalier (25,8246 → 23,6371 à parts + 1e-6). Rien dans les textes ne le dit.
2. **Libellé de l'étape « forfait »** : « Forfait de 10 % (frais réels gardés) » (`ircsg3_cascade.py:34`, JSON
   `cascade_brute`, `annexe_ircsg.tex:117` « fin du forfait de 10 % (frais réels gardés) +20,6 ») alors que l'étape
   passe de l'abattement de 10 % au forfait de 500 € (N.FR = dp), sans frais réels. Le docstring de la cascade
   (`ircsg3_cascade.py:15` « fin du forfait de 10 %, frais réels déductibles ») est aussi périmé.
3. **Forfait de 500 € « par salarié »** (annexe :7, :104 ; audit :238) : le code donne 17,57 Md€ = 500 € × 35,14 M
   d'adultes, mais chaque foyer reçoit la moyenne de son point (541 à 925 €) répartie au prorata du revenu. L'audit
   écrit « 34 millions de salariés » (35,14 dans le code).
4. **Tableau 2 non soldé** : somme −0,0174 Md€ affichée « 0,0 » ; cause : `ajustement_droit_2032 = 1,045` calculé
   avec un abattement d'âge de 0,57, contre 0,5874 dans le modèle actuel (§14.4). Les montants « retraités » du
   tableau 2 et de l'audit (6,0 / 8,9 / 0,42) reposent sur des constantes en dur (`figure_bilan_v5.py:45` :
   1,33 et 0,419), pas sur la cascade (7,33 / 7,55 / 0,59).
5. **CEHR du barème** : audit 0,55 (`audit_chiffrages.tex:133,147,245`), code 0,5966.
6. **Trajectoire** : texte de l'annexe (`annexe_ircsg.tex:187`) périmé (financement 1,43 → 5,87 Md€ ; croisière
   actifs −14,4, retraités +9,3, total −5,9 ; « taux relevés de 0,19 point » à recette constante) ; JSON : f = −1,045
   chaque année dès 2029 ; croisière actifs −8,06, retraités +9,70, CEHR −0,60, total +1,045 ; barème à recette
   constante −0,143 point. Dans le code, l'ASPA (0,21) est exclue de la trajectoire dès que f < 0 et le barème de
   croisière est un mélange kf = 0,83 du barème final (1,11 en 2029, au-delà du barème final).
7. **Tableau de progressivité** (`annexe_ircsg.tex:172-181`) périmé : financements 5,5 à 10,7 Md€ et plafonds
   167 700 / 176 700 / 837 000 / 3,0 M€ ; JSON actuel : plafond inamovible à 163 424,67 (financement négatif) ;
   pour 24 points, zp = 826 944 € et 2,79 Md€ ; pour 23,5 points, zp = 2 939 058 € et 3,86 Md€. La description
   `final.description` du JSON (« financement externe de 7,0 Md€ … ASPA 0,3 Md€ ») est aussi périmée.
8. **Tableau des frais** (`annexe_ircsg.tex:97-103`) : colonne « Coût » périmée de 0,2 à 0,45 Md€ (5,1 / 6,1 / 7,4 /
   8,3 / 0,6 / 3,6 contre 5,47 / 6,45 / 7,81 / 8,74 / 0,80 / 3,93 dans le JSON `frais`), alors que les colonnes
   « Recette / (a) » et la ligne retenue (−6,2 ; +11,6) concordent.
9. **Tableau 6 / quotient familial** : la note du tableau décrit mal les poids (points ajoutés « jusqu'à 3,5 Smic,
   moitié au point suivant » ; code : jusqu'à 2 Smic, moitié à 3,5 Smic) et la règle (« demi-part par enfant ») ; le
   code donne la part entière et le plafond 4 262 € des parents isolés à tous les déclarants seuls avec enfants, dont
   2,47 M de concubins (2,85 Md€ des 12,91 Md€ de coût du QF), 0,5 part seulement à partir du 3e enfant, sans décote.
   La variante non/non/non a un taux au premier euro de −0,04 %, non affiché.
10. **Annexe : « La refonte est neutre (aucun financement externe) »** (`annexe_ircsg.tex:15`) : le code calibre sur
    F = −1,045 − 0,212 (le bloc rend 1,257 Md€, dont 0,212 dépensés en ASPA) ; la phrase suivante (« elle récupère
    seulement 1,0 Md€ ») est compatible avec le code.
11. **Écart inexpliqué** : décrit comme « IR au barème net modèle 89,1 contre 82,1 » (annexe :21) ; le code et
    `ircsg6` donnent IR 6,99 + CSG 0,53 = 7,52 : ✓ ; mais `note8p/sorties/ircsg6_rapprochement.md:24` écrit encore « ce bloc est sous-estimé d'environ
    20 Md€ » (indépendants et loyers) alors que la même ligne donne 113,9 calculés contre 113,9 déclarés (écart +0,0) :
    phrase antérieure au calage.
12. **Catégorie « parents isolés »** des moyennes (4,43 M de foyers) : contient 2,47 M de concubins (l'annexe :134
    le précise ; d'autres textes peuvent ne pas le dire — non vérifié dans tout le corpus).
13. **Docstrings périmés** : `ircsg4_cas.py:5` mentionne une franchise de 6 000 € (le code utilise FE_DEFAUT = 4 700) ;
    `ircsg_modele.py:35` commente « 229,9 Md€ » pour CIBLE_MODELE (226,84) ; `ircsg3_cascade.py:4-5` « 229,9 Md€ » ;
    `ircsg4_donnees.py:108` « résidu 27,1 Md€ » (31,60) ; commentaire de `ircsg4_modele.py:325` « version finale :
    7,0 Md€ de financement externe » (−1,045).
14. **Origine du barème** : l'annexe présente un barème « calibré pour que la fusion soit à recette constante » ; le
    code ne cale que le niveau (deux bissections), la forme (écarts de taux, plafond) vient d'une version antérieure
    figée dans `ircsg3.json`.


---

## Annexe A — Types de foyers

Dans les annexes A et B, générées par script, le séparateur décimal est le point (et non la virgule du texte).


**Tableau T5 — Les 34 types de foyers finaux (après `ircsg3_modele._types_familles`)**

Colonnes : nom ; groupe (A actifs, R retraités) ; famille (catégorie utilisée par la cascade et `CATS`) ; poids total (foyers) ; parts de revenu des adultes ; enfants ; charge actuelle 2025 totale du type (Md€ = Σ poids·CURT).

| type | groupe | famille | foyers | parts | enfants | charge 2025 (Md€) |
|---|---|---|---|---|---|---|
| seul | A | seuls | 13 787 024 | 1.00 | 0 | 61.6057 |
| concubin_1e | A | parents_isoles | 1 073 495 | 1.00 | 1 | 4.0903 |
| concubin_2e | A | parents_isoles | 952 572 | 1.00 | 2 | 3.2121 |
| concubin_3e | A | parents_isoles | 323 282 | 1.00 | 3 | 0.9253 |
| concubin_4e | A | parents_isoles | 118 455 | 1.00 | 4 | 0.3084 |
| parent_isole_1e | A | parents_isoles | 854 922 | 1.00 | 1 | 3.1098 |
| parent_isole_2e | A | parents_isoles | 758 621 | 1.00 | 2 | 2.5519 |
| parent_isole_3e | A | parents_isoles | 257 459 | 1.00 | 3 | 0.7775 |
| parent_isole_4e | A | parents_isoles | 94 336 | 1.00 | 4 | 0.2685 |
| couple0_1.0 | A | couples0 | 561 738 | 1.00/0.00 | 0 | 6.4466 |
| couple1e_1.0 | A | couples2 | 366 150 | 1.00/0.00 | 1 | 3.9522 |
| couple2e_1.0 | A | couples2 | 324 906 | 1.00/0.00 | 2 | 3.2990 |
| couple3e_1.0 | A | couples2 | 110 266 | 1.00/0.00 | 3 | 1.0103 |
| couple4e_1.0 | A | couples2 | 40 403 | 1.00/0.00 | 4 | 0.3424 |
| couple0_0.88 | A | couples0 | 449 391 | 0.88/0.12 | 0 | 5.1573 |
| couple1e_0.88 | A | couples2 | 292 920 | 0.88/0.12 | 1 | 3.1618 |
| couple2e_0.88 | A | couples2 | 259 925 | 0.88/0.12 | 2 | 2.6392 |
| couple3e_0.88 | A | couples2 | 88 213 | 0.88/0.12 | 3 | 0.8082 |
| couple4e_0.88 | A | couples2 | 32 322 | 0.88/0.12 | 4 | 0.2739 |
| couple0_0.7 | A | couples0 | 1 198 375 | 0.70/0.30 | 0 | 13.7528 |
| couple1e_0.7 | A | couples2 | 781 121 | 0.70/0.30 | 1 | 8.4314 |
| couple2e_0.7 | A | couples2 | 693 132 | 0.70/0.30 | 2 | 7.0379 |
| couple3e_0.7 | A | couples2 | 235 234 | 0.70/0.30 | 3 | 2.1552 |
| couple4e_0.7 | A | couples2 | 86 193 | 0.70/0.30 | 4 | 0.7303 |
| couple0_0.55 | A | couples0 | 1 535 418 | 0.55/0.45 | 0 | 17.6207 |
| couple1e_0.55 | A | couples2 | 1 000 811 | 0.55/0.45 | 1 | 10.8027 |
| couple2e_0.55 | A | couples2 | 888 076 | 0.55/0.45 | 2 | 9.0173 |
| couple3e_0.55 | A | couples2 | 301 394 | 0.55/0.45 | 3 | 2.7614 |
| couple4e_0.55 | A | couples2 | 110 434 | 0.55/0.45 | 4 | 0.9358 |
| retraite_seul | R | seuls | 10 365 092 | 1.00 | 0 | 26.9462 |
| retraite_couple_1.0 | R | couples0 | 554 037 | 1.00/0.00 | 0 | 3.4068 |
| retraite_couple_0.88 | R | couples0 | 443 229 | 0.88/0.12 | 0 | 2.7255 |
| retraite_couple_0.7 | R | couples0 | 1 181 945 | 0.70/0.30 | 0 | 7.2679 |
| retraite_couple_0.55 | R | couples0 | 1 514 367 | 0.55/0.45 | 0 | 9.3120 |
| **Σ** | | | 41 635 259 | | | 226.8440 |

**Tableau T5 bis — Les 15 types d'origine (`synthese/modele_purs.py:148-156`), avant éclatement en familles**

| type | groupe | famille | foyers | parts | enfants | charge 2025 (Md€) |
|---|---|---|---|---|---|---|
| seul | A | seuls | 16 254 828 | 1.00 | 0 | 72.2148 |
| parent_isole | A | parents_isoles | 1 965 339 | 1.00 | 1 | 6.6790 |
| couple0_1.0 | A | couples0 | 200 864 | 1.00/0.00 | 0 | 2.3292 |
| couple2_1.0 | A | couples2 | 1 202 600 | 1.00/0.00 | 2 | 12.4146 |
| couple0_0.88 | A | couples0 | 160 691 | 0.88/0.12 | 0 | 1.8633 |
| couple2_0.88 | A | couples2 | 962 080 | 0.88/0.12 | 2 | 9.9317 |
| couple0_0.7 | A | couples0 | 428 509 | 0.70/0.30 | 0 | 4.9689 |
| couple2_0.7 | A | couples2 | 2 565 546 | 0.70/0.30 | 2 | 26.4845 |
| couple0_0.55 | A | couples0 | 549 027 | 0.55/0.45 | 0 | 6.3664 |
| couple2_0.55 | A | couples2 | 3 287 106 | 0.55/0.45 | 2 | 33.9332 |
| retraite_seul | R | seuls | 10 365 092 | 1.00 | 0 | 26.9462 |
| retraite_couple_1.0 | R | couples0 | 554 037 | 1.00/0.00 | 0 | 3.4068 |
| retraite_couple_0.88 | R | couples0 | 443 229 | 0.88/0.12 | 0 | 2.7255 |
| retraite_couple_0.7 | R | couples0 | 1 181 945 | 0.70/0.30 | 0 | 7.2679 |
| retraite_couple_0.55 | R | couples0 | 1 514 367 | 0.55/0.45 | 0 | 9.3120 |
| **Σ** | | | 41 635 259 | | | 226.8440 |


---

## Annexe B — Tableaux par tranche de RFR (exécution du 16/12/2026)

Les 25 lignes sont les tranches de l'IRCOM 2024 dans l'ordre du fichier ; la ligne Σ donne les totaux (vide pour les
grandeurs moyennes ou les taux). Montants en Md€ de 2024 sauf mention. Ces tableaux suffisent à refaire les calculs
des §1 à §5 au niveau des tranches (les calculs par point demandent en plus la loi des points, §1.2 point 13).


**Tableau T1 — Entrées IRCOM 2024 par tranche (Md€ sauf foyers, € pour a, b, moy)**

Source des colonnes : `donnees/ircom_national_revenus2024.csv` lu par `ir_csg/ir_csg.py:173-180` ; moy = rfr·1e9/foyers (`ir_csg.py:217`).

| # | tranche | a | b | foyers | rfr | sal_ircom | pens_ircom | moy | npts |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 à 10 000 | 0 | 10000 | 8065610 | 27.8872 | 18.4069 | 16.7880 | 3457.5 | 60 |
| 1 | 10 001 à 12 000 | 10001 | 12000 | 1583513 | 17.4496 | 10.8102 | 9.6878 | 11019.5 | 60 |
| 2 | 12 001 à 15 000 | 12001 | 15000 | 2599052 | 35.0985 | 23.2341 | 17.4324 | 13504.3 | 60 |
| 3 | 15 001 à 20 000 | 15001 | 20000 | 5221953 | 92.4082 | 71.5116 | 32.6837 | 17696.1 | 60 |
| 4 | 20 001 à 30 000 | 20001 | 30000 | 8720534 | 212.4158 | 159.4242 | 75.5171 | 24358.1 | 60 |
| 5 | 30 001 à 50 000 | 30001 | 50000 | 8543902 | 329.0260 | 223.3290 | 125.3182 | 38510.0 | 60 |
| 6 | 50 001 à 100 000 | 50001 | 100000 | 5486353 | 366.6142 | 273.4503 | 90.0397 | 66822.9 | 60 |
| 7 | 100 001 à 200 000 | 100001 | 200000 | 1115487 | 146.2010 | 100.7351 | 19.5265 | 131064.7 | 60 |
| 8 | 200 001 à 300 000 | 200001 | 300000 | 163375 | 39.0938 | 20.8262 | 2.9381 | 239288.7 | 60 |
| 9 | 300 001 à 400 000 | 300001 | 400000 | 54453 | 18.6691 | 8.1844 | 1.0290 | 342848.5 | 60 |
| 10 | 400 001 à 500 000 | 400001 | 500000 | 26739 | 11.9104 | 4.4647 | 0.5351 | 445431.1 | 60 |
| 11 | 500 001 à 600 000 | 500001 | 600000 | 14520 | 7.9194 | 2.8156 | 0.3113 | 545414.1 | 60 |
| 12 | 600 001 à 700 000 | 600001 | 700000 | 8546 | 5.5249 | 1.8481 | 0.1929 | 646489.6 | 60 |
| 13 | 700 001 à 800 000 | 700001 | 800000 | 5806 | 4.3388 | 1.3474 | 0.1347 | 747298.0 | 60 |
| 14 | 800 001 à 900 000 | 800001 | 900000 | 4142 | 3.5119 | 1.0369 | 0.1066 | 847871.5 | 60 |
| 15 | 900 001 à 1 000 000 | 900001 | 1000000 | 2993 | 2.8352 | 0.7957 | 0.0649 | 947272.6 | 60 |
| 16 | 1 000 001 à 2 000 000 | 1000001 | 2000000 | 11478 | 15.5256 | 3.7628 | 0.3055 | 1352641.9 | 60 |
| 17 | 2 000 001 à 3 000 000 | 2000001 | 3000000 | 2999 | 7.2341 | 1.3860 | 0.0857 | 2412174.8 | 60 |
| 18 | 3 000 001 à 4 000 000 | 3000001 | 4000000 | 1338 | 4.5825 | 0.8045 | 0.0364 | 3424898.6 | 60 |
| 19 | 4 000 001 à 5 000 000 | 4000001 | 5000000 | 681 | 3.0259 | 0.4392 | 0.0225 | 4443254.8 | 60 |
| 20 | 5 000 001 à 6 000 000 | 5000001 | 6000000 | 455 | 2.4787 | 0.3506 | 0.0147 | 5447662.3 | 60 |
| 21 | 6 000 001 à 7 000 000 | 6000001 | 7000000 | 298 | 1.9305 | 0.2023 | 0.0083 | 6478348.6 | 60 |
| 22 | 7 000 001 à 8 000 000 | 7000001 | 8000000 | 180 | 1.3382 | 0.1766 | 0.0067 | 7434424.6 | 60 |
| 23 | 8 000 001 à 9 000 000 | 8000001 | 9000000 | 157 | 1.3277 | 0.1321 | 0.0040 | 8456532.5 | 60 |
| 24 | Plus de 9 000 000 | 9000000 | inf | 695 | 16.7117 | 1.0378 | 0.0266 | 24045628.6 | 1 |
| Σ | **Total** |  |  | 41635259 | 1375.0589 | 930.5124 | 392.8163 |  | 1441 |

**Tableau T2 — Décomposition des revenus par tranche (Md€, revenus 2024)**

sal/ger/cho = PART_x·sal_ircom ; pens = PART_PENS·pens_ircom ; autres = max(rfr − 0,9(sal_ircom+pens_ircom), 0) ; ind_solde, cap_solde = convention « mixte » avant calage ; rfr_non_imp = RFR − RFR des imposés (Md€, NaN→0) ; ind, capital = valeurs calées (`ir_csg.py:182-216`).

| # | tranche | sal | ger | cho | pens | autres | ind_solde | cap_solde | rfr_non_imp | ind | capital |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 à 10 000 | 16.3880 | 0.6106 | 0.7360 | 16.4621 | 0.0000 | 0.0000 | 0.0000 | 26.9944 | 1.6850 | 0.4287 |
| 1 | 10 001 à 12 000 | 9.6245 | 0.3586 | 0.4322 | 9.4997 | 0.0000 | 0.0000 | 0.0000 | 16.8985 | 1.0548 | 0.2684 |
| 2 | 12 001 à 15 000 | 20.6857 | 0.7708 | 0.9290 | 17.0940 | 0.0000 | 0.0000 | 0.0000 | 33.8516 | 2.1131 | 0.5376 |
| 3 | 15 001 à 20 000 | 63.6680 | 2.3724 | 2.8592 | 32.0492 | 0.0000 | 0.0000 | 0.0000 | 64.5797 | 4.0312 | 1.0256 |
| 4 | 20 001 à 30 000 | 141.9382 | 5.2889 | 6.3742 | 74.0512 | 0.9686 | 0.7164 | 0.2522 | 81.5981 | 5.8117 | 1.5340 |
| 5 | 30 001 à 50 000 | 198.8337 | 7.4089 | 8.9293 | 122.8855 | 15.2435 | 11.2744 | 3.9691 | 88.6859 | 16.8380 | 5.1570 |
| 6 | 50 001 à 100 000 | 243.4576 | 9.0717 | 10.9333 | 88.2918 | 39.4733 | 29.1952 | 10.2781 | 29.9597 | 31.1369 | 10.1829 |
| 7 | 100 001 à 200 000 | 89.6862 | 3.3419 | 4.0277 | 19.1474 | 37.9656 | 22.2906 | 15.6750 | 4.8062 | 22.6453 | 14.8806 |
| 8 | 200 001 à 300 000 | 18.5419 | 0.6909 | 0.8327 | 2.8811 | 17.7059 | 5.1280 | 12.5780 | 0.9820 | 5.2018 | 11.8948 |
| 9 | 300 001 à 400 000 | 7.2867 | 0.2715 | 0.3272 | 1.0090 | 10.3771 | 3.0054 | 7.3717 | 0.3678 | 3.0357 | 6.9680 |
| 10 | 400 001 à 500 000 | 3.9750 | 0.1481 | 0.1785 | 0.5247 | 7.4105 | 2.1462 | 5.2643 | 0.1820 | 2.1628 | 4.9747 |
| 11 | 500 001 à 600 000 | 2.5068 | 0.0934 | 0.1126 | 0.3052 | 5.1053 | 1.4786 | 3.6267 | 0.0918 | 1.4879 | 3.4267 |
| 12 | 600 001 à 700 000 | 1.6454 | 0.0613 | 0.0739 | 0.1892 | 3.6879 | 1.0681 | 2.6198 | 0.0554 | 1.0742 | 2.4752 |
| 13 | 700 001 à 800 000 | 1.1996 | 0.0447 | 0.0539 | 0.1321 | 3.0049 | 0.8703 | 2.1346 | 0.0328 | 0.8745 | 2.0166 |
| 14 | 800 001 à 900 000 | 0.9232 | 0.0344 | 0.0415 | 0.1046 | 2.4827 | 0.7190 | 1.7637 | 0.0276 | 0.7225 | 1.6661 |
| 15 | 900 001 à 1 000 000 | 0.7084 | 0.0264 | 0.0318 | 0.0637 | 2.0606 | 0.5968 | 1.4638 | 0.0236 | 0.5997 | 1.3829 |
| 16 | 1 000 001 à 2 000 000 | 3.3501 | 0.1248 | 0.1504 | 0.2995 | 11.8642 | 3.4361 | 8.4281 | 0.0680 | 3.4488 | 7.9610 |
| 17 | 2 000 001 à 3 000 000 | 1.2340 | 0.0460 | 0.0554 | 0.0840 | 5.9096 | 1.7115 | 4.1981 | 0.0441 | 1.7185 | 3.9656 |
| 18 | 3 000 001 à 4 000 000 | 0.7163 | 0.0267 | 0.0322 | 0.0357 | 3.8257 | 1.1080 | 2.7177 | 0.0000 | 1.1107 | 2.5667 |
| 19 | 4 000 001 à 5 000 000 | 0.3911 | 0.0146 | 0.0176 | 0.0220 | 2.6103 | 0.7560 | 1.8543 | 0.0000 | 0.7578 | 1.7513 |
| 20 | 5 000 001 à 6 000 000 | 0.3121 | 0.0116 | 0.0140 | 0.0144 | 2.1499 | 0.6227 | 1.5273 | 0.0000 | 0.6242 | 1.4424 |
| 21 | 6 000 001 à 7 000 000 | 0.1801 | 0.0067 | 0.0081 | 0.0081 | 1.7410 | 0.5042 | 1.2368 | 0.0000 | 0.5055 | 1.1681 |
| 22 | 7 000 001 à 8 000 000 | 0.1573 | 0.0059 | 0.0071 | 0.0065 | 1.1732 | 0.3398 | 0.8334 | 0.0000 | 0.3406 | 0.7872 |
| 23 | 8 000 001 à 9 000 000 | 0.1176 | 0.0044 | 0.0053 | 0.0039 | 1.2052 | 0.3491 | 0.8562 | 0.0000 | 0.3499 | 0.8086 |
| 24 | Plus de 9 000 000 | 0.9240 | 0.0344 | 0.0415 | 0.0261 | 15.7537 | 4.5626 | 11.1911 | 0.0000 | 4.5738 | 10.5695 |
| Σ | **Total** | 828.4517 | 30.8696 | 37.2044 | 385.1907 | 191.7188 | 91.8788 | 99.8400 | 349.2493 | 113.9050 | 99.8400 |

**Tableau T3 — Prélèvements actuels par tranche (Md€, 2024)**

hb, cehr, autres_imp = composantes brutes de l'IR hors barème avant plafonnement ; ir_autres = après plafonnement à max(ir,0) et redistribution (`ir_csg.py:242-256`) ; ir_trav = ir − ir_autres ; charge = ir_trav + csg ; charge3 = charge + crds (`ir_csg/bareme_v3.py:40-43`).

| # | tranche | t_pens | assiette | csg | crds | ir | hb | cehr | autres_imp | ir_autres | ir_trav | charge | charge3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 à 10 000 | 0.000 | 40.5606 | 2.0745 | 0.1130 | -0.3265 | 0.0440 | 0.0000 | 0.0000 | 0.0000 | -0.3265 | 1.7480 | 1.8610 |
| 1 | 10 001 à 12 000 | 0.000 | 23.7184 | 1.2252 | 0.0668 | -0.1171 | 0.0276 | 0.0000 | 0.0000 | 0.0000 | -0.1171 | 1.1082 | 1.1749 |
| 2 | 12 001 à 15 000 | 0.000 | 47.2938 | 2.6170 | 0.1426 | -0.2164 | 0.0552 | 0.0000 | 0.0000 | 0.0000 | -0.2164 | 2.4006 | 2.5432 |
| 3 | 15 001 à 20 000 | 0.000 | 121.0258 | 7.7932 | 0.4247 | -0.0655 | 0.1053 | 0.0000 | 0.0000 | 0.0000 | -0.0655 | 7.7278 | 8.1524 |
| 4 | 20 001 à 30 000 | 0.066 | 268.9024 | 22.1940 | 1.3191 | 3.9843 | 0.1575 | 0.0000 | 0.0052 | 0.1737 | 3.8106 | 26.0046 | 27.3238 |
| 5 | 30 001 à 50 000 | 0.083 | 406.8968 | 35.5480 | 1.9989 | 12.8410 | 0.5294 | 0.0000 | 0.0167 | 0.5816 | 12.2594 | 47.8074 | 49.8064 |
| 6 | 50 001 à 100 000 | 0.083 | 444.7218 | 39.1948 | 2.1801 | 26.6063 | 1.0454 | 0.0000 | 0.0345 | 1.1537 | 25.4526 | 64.6474 | 66.8275 |
| 7 | 100 001 à 200 000 | 0.083 | 162.5663 | 14.4497 | 0.7968 | 20.4800 | 1.5277 | 0.0000 | 0.0266 | 1.6089 | 18.8710 | 33.3207 | 34.1175 |
| 8 | 200 001 à 300 000 | 0.083 | 33.0707 | 2.9480 | 0.1620 | 7.2991 | 1.2212 | 0.0000 | 0.0095 | 1.2482 | 6.0509 | 8.9990 | 9.1610 |
| 9 | 300 001 à 400 000 | 0.083 | 14.0065 | 1.2526 | 0.0687 | 3.7874 | 0.7154 | 0.0632 | 0.0049 | 0.7922 | 2.9952 | 4.2478 | 4.3166 |
| 10 | 400 001 à 500 000 | 0.083 | 8.1965 | 0.7347 | 0.0403 | 2.4129 | 0.5107 | 0.0653 | 0.0031 | 0.5845 | 1.8284 | 2.5632 | 2.6034 |
| 11 | 500 001 à 600 000 | 0.083 | 5.2844 | 0.4742 | 0.0260 | 1.6364 | 0.3518 | 0.0646 | 0.0021 | 0.4221 | 1.2143 | 1.6885 | 1.7145 |
| 12 | 600 001 à 700 000 | 0.083 | 3.5690 | 0.3206 | 0.0176 | 1.1451 | 0.2541 | 0.0632 | 0.0015 | 0.3212 | 0.8238 | 1.1444 | 1.1620 |
| 13 | 700 001 à 800 000 | 0.083 | 2.7009 | 0.2429 | 0.0133 | 0.8827 | 0.2070 | 0.0600 | 0.0011 | 0.2700 | 0.6127 | 0.8556 | 0.8689 |
| 14 | 800 001 à 900 000 | 0.083 | 2.1386 | 0.1924 | 0.0105 | 0.7141 | 0.1711 | 0.0550 | 0.0009 | 0.2284 | 0.4857 | 0.6781 | 0.6886 |
| 15 | 900 001 à 1 000 000 | 0.083 | 1.6757 | 0.1510 | 0.0083 | 0.5780 | 0.1420 | 0.0484 | 0.0008 | 0.1923 | 0.3857 | 0.5367 | 0.5450 |
| 16 | 1 000 001 à 2 000 000 | 0.083 | 8.6272 | 0.7787 | 0.0425 | 3.1259 | 0.8173 | 0.3383 | 0.0041 | 1.1653 | 1.9605 | 2.7393 | 2.7818 |
| 17 | 2 000 001 à 3 000 000 | 0.083 | 3.6654 | 0.3319 | 0.0181 | 1.4276 | 0.4071 | 0.1944 | 0.0019 | 0.6057 | 0.8219 | 1.1539 | 1.1720 |
| 18 | 3 000 001 à 4 000 000 | 0.083 | 2.2440 | 0.2035 | 0.0111 | 0.8940 | 0.2635 | 0.1319 | 0.0012 | 0.3980 | 0.4960 | 0.6995 | 0.7106 |
| 19 | 4 000 001 à 5 000 000 | 0.083 | 1.4020 | 0.1274 | 0.0069 | 0.5915 | 0.1798 | 0.0903 | 0.0008 | 0.2717 | 0.3198 | 0.4472 | 0.4541 |
| 20 | 5 000 001 à 6 000 000 | 0.083 | 1.1379 | 0.1034 | 0.0056 | 0.4707 | 0.1481 | 0.0755 | 0.0006 | 0.2249 | 0.2457 | 0.3492 | 0.3548 |
| 21 | 6 000 001 à 7 000 000 | 0.083 | 0.8235 | 0.0750 | 0.0041 | 0.3428 | 0.1199 | 0.0597 | 0.0004 | 0.1806 | 0.1622 | 0.2372 | 0.2413 |
| 22 | 7 000 001 à 8 000 000 | 0.083 | 0.6026 | 0.0548 | 0.0030 | 0.2451 | 0.0808 | 0.0418 | 0.0003 | 0.1233 | 0.1218 | 0.1766 | 0.1796 |
| 23 | 8 000 001 à 9 000 000 | 0.083 | 0.5590 | 0.0510 | 0.0028 | 0.2345 | 0.0830 | 0.0418 | 0.0003 | 0.1255 | 0.1090 | 0.1600 | 0.1628 |
| 24 | Plus de 9 000 000 | 0.083 | 6.4858 | 0.5931 | 0.0323 | 2.7451 | 1.0851 | 0.5464 | 0.0036 | 1.6383 | 1.1068 | 1.6999 | 1.7322 |
| Σ | **Total** |  | 1611.8755 | 133.7318 | 7.5150 | 91.7190 | 10.2500 | 1.9400 | 0.1200 | 12.3100 | 79.4090 | 213.1408 | 220.6557 |

**Tableau T4 — Grandeurs dérivées par tranche**

assiette3 = assiette nette de cotisations (`bareme_v3.py`) ; k = assiette/rfr ; part_trav = (F_SAL sal + F_GER ger + 0,7 F_AUT ind)/assiette ; S_couple = part de couples (logistique, `bareme_lisse.py:110-121`) ; TAU_CUR = taux marginal actuel du point (médiane OpenFisca, `ir_csg.py:388`) ; PI_retraites = F_PENS_N·pens/assiette3 (`synthese/modele_purs.py:103`).

| # | tranche | assiette3 | k | part_trav | S_couple | TAU_CUR | PI_retraites |
|---|---|---|---|---|---|---|---|
| 0 | 0 à 10 000 | 38.2870 | 1.4545 | 0.5386 | 0.0152 | 0.0920 | 0.4536 |
| 1 | 10 001 à 12 000 | 22.3772 | 1.3592 | 0.5432 | 0.0964 | 0.0920 | 0.4479 |
| 2 | 12 001 à 15 000 | 44.4251 | 1.3475 | 0.5828 | 0.1302 | 0.0920 | 0.4059 |
| 3 | 15 001 à 20 000 | 112.4190 | 1.3097 | 0.6846 | 0.1903 | 0.0920 | 0.3008 |
| 4 | 20 001 à 30 000 | 250.0006 | 1.2659 | 0.6774 | 0.2858 | 0.0920 | 0.3125 |
| 5 | 30 001 à 50 000 | 379.6356 | 1.2367 | 0.6443 | 0.4620 | 0.2126 | 0.3415 |
| 6 | 50 001 à 100 000 | 410.3955 | 1.2131 | 0.7408 | 0.6827 | 0.3195 | 0.2270 |
| 7 | 100 001 à 200 000 | 148.9153 | 1.1119 | 0.8019 | 0.8686 | 0.3367 | 0.1357 |
| 8 | 200 001 à 300 000 | 30.2016 | 0.8459 | 0.8276 | 0.9475 | 0.4348 | 0.1006 |
| 9 | 300 001 à 400 000 | 12.7898 | 0.7502 | 0.8249 | 0.9705 | 0.4719 | 0.0832 |
| 10 | 400 001 à 500 000 | 7.4872 | 0.6882 | 0.8188 | 0.9807 | 0.4790 | 0.0739 |
| 11 | 500 001 à 600 000 | 4.8259 | 0.6673 | 0.8198 | 0.9861 | 0.4790 | 0.0667 |
| 12 | 600 001 à 700 000 | 3.2593 | 0.6460 | 0.8187 | 0.9895 | 0.4790 | 0.0612 |
| 13 | 700 001 à 800 000 | 2.4669 | 0.6225 | 0.8159 | 0.9918 | 0.4790 | 0.0565 |
| 14 | 800 001 à 900 000 | 1.9540 | 0.6090 | 0.8117 | 0.9933 | 0.4790 | 0.0565 |
| 15 | 900 001 à 1 000 000 | 1.5300 | 0.5910 | 0.8167 | 0.9944 | 0.4790 | 0.0439 |
| 16 | 1 000 001 à 2 000 000 | 7.8830 | 0.5557 | 0.8073 | 0.9969 | 0.4790 | 0.0401 |
| 17 | 2 000 001 à 3 000 000 | 3.3509 | 0.5067 | 0.7983 | 0.9988 | 0.4790 | 0.0264 |
| 18 | 3 000 001 à 4 000 000 | 2.0513 | 0.4897 | 0.7975 | 0.9993 | 0.4790 | 0.0184 |
| 19 | 4 000 001 à 5 000 000 | 1.2832 | 0.4633 | 0.7839 | 0.9996 | 0.4790 | 0.0181 |
| 20 | 5 000 001 à 6 000 000 | 1.0413 | 0.4591 | 0.7846 | 0.9997 | 0.4790 | 0.0146 |
| 21 | 6 000 001 à 7 000 000 | 0.7547 | 0.4266 | 0.7676 | 0.9998 | 0.4790 | 0.0113 |
| 22 | 7 000 001 à 8 000 000 | 0.5515 | 0.4503 | 0.7814 | 0.9998 | 0.4790 | 0.0125 |
| 23 | 8 000 001 à 9 000 000 | 0.5123 | 0.4211 | 0.7668 | 0.9999 | 0.4790 | 0.0081 |
| 24 | Plus de 9 000 000 | 5.9545 | 0.3881 | 0.7458 | 1.0000 | 0.4790 | 0.0046 |
| Σ | **Total** | 1494.3525 |  |  |  |  |  |


---

# 2. Fiscalité foncière — dossier de calcul complet

> **Avertissement (16 décembre 2026).** Ce fichier décrit le chiffrage du commit `a1bd33b`, c'est-à-dire l'ancien scénario foncier : taxe nationale calibrée sur 15 Md€ et droits de mutation divisés par deux. Le scénario central est désormais une taxe de 0,5 % de la valeur du sol (28,5 Md€ après capitalisation) avec suppression intégrale des droits, chiffrée selon trois calendriers. Les calculs à jour sont dans `note8p/calculs/foncier6_calendriers.py` (`sorties/foncier6.json`), `foncier3_calculs.py` et `bouclage4.py`. Le résumé, les conventions et la façon de transposer les effets de ce fichier sont dans `note8p/POUR_CORENTIN.md`. Les parties IR-CSG, IS et PFU restent valables, sauf le solde d'ensemble (+4,7 en 2032 et +8,9 à terme au lieu de +0,2 et +4,8).

Document destiné à une relecture mécanique : chaque chiffre est donné avec sa formule, sa ligne de code et ses entrées,
pour pouvoir être refait à la main ou dans un tableur. Le code fait foi ; les notes (`foncier3.md`, `foncier4.md`,
`annexe_foncier.tex`, `audit_chiffrages.tex`) sont recoupées et leurs écarts listés en section 15.

État vérifié le 16/12/2026 sur le dépôt `fiscalite/` (aucun fichier suivi modifié). Valeurs intermédiaires obtenues en
important `foncier/simulation.py` et `note8p/calculs/foncier_calculs.py` dans un script temporaire (les octets de
`note8p/sorties/foncier*` ont été sauvegardés puis restaurés), et en relisant `foncier3.json`, `foncier5.json`,
`bouclage4.json`, `tableaux_v7.json`, `insee_t3217_2025.json`. Les trajectoires de `foncier3.json` (B_E15) et
`foncier5.json` (−50 %, −100 %) ont été recalculées indépendamment à partir des seules formules ci-dessous : écart nul
au millième.

---------------------------------------------------------------------------------------------------------------------

## 0. Conventions, notation, statuts

- Unités : Md€ de 2025 (assiettes 2025 non indexées), années de caisse (taxe recouvrée l'année de l'avis ; droits à la
  vente ; déductibilité l'année suivante). Signe + = recette publique en plus par rapport au droit en vigueur, droits au
  taux permanent (la majoration temporaire tombe le 31/3/2028).
- Statuts utilisés ici : **OBS** observé (donnée publiée lue dans un fichier) ; **DED** déduit d'une donnée observée par
  un calcul sans paramètre libre ; **CAL** calé (paramètre ajusté pour reproduire une cible) ; **HYP** hypothèse ou choix
  de l'auteur. Le code utilise ses propres balises [E] empirique, [S] simulation, [H] hypothèse, [C] choix ; elles sont
  reprises entre crochets quand le code les donne.
- Notation : `fc` = `note8p/calculs/foncier_calculs.py` ; `f3` = `note8p/calculs/foncier3_calculs.py` ; `f4` =
  `note8p/calculs/foncier4_calculs.py` ; `f5` = `note8p/calculs/foncier5_variantes.py` ; `sm` = `foncier/simulation.py`.
  `fichier:ligne` renvoie à la ligne du fichier tel qu'il est au 16/12/2026.
- Indices : `a` = année ; `i` = ligne du modèle communal (une commune × un type de logement, m = maison, a = appartement) ;
  `W_i` = nombre de logements de la ligne (`L.n`) ; Σ sans précision = somme sur les 61 862 lignes.

### 0.1 Ordre d'exécution et dépendances

```
foncier/simulation.py           (modèle communal, importé, jamais exécuté comme script ici)
   └─> note8p/calculs/foncier_calculs.py   -> sorties/foncier.json, foncier_journal.txt   (DMTO, assiette Insee, trajectoire A, débuts 2029)
          └─> note8p/calculs/foncier3_calculs.py  -> sorties/foncier3.json, foncier3_journal.txt (architectures A/B, départ lu dans parametres.json = 2028)
                 ├─> note8p/calculs/foncier4_calculs.py -> sorties/foncier4.json (capitalisation par rotation, IFI) ; lit foncier3.json, clé B_E15
                 ├─> note8p/calculs/foncier5_variantes.py -> sorties/foncier5.json, foncier5.md (variantes −50 à −100 %) ; lit foncier3.json
                 ├─> note8p/calculs/bouclage4.py -> sorties/bouclage4.json (lignes foncier_*) ; lit foncier3.json[annuel_par_scenario][parametres.scenario_foncier]
                 └─> note8p/calculs/tableaux_v7.py -> tableaux/tab1.tex, tab3.tex ; lit bouclage4.json, foncier3.json, insee_t3217_2025.json
                        note8p/calculs/tableaux_variantes.py -> tableaux/tab7.tex ; lit foncier5.json
```

Paramètres de pilotage (`note8p/parametres.json`) : `"scenario_foncier": "B_E15"`, `"annee_depart_reformes": 2028`,
`"annee_reference": 2025`, `"croissance_nominale": 0.03` (donc `K25 = 1,03^(2025−2025) = 1` dans `bouclage4.py:24` : les
montants foncier passent tels quels). `"architecture_fonciere"` y vaut « C : taxe communale inchangée + taxe nationale sur
le seul sol (montants nationaux du scénario B_E15) » : ce champ est descriptif, aucun script foncier ne le lit (voir 15).

Précaution de reproduction : `import foncier_calculs` réécrit `sorties/foncier.json` et `foncier_journal.txt` (le script
n'a pas de garde `__main__`) ; `import foncier3_calculs` exécute tout le script et réécrit `foncier3.json` et
`foncier3_journal.txt` (sauf si `sys.argv` a plus d'un élément : `f3:199`). `f5:26-30` sauvegarde puis restaure
`foncier.*` autour de son import.

### 0.2 Table de correspondance : chiffres publiés → source

| Chiffre publié (note.tex, tab1, tab3, tab7) | Valeur exacte | Source | Section |
|---|---|---|---|
| Taxe nationale 15 Md€ | 15,0 (HYP) | `f3:51` ENVS, scénario `B_E15` | 6 |
| Taux 0,244 % du sol (0,24 %) | 0,243670 % | `f3:96-104` taux(15,"B") | 6.2 |
| Assiette après capitalisation 6 156 Md€ | 6 155,874 | `f3:98` | 6.2 |
| Baisse de la valeur du sol ≈ 7,5 % | 7,5122 % | `f3:103` | 6.2 |
| DMTO divisés par deux −8,1 | −8,07478 | `fc:94` DEMI | 3 |
| Droits au taux permanent 16,1 | 16,14956 | `fc:93` D_FR | 3 |
| 1 point de droits = 2,8 Md€ | 2,78122 | `fc:110` | 3 |
| Déductibilité, « calendrier » −1,7 (2032) / −1,5 (terme) | −1,733 / −1,481 | report + déductibilité + calendrier, `f3:176-183` | 9, 10 |
| Solde foncier +5,2 (2032) / +5,4 (terme 2040) | +5,192 / +5,444 | `foncier3.json` B_E15 | 9 |
| Solde −0,5 en 2027 (ventes reportées) | −0,469 | calendrier des ventes `f3:176` | 9.3 |
| ≈ 300 € par logement (moyenne) | 289,55 € | `f3:118` | 7 |
| 490 € sur un terrain de 200 000 € | 487,34 € | 0,243670 % × 200 000 | 13 |
| 0,05 point de taxe → ≈ 3 Md€ | 3,078 | 0,0005 × 6 155,874 | 13 |
| Logements des ménages −3,5 % de valeur ; droits 0 à 2,4 points ; ≈ 2 % | 3,4726 % ; 2,4436 ; 2,2508 (κ = 50 %) | `f3:150-161`, `f4:94-119` | 8 |
| Tab7 −50 % : 8,1 ; 8,2 ; 0,128 % ; 158 € ; −0,1 ; 9,0 (0,141 %) | 8,0748 ; 8,2002 ; 0,12848 % ; 158,29 ; −0,143 ; 8,9637 (0,14100 %) | `f5:100-109` | 11 |
| Tab7 −100 % : 16,1 ; 16,4 ; 0,268 % ; 316 € ; −0,3 ; 17,9 (0,296 %) | 16,1496 ; 16,3907 ; 0,26828 % ; 316,39 ; −0,274 ; 17,9168 (0,29572 %) | idem | 11 |
| Repère 15 Md€ : +6,7 sans déductibilité, +5,4 avec (terme) ; 2032 +6,5 / +5,2 | 6,704 / 5,444 ; 6,452 / 5,192 | `f5:112-117` | 11.6 |
| Part communale : +2,5 Md€ ≈ +50 €/logement, +0,03 point sur le sol | +50,08 € ; 0,59592 − 0,56476 = 0,03116 point | `f5:125-139` | 12 |
| Tab1 DMTO 2025 : 17,7 → 8,1 | 17,658 (Insee) → 8,075 | `tableaux_v7.py:50-53` | 3.5 |

---------------------------------------------------------------------------------------------------------------------

## 1. Étape 1 — Modèle communal (`foncier/simulation.py`)

### 1.1 Ce qu'il calcule

Pour chaque commune de métropole hors Alsace-Moselle et chaque type (maison, appartement) : le nombre de logements des
particuliers, la valeur d'un logement, la part du sol λ dans cette valeur, la taxe foncière actuelle par logement, les
droits de mutation annuels « par logement du parc ». Le modèle sert ensuite à répartir entre logements une recette
nationale calculée ailleurs (agrégats Insee) et à produire les moyennes par logement.

Variante de base : `BASE = os.environ.get("BASE_FONCIER", "2025")` (`sm:38`) ; tout ce qui suit est en base 2025.

### 1.2 Formules

| Grandeur | Formule | Ligne |
|---|---|---|
| Logements des particuliers, maisons | `n_m = max(maison − rp_lochlmv × maison/(maison+appart), 0)` | `sm:53-55` |
| idem appartements | `n_a = max(appart − rp_lochlmv × appart/(maison+appart), 0)` | `sm:56` |
| Valeur d'un logement | `v_m = m_pm2 × m_surf` ; `v_a = a_pm2 × a_surf` (médianes DVF 2023-2024) | `sm:57-58` |
| Élasticité du prix des terrains | régression `log(pm2_tab_com/pm2_tab_dep) = CONST + ELAST × log(m_pm2/m_pm2_dep)` sur les communes ≥ 5 ventes de terrains et ≥ 10 ventes de maisons | `sm:68-73` |
| Prix au m² des terrains imputé | commune si ≥ 5 ventes, sinon `pm2_tab_dep × exp(CONST + ELAST × x)` | `sm:74-75` |
| Part du sol, maisons | `λ_m = clip(pm2_tab × min(m_terrain, 1500) / v_m, 0,10, 0,90)` ; valeurs manquantes : médiane départementale puis nationale | `sm:76-77` |
| Part du sol, appartements | `λ_a = clip(1 − B / a_pm2, 0,10, 0,90)`, B calé par bisection (60 itérations sur [100 ; 20 000] €/m²) pour que `Σ(n·v·λ)/Σ(n·v) = LAMBDA_MENAGES` | `sm:80-91` |
| Cible de part du sol | `LAMBDA_MENAGES = 4 136,126 / (4 136,126 + 4 811,503)` | `sm:40` |
| Taxe/valeur 2017 | `r2017 = tf_valeur_2017/100`, manquants : médiane EPCI puis département | `sm:100-102` |
| Croissance nationale TFPB | `CROISSANCE_TF = tfpb_2025 / tfpb_2017` | `sm:104` |
| Part du champ | `part_champ = Σ(n_m + n_a) / logements_metro_particuliers` | `sm:105` |
| Cible de taxe foncière | `CIBLE_TF = 19,2e9 × CROISSANCE_TF × part_champ` | `sm:106` |
| Croissance relative par commune | `g_rel = clip((tfpb_ref / tfpb_2017_commune) / CROISSANCE_TF, 0,7, 2)` ; `tfpb_ref` = REI 2025 si la variation 2024-2025 est dans [0,8 ; 1,3], sinon REI 2024 × R25_NAT | `sm:113-122` |
| Calage | `KAPPA = CIBLE_TF / Σ(r2017 · g_rel · (n_m v_m + n_a v_a))` | `sm:123-124` |
| Taxe actuelle par logement | `tf0 = KAPPA · r2017 · g_rel · v` | `sm:125` |
| Droits par logement du parc | `d0_m = TAUX_DMTO × valeur_ventes_m_an / n_m` (ventes DVF 2025) ; idem appartements | `sm:129-139` |
| Taux permanent | `TAUX_DMTO = 0,045 + 0,012 + 0,0237 × 0,045 = 0,0580665` | `sm:43` |
| Agrégats | `TF0 = Σ W·tf0` ; `D0 = Σ W·d0` ; `VAL = Σ W·v` ; `TERRE = Σ W·v·λ` | `sm:153-154` |

Conséquence importante : dans une commune donnée, `tf0/v = KAPPA · r2017 · g_rel` est le même pour tous les logements
(maisons et appartements) ; la taxe actuelle ne distingue pas sol et bâti.

### 1.3 Paramètres

| Paramètre | Valeur | Unité | Source citée dans le code | Statut |
|---|---|---|---|---|
| LAMBDA_MENAGES | 0,4622594 | part | Insee, comptes de patrimoine fin 2025 : terrains bâtis des ménages 4 136,126 Md€, logements 4 811,503 Md€ (`sm:17-18,40`) | DED |
| LMIN, LMAX | 0,10 ; 0,90 | part | bornes (`sm:41`) | HYP |
| PARCELLE_MAX | 1 500 | m² | `sm:65` | HYP |
| ELAST_TERRAIN, CONST_TERRAIN | 1,543293 ; 0,080864 | — | régression sur 3 307 communes (`sm:72-73`) | CAL |
| B_APPART | 1 464,27 | €/m² | coût de reconstruction calé (`sm:90`) | CAL |
| TAUX_DMTO | 0,0580665 | taux | 4,5 % département + 1,2 % commune + 2,37 % × 4,5 % frais d'assiette (`sm:43`) | OBS (taux légaux, non revérifiés ici) |
| TF_2017_MENAGES | 19,2e9 | € | « Insee IA 91 : TFPB nette sur les logements et dépendances des ménages » (`sm:45`) | OBS (non revérifié) |
| tfpb_2017, tfpb_2024, tfpb_2025 | 31 938 113 553 ; 41 403 361 661 ; 42 571 324 162 | € | REI, métropole (`foncier/donnees/croissance_tf.json`) | OBS |
| CROISSANCE_TF | 1,3329317 | ratio | 42 571 324 162 / 31 938 113 553 | DED |
| logements_metro_particuliers | 32 193 132,64 | logements | recensement 2022, logements moins HLM, métropole (`croissance_tf.json`) | OBS |
| R25_NAT | 1,0282094 | ratio | tfpb_2025/tfpb_2024 | DED |
| R25_HORS | 0,22 % | part des logements | communes hors [0,8 ; 1,3] | DED |
| KAPPA | 0,9698913 | facteur | calage (`sm:124`) | CAL |

### 1.4 Valeurs obtenues (base 2025)

| Grandeur | Valeur |
|---|---|
| Lignes du modèle (commune × type, n > 0) | 61 862 |
| Communes | 33 125 |
| Logements des particuliers, NLOG = Σ W | 30 464 194,77 (maisons 17 503 463,10 ; appartements 12 960 731,67) |
| part_champ = PART_CHAMP | 30 464 194,77 / 32 193 132,64 = 0,9462948 |
| CIBLE_TF = TF0 | 19,2 × 1,3329317 × 0,9462948 = 24,21785 Md€ |
| TF moyenne par logement | 24 217 850 352 / 30 464 194,77 = 794,96 € (maisons 903,75 € ; appartements 648,05 €) |
| VAL | 6 762,084 Md€ |
| TERRE | 3 125,837 Md€ ; TERRE/VAL = 0,4622594 = LAMBDA_MENAGES (calage exact) |
| Part du sol par type (pondérée par la valeur) | maisons 0,36516 ; appartements 0,61692 |
| TAU0 = TF0/VAL | 0,0035814181 (0,35814 %) |
| Ventes de logements anciens 2025 (DVF) | 839 690 ventes ; 212,036 Md€ |
| Ventes, moyenne annuelle 2023-2024 | 195,900 Md€ |
| D0 = Σ W·d0 | 12,311826 Md€ (contrôle : T × 212,036 = 12,312195 ; écart 0,00037 Md€ = ventes dans des communes où le type n'a pas de logement de particulier) |
| Impôt actuel sur le bâti des logements, BATI0 = Σ W·tf0·(1−λ) (`fc:253`) | 14,2566 Md€ (champ) |

### 1.5 Contrôle

- `Σ W·tf0 = 24 217 850 352,38 = CIBLE_TF` (égalité au centime : calage exact).
- `TERRE/VAL = 0,46225944 = 4 136,126/8 947,629` : calage exact de B_APPART.
- `D0 / (T × V2025) = 0,99997`.

---------------------------------------------------------------------------------------------------------------------

## 2. Statut de foncier.json (architecture A, départ 2029) — non utilisé par la note

`fc` calcule aussi (sections 2 à 7 du script) des taux par une autre méthode (`equilibre`, `fc:152-165` : itération à
point fixe de 200 tours, valeur du sol `S1 = S0 × (r + τ0)/(r + τ1)`, taux actuel des terrains nus `TAU0_NU = 0,0008`
[H]) et une trajectoire (`fc:313-347`) dont le premier avis est **2029** (`debut=2029` par défaut ; `foncier.json` :
`hypotheses_trajectoire.premier_avis = 2029`). Ces sorties (`foncier.json["taux"]`, `["annuel"]`) ne sont lues ni par
`bouclage4.py` ni par les tableaux. Exemple d'écart : E15 architecture A, `fc` donne 0,20083 % ; `f3` (A_E15) donne
0,19244 %. Seuls sont réutilisés par `f3`/`f5` : les droits (section 3), l'assiette (section 4), TAU0 et REC_COMM
(section 5), les objets du modèle communal (B_I, COMM, TC_COM, PO, LOC), les hypothèses de trajectoire (section 9.1) et
les cas-types.

---------------------------------------------------------------------------------------------------------------------

## 3. Étape 2 — Droits de mutation : D_FR = 16,15 Md€ et DEMI = 8,07 Md€ (`fc:87-111`)

### 3.1 Ce qu'elle calcule

Le rendement annuel des droits de mutation à titre onéreux (DMTO) France entière, au taux permanent de 5,807 %, aux
ventes de 2025, pour les logements et les autres biens ; puis le coût de leur division par deux, sans réaction des
volumes.

### 3.2 Formules et paramètres

| Ligne | Formule / valeur | Statut |
|---|---|---|
| `fc:87` | `CYCLE = {2021: 16,418 ; 2022: 16,818 ; 2023: 13,002 ; 2024: 11,239 ; 2025: 13,568}` Md€ — commentaire « droits sur les logements, Md€ (CSL 2025) » | OBS (source non vérifiée ici, sigle non explicité dans le code) |
| `fc:88` | `DMTO_TOT = {2023: 16,311 ; 2024: 14,093 ; 2025: 16,703}` Md€ — « tous biens, collectivités (OFGL) » | OBS (non revérifié) |
| `fc:89` | `F_2324 = T × Σ valeur_ventes_an_2324 / 1e9 / moyenne(CYCLE[2023], CYCLE[2024])` | DED |
| `fc:90` | `D_LOG_FR = D0/1e9 / F_2324` | DED [S] |
| `fc:91` | `RAP_PERM = D_LOG_FR / CYCLE[2025]` | DED |
| `fc:92` | `D_AUT_FR = (DMTO_TOT[2025] − CYCLE[2025]) × RAP_PERM` | DED [S, non vérifié] |
| `fc:93` | `D_FR = D_LOG_FR + D_AUT_FR` | DED |
| `fc:94` | `DEMI = D_FR / 2` | DED |
| `fc:95` | `ANCIEN = 0,5·D0/1e9 + 0,5·(DMTO_TOT[2025] − CYCLE[2025])·(D0/1e9/CYCLE[2025])` (ancien calibrage, champ du modèle) | DED, non utilisé |
| `fc:100` | `D_FR_2324 = D_FR × moyenne(CYCLE 2023-2024) / CYCLE[2025]` | sensibilité |
| `fc:104-105` | `cout_sig[σ] = D_FR × (1 − 0,5 × (1+σ)^(100·T/2))`, σ ∈ {0 ; 0,03 ; 0,06 ; 0,08} | sensibilité, non comptée |
| `fc:110` | `cout_par_point = D_FR / (100·T)` | DED |

### 3.3 Calcul pas à pas

| Étape | Calcul | Résultat |
|---|---|---|
| T | 0,045 + 0,012 + 0,0237 × 0,045 | 0,0580665 |
| T × ventes 2023-2024 du champ | 0,0580665 × 195,900368 | 11,37525 Md€ |
| moyenne CYCLE 2023-2024 | (13,002 + 11,239)/2 | 12,1205 Md€ |
| F_2324 | 11,37525 / 12,1205 | 0,9385132 |
| D0 (champ, ventes 2025) | section 1 | 12,311826 Md€ |
| D_LOG_FR | 12,311826 / 0,9385132 | 13,118438 Md€ |
| RAP_PERM | 13,118438 / 13,568 | 0,9668660 |
| Autres biens, perçus 2025 | 16,703 − 13,568 | 3,135 Md€ |
| D_AUT_FR | 3,135 × 0,9668660 | 3,031125 Md€ |
| **D_FR** | 13,118438 + 3,031125 | **16,149562 Md€** |
| **DEMI** | 16,149562 / 2 | **8,074781 Md€** |
| Identité | D_FR = DMTO_TOT[2025] × D_LOG_FR / CYCLE[2025] = 16,703 × 0,9668660 | 16,149562 (vérifié) |
| Coût d'un point de taux | 16,149562 / 5,80665 | 2,781219 Md€ |
| Ventes implicites (tous biens) | D_FR / T | 278,12 Md€ |
| Ancien calibrage (champ) | `fc:95` | 7,578288 Md€ |
| Moitié aux ventes 2023-2024 | 16,149562 × 12,1205/13,568 / 2 | 7,213324 Md€ |
| Moitié aux ventes 2022 | 16,149562 × 16,818/13,568 / 2 | 10,0087 Md€ |
| Coût avec réaction des ventes (σ %/pt) | σ = 0 : 8,0748 ; 3 : 7,3512 ; 6 : 6,5864 ; 8 : 6,0531 Md€ | non comptés |
| Part des logements dans les droits | PART_DMTO_LOG = 13,118438/16,149562 (`f3:75`) | 0,812309 |

Lecture : RAP_PERM n'est pas calculé à partir des taux légaux ; c'est le rapport entre ce que le modèle (ventes DVF 2025 ×
taux permanent, extrapolé par F_2324 calé sur 2023-2024) prévoit et ce que CYCLE indique comme perçu en 2025. Il
incorpore donc à la fois l'effet de la majoration temporaire (taux départemental porté à 5 % à partir du 1/4/2025 dans la
plupart des départements) et toute erreur de champ entre DVF 2025 et CYCLE 2025.

### 3.4 Ce que couvre D_FR

- Les DMTO à titre onéreux **au taux permanent**, part départementale (4,5 %), part communale (1,2 %) et frais d'assiette
  (2,37 % de la part départementale), **France entière** (le facteur F_2324 extrapole le champ métropole hors
  Alsace-Moselle à la France entière des chiffres CYCLE).
- Logements (13,118) + autres biens (3,031 : locaux, terrains ; correction proportionnelle supposée identique,
  [S, non vérifié] dans le code).
- Base : ventes 2025, un point bas relatif du cycle (CYCLE 2021-2022 : 16,4-16,8 ; 2023-2024 : 13,0-11,2 ; 2025 : 13,6).
- Ni réaction des volumes, ni baisse de l'assiette des droits due à la capitalisation de la taxe sur le sol.

### 3.5 D'où vient 17,7 (tableau 1) et l'écart avec 16,15

- `note8p/sorties/insee_t3217_2025.json` : `"dmto_collectivites": 17.658`, statut OBS, « Insee, comptes nationaux
  annuels 2025 (base 2020), tableau 3.217 », Md€ courants 2025.
- `tableaux_v7.py:50` : `tf, dm = I["taxe_fonciere"], I["dmto_collectivites"]` → 44,179 et 17,658. Ligne 2025 du
  tableau 1 : « Droits de mutation à titre onéreux 17,7 ».
- `tableaux_v7.py:52` : `dm_perm = −2 × FC["dmto"] = −2 × (−8,075) = 16,150` ; colonne « Après réforme » :
  `dm_perm/2 = 8,075` → « 8,1 ».
- Décomposition de l'écart 17,658 − 16,150 = 1,508 Md€ :
  - 16,703 − 16,150 = 0,553 Md€ : majoration temporaire (et écart de champ) retirée par RAP_PERM ;
  - 17,658 − 16,703 = 0,955 Md€ : différence entre comptes nationaux (Insee) et OFGL, **non expliquée** dans le code ni
    dans l'audit (« près de 1 Md€ reste inexpliqué », `audit_chiffrages.tex` §2.6). Non vérifié ici.
- Conséquence dans le tableau 1 : la ligne foncière passe de 61,8 (44,179 + 17,658 = 61,837) à 67,3 (44,179 + 15,0 +
  8,075 = 67,254), soit +5,417, alors que le solde affiché est +5,444 : la colonne « Après réforme » n'intègre pas la
  déductibilité/report (−1,481) et sa ligne DMTO baisse de 9,583 au lieu de 8,075. Les deux écarts (−1,508 et −1,481) se
  compensent presque par hasard (voir 15).

---------------------------------------------------------------------------------------------------------------------

## 4. Étape 3 — Assiette nationale : biens privés, Insee fin 2025 (`fc:120-142`)

### 4.1 Source

`foncier/donnees/terrains_secteurs_2025.csv` : Insee, comptes nationaux annuels base 2020, tableau 8.200 « Comptes de
patrimoine des secteurs institutionnels de l'année 2025 », Md€ fin 2025, lu le 16/11/2026 (OBS). Colonnes : N2111
terrains supportant des bâtiments ; N2112 terrains cultivés ; N2113 terrains de loisirs ; N2119 autres terrains ; N111
logements ; N1121 bâtiments non résidentiels.

| Secteur | N2111 | N2112 | N2113 | N2119 | N111 | N1121 |
|---|---|---|---|---|---|---|
| S11 sociétés non financières | 1 700,671 | 709,596 | 0 | 113,036 | 1 087,421 | 399,869 |
| S12 sociétés financières | 200,287 | 0 | 0 | 0 | 57,776 | 116,280 |
| S13 administrations publiques (exclu) | 941,393 | 0 | 5,443 | 147,093 | 88,281 | 389,978 |
| S14 ménages | 4 136,126 | 192,504 | 0 | 451,854 | 4 811,503 | 45,691 |
| S15 ISBLSM | 53,900 | 0 | 0 | 0 | 0 | 41,211 |

### 4.2 Formules (`fc:121-134`)

- `PRIV = [S11, S12, S14, S15]` (S13 et terres cultivées N2112 exclus).
- `SOL[s] = N2111 + N2119` ; `SOL_BATI[s] = N2111` ; `BATI[s] = N111 + N1121` ; `BW[s] = SOL[s] + BATI[s]/K`, `K = 4` [C].
- `SOL_TOT = Σ SOL` ; `BATI_TOT = Σ BATI` ; `NU_TOT = Σ (SOL − SOL_BATI)` ; `BW_TOT = Σ BW`.
- `PART_MEN_LOG = (SOL_BATI[S14] + BATI[S14]/K) / BW_TOT` (architecture A).
- `HLM_SOL = 603,0` (« estimé par synthese/calculs_foncier.py, valeur Insee, majorant ») [HYP, non recalculé ici] ;
  `HLM_BATI = N111[S11] = 1 087,421` (tous les logements des sociétés non financières assimilés aux HLM).
- `PART_ENTR_IS = (BW[S11] + BW[S12] − (HLM_SOL + HLM_BATI/K)) / BW_TOT` (architecture A).

### 4.3 Valeurs

| Secteur | SOL | dont SOL_BATI | dont nus | BATI | BW = SOL + BATI/4 |
|---|---|---|---|---|---|
| S11 | 1 813,707 | 1 700,671 | 113,036 | 1 487,290 | 2 185,5295 |
| S12 | 200,287 | 200,287 | 0 | 174,056 | 243,801 |
| S14 | 4 587,980 | 4 136,126 | 451,854 | 4 857,194 | 5 802,2785 |
| S15 | 53,900 | 53,900 | 0 | 41,211 | 64,20275 |
| **Total** | **6 655,874** | **6 090,984** | **564,890** | **6 559,751** | **8 295,81175** |

BATI_TOT/4 = 1 639,93775. Exclus pour mémoire : S13 sol 1 088,486 (941,393 + 147,093) ; terres cultivées tous secteurs
902,100 ; terrains de loisirs 5,443.

### 4.4 Parts de la recette nationale par architecture (`f3:57-70`)

| Part | Architecture A (base sol + bâti/4) | Valeur A | Architecture B (sol seul) | Valeur B |
|---|---|---|---|---|
| men_log | (4 136,126 + 4 857,194/4)/8 295,81175 | 0,6449549 | 4 136,126/6 655,874 | **0,6214249** |
| nus | 564,890/8 295,81175 | 0,0680934 | 564,890/6 655,874 | 0,0848709 |
| societes | (2 185,5295 + 243,801)/8 295,81175 | 0,2928382 | (1 813,707 + 200,287)/6 655,874 | 0,3025890 |
| entr_is (hors HLM) | (2 429,3305 − 603 − 1 087,421/4)/8 295,81175 | 0,1873807 | (2 014,0 − 603)/6 655,874 | **0,2119923** |
| bati | 1 639,93775/8 295,81175 | 0,1976826 | 0 | 0 |

Contrôle : les parts ne forment pas une partition. En B, men_log + nus + societes = 1,008880 : `nus` contient les
terrains nus des sociétés (113,036/6 655,874 = 0,016983), déjà dans `societes`, et S15 (53,9/6 655,874 = 0,008098)
n'est nulle part : 1,008880 − 0,016983 + 0,008098 = 0,999995 ≈ 1. Ces parts ne servent qu'à répartir (men_log,
entr_is) ; aucun total n'en est déduit dans le code, mais l'annexe affiche 62,1 + 8,5 + 30,3 = 100,9 % (voir 15).

---------------------------------------------------------------------------------------------------------------------

## 5. Étape 4 — Taux actuel TAU0 et recette communale REC_COMM (`fc:147-149`)

- `TAU0 = TF0 / VAL = 24,217850 / 6 762,084 = 0,0035814181` (taxe actuelle / valeur des logements du modèle, DED).
- `REC_COMM = TAU0 × (Σ SOL_BATI + BATI_TOT) = 0,0035814181 × (6 090,984 + 6 559,751) = 0,0035814181 × 12 650,735 =
  45,307572 Md€` (affiché 45,3).

Statut : **construit** (DED d'un taux du champ logement appliqué à tous les biens bâtis privés). Ce n'est pas une recette
observée : la taxe foncière 2025 des comptes nationaux vaut 44,179 Md€ (`insee_t3217_2025.json`, tous redevables, bâti et
non bâti), la TFPB 2025 du REI (métropole) 42,571 Md€. `foncier5.md` l'appelle « recette communale actuelle sur le champ »,
mais elle porte sur tous les biens privés bâtis France entière, pas sur le champ du modèle (voir 15). REC_COMM ne sert
qu'au taux communal moyen (sections 6.2 et 12) ; elle n'entre pas dans les soldes.

---------------------------------------------------------------------------------------------------------------------

## 6. Étape 5 — Taux national après capitalisation : 15 Md€ → 0,244 % (`f3:96-104`)

### 6.1 Formule

```
taux(E, archi, r = 0,03, kappa = 0) :
  s1   = SOL_TOT − (E − kappa × DEMI) / r                    # f3:98   valeur du sol après capitalisation
  base = s1 + (BATI_TOT/K si archi == "A" sinon 0)           # f3:99
  tn   = E / base                                            # f3:100  taux national
  tc   = REC_COMM / (s1 + BATI_TOT/K)                        # f3:101  taux communal moyen sur le sol (bâti : tc/K)
  tn_statique = E / (SOL_TOT + (BATI_TOT/K si A sinon 0))    # f3:104
  baisse_sol_pct = 100 × (1 − s1/SOL_TOT)                    # f3:103
```

Hypothèse de capitalisation (`f3:15-18`, HYP) : la valeur des biens baisse de la valeur actuelle de l'impôt en plus,
ΔV = −(E − κ·ΔDMTO)/r ; le bâti restant à son coût de remplacement, toute la baisse porte sur le sol ; κ = 0 dans le
central (la baisse des droits n'est pas capitalisée dans la base), r = 3 % (taux de capitalisation loyer net/prix).
Seule la part nationale E est capitalisée ; la part communale (recette constante en moyenne) ne l'est pas.

Équivalence utile : avec s1 = S0 − E/r et tn = E/s1, on a s1 = S0 × r/(r + tn) (vérifié numériquement :
6 655,874 × 0,03/(0,03 + 0,0024366970) = 6 155,874). C'est la formule « valeur × 3/(3 + t) » de la note de bas de page
de `note.tex` (paragraphe capitalisation).

### 6.2 Scénario central B_E15 (valeurs de `foncier3.json["scenarios"]["B_E15"]["taux"]`)

| Étape | Calcul | Résultat |
|---|---|---|
| Valeur actuelle de la taxe | 15 / 0,03 | 500 Md€ |
| s1 | 6 655,874 − 500 | 6 155,874 Md€ |
| Baisse du sol | 500/6 655,874 | 7,512161 % |
| **tn_sol** | 15 / 6 155,874 | **0,24366970 %** |
| tn_statique | 15 / 6 655,874 | 0,22536484 % |
| tc_sol (communal moyen) | 45,307572 / (6 155,874 + 1 639,93775) = 45,307572/7 795,81175 | 0,5811784 % |
| tc_bati | 0,5811784/4 | 0,1452946 % |
| Variante r = 4 % | s1 = 6 655,874 − 375 = 6 280,874 ; 15/6 280,874 | 0,2388203 % (baisse 5,634 %) |
| Variante κ = 1 | s1 = 6 655,874 − (15 − 8,074781)/0,03 = 6 425,0334 ; 15/6 425,0334 | 0,2334618 % (baisse 3,468 %) |
| Taux effectif total sur le sol (g6, `f3:322`) | tc_sol + tn_sol | 0,8248481 % |

Autres enveloppes, architecture B (`foncier3.json`) : E = 8,07 → 0,1264 % ; 9 → 0,1416 % ; 10 → 0,1582 % ; 12 →
0,1918 % ; 18 → 0,2972 %. Architecture A, E = 15 : 0,1924 % (base 6 155,874 + 1 639,938).

### 6.3 Contrôles

- Sensibilité de la recette au taux fixé à 0,2436697 % (audit §2.4) : recette = t·S0/(1 + t/r) ; r = 2 % : 16,2183/1,121835
  = 14,457 ; r = 4 % : 16,2183/1,060917 = 15,287 ; sans capitalisation : 16,218. Cohérent avec l'audit (14,5 ; 15,3 ; 16,2).
- 0,01 point de taux sur la base après capitalisation : 0,0001 × 6 155,874 = 0,6156 Md€ ; 0,05 point = 3,078 Md€
  (« environ 3 Md€ »). Attention : `foncier.json["par_point"]["md_par_0_01pt_taux_national"] = 0,7469` porte sur la base
  A (sol + bâti/4, `fc:371`) et n'est pas celui de la note.
- 0,27 % si le sol perd 10 % (audit) : 15/(0,9 × 6 155,874) = 0,2707 %.

---------------------------------------------------------------------------------------------------------------------

## 7. Étape 6 — Taxe par logement et hausse moyenne (`fc:197-207`, `f3:107-147`)

### 7.1 Formules

| Objet | Formule | Ligne |
|---|---|---|
| Base pondérée de chaque logement | `B_I = v · (λ + (1−λ)/K)` | `fc:197` |
| Taux communal de chaque commune (recette constante) | `TC_COM[c] = Σ_{i∈c} W·tf0 / Σ_{i∈c} W·B_I` | `fc:198` |
| Part communale sur la nouvelle base | `COMM_i = TC_COM[c(i)] · B_I` | `fc:199` |
| Sol de chaque logement | `VS_MOD = v · λ` ; `SS_MOD = Σ W·VS_MOD = 3 125,837 Md€` | `f3:71-73` |
| Somme des bases | `SB_MOD = Σ W·B_I = 4 034,899 Md€` | `f3:72` |
| Montant national payé par les logements du champ | `paye = E × 1e9 × PARTS[archi]["men_log"] × PART_CHAMP` | `f3:109` |
| Part nationale de chaque logement | A : `paye/SB_MOD × B_I` ; B : `paye/SS_MOD × VS_MOD` | `f3:110` |
| Nouvelle taxe | `tf1 = COMM + nat` ; hausse `dtf = tf1 − tf0` | `f3:111,116` |
| Hausse moyenne | `moyenne = Σ W·dtf / NLOG` | `f3:118` |
| Hausse des propriétaires occupants France entière | `hausse_po_fr = Σ W·max(dtf,0)·PO / 1e9 / PART_CHAMP` | `f3:129` |
| Hausse des bailleurs France entière | `hausse_bailleurs_fr = Σ W·dtf·LOC / 1e9 / PART_CHAMP` | `f3:130` |
| Parts de statut par commune | `PO = rp_prop / (rp_prop + loc + rsecocc + logvac + rp_grat)` ; `LOC = (rp_loc − rp_lochlmv)⁺ / (même dénominateur)` | `fc:202-206` |

### 7.2 Pourquoi la moyenne ne dépend que de E

`Σ_{i∈c} W·COMM = TC_COM[c] · Σ_{i∈c} W·B_I = Σ_{i∈c} W·tf0` : la bascule communale est à somme nulle commune par commune
(vérifié : `Σ W·COMM = Σ W·tf0 = 24 217 850 352,38`). Donc

```
moyenne = Σ W·nat / NLOG = E × 1e9 × men_log × PART_CHAMP / NLOG
        = E × 1e9 × men_log / logements_metro_particuliers          (car PART_CHAMP = NLOG / 32 193 132,64)
```

Calcul B_E15 : 15e9 × 0,6214249 = 9,321374 Md€ (« paye_logements_fr », France entière) ; × 0,9462948 = 8,820761 Md€
payés sur le champ ; / 30 464 194,77 = **289,545 €** par logement et par an (affiché « environ 300 € » dans la note,
« +290 € » dans l'annexe). Facteur unitaire : PART_CHAMP/NLOG = 3,10625e−8, soit 1 Md€ de part « logements des
ménages » = 31,06 € par logement.

Formule utilisée dans `f5:86-87` (variantes) : `moyenne_logement(E) = E × 1e9 × PARTS["B"]["men_log"] × CHAMP / NLOG`,
identique.

| E (Md€) | Moyenne (€/logement) |
|---|---|
| 8,2002 (−50 %) | 158,289 |
| 15 (central) | 289,545 |
| 16,3907 (−100 %) | 316,391 |

### 7.3 Autres résultats par logement, B_E15 (`foncier3.json["scenarios"]["B_E15"]["logements"]`)

| Indicateur | Valeur |
|---|---|
| moyenne ; en % de TF0 | +289,55 € ; +36,42 % |
| centiles P10/P25/P50/P75/P90/P95/P99 (€) | 19,98 / 77,44 / 200,86 / 411,97 / 717,99 / 1 011,08 / 1 093,28 |
| > +300 € ; > +600 € ; baisse ; taxe qui double | 37,63 % ; 13,89 % ; 7,90 % ; 8,94 % des logements |
| Paris ; appartement parisien médian | +184,87 % ; +1 011,08 € |
| maisons ; appartements | +225,82 € ; +375,60 € |
| hausse_po_fr | 4,715860 Md€ |
| hausse_bailleurs_fr | 2,494489 Md€ |
| impôt sur le bâti des logements (champ) | 14,2566 → 7,3477 Md€ |
| rapport effectif taux sol/bâti `K·(1 + tn_b/tc)` (`f3:139-140`) | P10 4,74 ; P50 5,50 ; P90 7,53 ; Paris 11,77 ; moyenne 5,95 |
| parts de statut pondérées par W | PO 0,53793 ; LOC 0,23857 |

Propriété vérifiée : `hausse_bailleurs_fr` est exactement proportionnelle à E (ajustement sur les six scénarios B :
pente 0,1662992, constante −8,8e−16), parce que LOC est constant dans une commune et que la bascule communale y est à
somme nulle. `hausse_po_fr` ne l'est pas (troncature `max(dtf, 0)`) : pente 0,3010435, constante 0,2026179.

---------------------------------------------------------------------------------------------------------------------

## 8. Étape 7 — Capitalisation et valeur des logements (`f3:150-161`, `f4:79-133`)

### 8.1 foncier3 : capitalisation(E, archi)

```
pour r ∈ {0,03 ; 0,04}, κ ∈ {0 ; 0,5 ; 1} :
  tous   = (E − κ·DEMI) / r
  men    = (E·men_log − κ·DEMI·PART_DMTO_LOG) / r
  pct_logements_menages = 100 × men / VAL_INSEE_MEN,  VAL_INSEE_MEN = N2111[S14] + N111[S14] = 4 136,126 + 4 811,503 = 8 947,629
```

B_E15, r = 3 % :

| κ | tous (Md€) | ménages (Md€) | % logements des ménages |
|---|---|---|---|
| 0 | 15/0,03 = 500,00 | 9,321374/0,03 = 310,712 | 3,4726 |
| 0,5 | (15 − 4,037391)/0,03 = 365,420 | (9,321374 − 0,5×8,074781×0,812309)/0,03 = 201,392 | 2,2508 |
| 1 | (15 − 8,074781)/0,03 = 230,841 | (9,321374 − 6,559145)/0,03 = 92,072 | 1,0290 |

r = 4 % : 375,0 / 233,03 (2,604 %) ; 274,07 / 151,04 (1,688 %) ; 173,13 / 69,05 (0,772 %).

### 8.2 foncier4 : capitalisation des droits selon la rotation (scénario `REC = "B_E15"`, `f4:35`)

- Rotation `ρ_i = d0_i / (T·v_i)` (`f4:61`) ; agrégée `Σ W·d0 / (T·Σ W·v)` = 0,031356 (un logement change de main en
  moyenne tous les 31,9 ans ; maisons 0,029635 ; appartements 0,034096 ; Paris 0,037694).
- Perte due à la taxe : `Σ W·dtf / r / PART_CHAMP` = 310,712 Md€ = 3,4726 % de 8 947,629 (r = 3 %).
- Gain des droits, extrapolé par `F_DR = D0/1e9/D_LOG_FR = 0,938513` : (a) prix rigides 0 ; (b) `eco/(1+DT)/(ρ+r)` :
  +1,1171 % ; (c) `eco/r` avec `eco = d0/2` : +2,4436 %. Nets : (a) −3,4726 % ; (b) −2,3555 % ; (c) −1,0290 %.
- Phrase de la note : « la taxe seule ferait baisser la valeur des logements des ménages d'environ 3,5 %, la baisse des
  droits la relève de 0 à 2,4 points » = 3,4726 et (0 ; 2,4436) ; « de l'ordre de 2 % » ≈ 2,3555 (cas b) ou 2,2508 (κ = 0,5
  de `f3`). Le code ne désigne pas lequel des deux est « l'ordre de 2 % ».
- Ensemble des biens (`f4:130-131`) : perte 500 ; gain (c) = DEMI/0,03 = 269,159 ; net 230,841 Md€ (identique à κ = 1).

---------------------------------------------------------------------------------------------------------------------

## 9. Étape 8 — Trajectoire annuelle 2027-2040 (`f3:164-187`)

### 9.1 Hypothèses (définies `fc:303-310`, reprises `f3:78-79` et `f5:36-37`)

| Paramètre | Valeur | Unité | Commentaire / source citée dans le code | Statut |
|---|---|---|---|---|
| DEBUT | 2028 | année | `parametres.json["annee_depart_reformes"]` (`f3:54` ; défaut 2029 si absent) | HYP [C] |
| n (paliers) | 3 | — | `f3:164` | HYP [C] |
| PHI | 0,03 | part des ventes annuelles par point de baisse annoncée | décalage de décembre à janvier ; « Bérard et Trannoy 2018 : +26 % de ventes le mois précédant une hausse de 0,7 point » | HYP [H] |
| I_REP | 0,03 | /an | intérêt du report, « taux d'emprunt de l'État, nominal » | HYP [C] |
| H_REP | 1/15 = 0,0666667 | /an | part du stock remboursée chaque année (vente, succession) | HYP [H] |
| ELIG | 0,25 | part | part des hausses des propriétaires occupants due par des ménages modestes | HYP [H] |
| RECOURS | 0,5 | part | recours au report parmi les éligibles | HYP [H] |
| DED_IS | 0,20 | taux effectif | « IS des entreprises (25 % × ~80 % bénéficiaires) » | HYP [H] |
| DED_BAIL | 0,25 | taux effectif | « bailleurs au réel (IR + prélèvements sociaux ≈ 40 % × ~60 % au réel) » | HYP [H] |
| T | 0,0580665 | taux | section 3 | OBS |
| D_FR, DEMI | 16,149562 ; 8,074781 | Md€ | section 3 | DED |
| entr_is (B) | 0,2119923 | part | section 4.4 | DED/HYP (HLM 603) |
| hausse_po_fr, hausse_bailleurs_fr (B_E15) | 4,715860 ; 2,494489 | Md€ | section 7.3 | DED (modèle) |

### 9.2 Formules, pour chaque année a = 2027, …, 2040

```
pas[a]  = min(max(a − DEBUT + 1, 0), n) / n                  # f3:166  → 2027 : 0 ; 2028 : 1/3 ; 2029 : 2/3 ; 2030+ : 1
tx[a]   = T × (1 − 0,5 × pas[a]) ; tx[2026] = T              # f3:167-168
f       = pas[a]
tf      = E × f                                               # f3:172  taxe nouvelle recouvrée l'année a
dm      = −DEMI × f                                           # f3:173  droits perdus (même calendrier que la taxe)
d_suiv  = 100 × (tx[a] − tx[a+1])  si a+1 ≤ 2040, sinon 0     # f3:174  baisse annoncée pour le 1er janvier suivant (points)
d_pts   = 100 × (tx[a−1] − tx[a])                             # f3:175  baisse intervenue le 1er janvier de a (points)
cal     = −PHI·d_suiv·D_FR·tx[a]/T + PHI·d_pts·D_FR·tx[a]/T   # f3:176  ventes perdues en a / retrouvées en a
nouveau = ELIG × RECOURS × hausse_po_fr × f                   # f3:177
remb    = H_REP × stock(a−1) × (1 + I_REP)                    # f3:178
stock(a)= stock(a−1) × (1 + I_REP) + nouveau − remb           # f3:179  stock(2026) = 0
rep     = −(nouveau − remb)                                   # f3:180
ded     = −pas[a−1] × (DED_IS × E × entr_is + DED_BAIL × max(hausse_bailleurs_fr, 0))   # f3:181-182
net     = tf + dm + cal + rep + ded                           # f3:183
```

Arrondi : chaque poste est stocké arrondi à 10⁻³ (`f3:184-185`) ; le net est arrondi après somme des valeurs exactes.

### 9.3 Calendrier des ventes : pourquoi −0,47 Md€ en 2027

Mécanique : la baisse du taux au 1er janvier de l'année a+1 est connue pendant l'année a ; une part `PHI` des ventes
annuelles par point de baisse annoncée est reportée de décembre de a à janvier de a+1. Les droits de ces ventes sont
perdus en a au taux tx[a] et retrouvés en a+1 au taux tx[a+1]. Les droits annuels à un taux x valent D_FR × x/T.

Pas de baisse : 100 × T × 0,5/3 = 0,9677750 point par palier (5,81 → 4,84 → 3,87 → 2,90 %).

| Année | tx[a] (%) | d_pts | d_suiv | perdu = PHI·d_suiv·D_FR·tx/T | retrouvé = PHI·d_pts·D_FR·tx/T | cal |
|---|---|---|---|---|---|---|
| 2027 | 5,80665 | 0 | 0,967775 | 0,03 × 0,967775 × 16,149562 × 1 = 0,468875 | 0 | **−0,4689** |
| 2028 | 4,838875 | 0,967775 | 0,967775 | × 5/6 = 0,390729 | 0,390729 | 0 |
| 2029 | 3,871100 | 0,967775 | 0,967775 | × 4/6 = 0,312583 | 0,312583 | 0 |
| 2030 | 2,903325 | 0,967775 | 0 | 0 | × 3/6 = 0,234437 | **+0,2344** |
| 2031-2040 | 2,903325 | 0 | 0 | 0 | 0 | 0 |

Le −0,469 de 2027 est donc 3 % × 0,968 point × 16,15 Md€ : la loi votée en 2027 annonce la première baisse au 1/1/2028 et
les ventes de fin 2027 glissent en 2028 (`note.tex` : « l'annonce de la baisse des droits de mutation fait reporter des
ventes de la fin de 2027 au début de 2028 »). En 2028 et 2029, le décalage entrant et le décalage sortant se compensent
exactement (même taux tx[a] appliqué aux deux, même nombre de points). Le cumul 2027-2040 vaut −0,234 Md€ : c'est la
perte de taux sur les ventes décalées (3 paliers × 0,03 × 0,968 × 16,15 × 1/6 = 0,234).

Remarques : les ventes décalées sont valorisées au taux de l'année d'arrivée ; D_FR inclut les autres biens (3,03 Md€),
donc le décalage est appliqué aussi aux locaux et terrains ; aucune hausse durable du volume n'est comptée.

### 9.4 Report de paiement : stock, intérêts, remboursement 1/15

- Chaque année, 25 % × 50 % = 12,5 % de la hausse des propriétaires occupants (part du palier en vigueur) est différée :
  nouveau = 0,125 × 4,715860 × f = 0,589482 × f.
- Le stock porte intérêt à 3 % ; 1/15 du stock (intérêts de l'année compris) est remboursé : remb = (1/15) × 1,03 ×
  stock(a−1) = 0,0686667 × stock(a−1).
- Seuls les flux de caisse comptent : rep = −(nouveau − remb). Les intérêts capitalisés ne sont pas comptés en recette
  tant qu'ils ne sont pas remboursés ; le coût de financement de l'État n'est pas compté.
- Dynamique longue (calcul hors code, mêmes formules prolongées) : stock stationnaire = nouveau/(H(1+I) − I) =
  0,589482/0,0386667 = 15,245 Md€ ; rep stationnaire = +0,457 Md€ ; rep devient positif à partir de 2051 (stock 2050 :
  8,839). En 2040, rep = −0,221 et le stock vaut 5,743 Md€ : **2040 n'est pas un régime permanent** pour ce poste (voir 14).

### 9.5 Déductibilité (année suivante)

`ded(a) = −pas[a−1] × (DED_IS × E × entr_is + DED_BAIL × hausse_bailleurs_fr)` :
- sociétés à l'IS hors HLM : 0,20 × 15 × 0,2119923 = 0,635977 Md€ (20 % est le taux effectif de déduction, 21,2 % la part
  de la taxe nationale payée par ces sociétés) ;
- bailleurs : 0,25 × 2,494489 = 0,623622 Md€ ;
- plein régime : −1,259599 Md€, atteint en 2031 (pas[2030] = 1) ; 2029 : −0,419866 ; 2030 : −0,839733.

Ne sont pas modélisées : la déductibilité de la variation de la part communale pour les entreprises (à somme nulle par
commune pour les logements, pas entre secteurs) ; la déductibilité pour les ménages (impossible en droit actuel pour une
résidence principale).

### 9.6 Table complète B_E15 (E = 15, architecture B, déductibilité incluse) — `foncier3.json["annuel_par_scenario"]["B_E15"]`

| Année | pas | tx DMTO (%) | Taxe sol | DMTO | Cal. ventes | Nouveau report | Remb. | Stock fin | Report | Déduct. | **Net** |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2027 | 0 | 5,81 | 0,000 | 0,000 | −0,469 | 0,0000 | 0,0000 | 0,000 | 0,000 | 0,000 | **−0,469** |
| 2028 | 1/3 | 4,84 | 5,000 | −2,692 | 0,000 | 0,1965 | 0,0000 | 0,196 | −0,196 | 0,000 | **+2,112** |
| 2029 | 2/3 | 3,87 | 10,000 | −5,383 | 0,000 | 0,3930 | 0,0135 | 0,582 | −0,379 | −0,420 | **+3,817** |
| 2030 | 1 | 2,90 | 15,000 | −8,075 | +0,234 | 0,5895 | 0,0400 | 1,149 | −0,550 | −0,840 | **+5,770** |
| 2031 | 1 | 2,90 | 15,000 | −8,075 | 0,000 | 0,5895 | 0,0789 | 1,694 | −0,511 | −1,260 | **+5,155** |
| 2032 | 1 | 2,90 | 15,000 | −8,075 | 0,000 | 0,5895 | 0,1163 | 2,218 | −0,473 | −1,260 | **+5,192** |
| 2033 | 1 | 2,90 | 15,000 | −8,075 | 0,000 | 0,5895 | 0,1523 | 2,722 | −0,437 | −1,260 | **+5,228** |
| 2034 | 1 | 2,90 | 15,000 | −8,075 | 0,000 | 0,5895 | 0,1869 | 3,206 | −0,403 | −1,260 | **+5,263** |
| 2035 | 1 | 2,90 | 15,000 | −8,075 | 0,000 | 0,5895 | 0,2201 | 3,671 | −0,369 | −1,260 | **+5,296** |
| 2036 | 1 | 2,90 | 15,000 | −8,075 | 0,000 | 0,5895 | 0,2521 | 4,119 | −0,337 | −1,260 | **+5,328** |
| 2037 | 1 | 2,90 | 15,000 | −8,075 | 0,000 | 0,5895 | 0,2828 | 4,549 | −0,307 | −1,260 | **+5,359** |
| 2038 | 1 | 2,90 | 15,000 | −8,075 | 0,000 | 0,5895 | 0,3124 | 4,963 | −0,277 | −1,260 | **+5,389** |
| 2039 | 1 | 2,90 | 15,000 | −8,075 | 0,000 | 0,5895 | 0,3408 | 5,360 | −0,249 | −1,260 | **+5,417** |
| 2040 | 1 | 2,90 | 15,000 | −8,075 | 0,000 | 0,5895 | 0,3681 | 5,743 | −0,221 | −1,260 | **+5,444** |

Valeurs exactes non arrondies de quelques cases : DMTO plein = −8,074781 ; 2028 −2,691594 ; 2029 −5,383188 ; report 2028
−0,196494 ; 2029 −0,379475 ; 2030 −0,549546 ; 2032 −0,473175 ; 2040 −0,221413. Cumul 2027-2040 du net : +64,301 Md€
(somme des nets arrondis du JSON).

Contrôle 2032 : 15 − 8,074781 + 0 − 0,473175 − 1,259599 = 5,192445 → +5,192 (JSON). Contrôle 2040 : 15 − 8,074781 −
0,221413 − 1,259599 = 5,444207 → +5,444.

### 9.7 Variantes d'enveloppe dans foncier3.json (architecture B, déductibilité incluse)

| Scénario | E | tn_sol (%) | moyenne (€) | hausse_po_fr | hausse_bailleurs_fr | Net 2032 | Net 2040 |
|---|---|---|---|---|---|---|---|
| B_substitution | 8,07 | 0,1264 | 155,8 | 2,6365 | 1,3420 | −0,947 | −0,806 |
| B_E9 | 9 | 0,1416 | 173,7 | 2,9127 | 1,4967 | −0,123 | +0,033 |
| B_E10 | 10 | 0,1582 | 193,0 | 3,2111 | 1,6630 | +0,763 | +0,935 |
| B_E12 | 12 | 0,1918 | 231,6 | 3,8105 | 1,9956 | +2,535 | +2,739 |
| B_E15 | 15 | 0,2437 | 289,5 | 4,7159 | 2,4945 | +5,192 | +5,444 |
| B_E18 | 18 | 0,2972 | 347,5 | 5,6252 | 2,9934 | +7,849 | +8,150 |
| A_E15 | 15 | 0,1924 | 300,5 | 4,9490 | 2,4965 | +5,242 | +5,507 |

`par_point.net_permanent_par_md_enveloppe` (B) = (8,150 − 0,033)/9 = 0,9019 Md€ net par Md€ d'enveloppe (« 0,90 » de
l'annexe).

---------------------------------------------------------------------------------------------------------------------

## 10. Étape 9 — Passage au bouclage et aux tableaux de la note

### 10.1 bouclage4.py (`bouclage4.py:14, 24, 37-38`)

`FO = foncier3.json["annuel_par_scenario"][parametres["scenario_foncier"]]` = B_E15 ; `K25 = 1`.

```
foncier_taxe_sol = K25 × taxe_fonciere_nouvelle
foncier_dmto     = K25 × dmto
foncier_autres   = K25 × (net − taxe_fonciere_nouvelle − dmto)      = calendrier + report + déductibilité
```

| Année | foncier_taxe_sol | foncier_dmto | foncier_autres | (somme foncier) |
|---|---|---|---|---|
| 2027 | 0,000 | 0,000 | −0,469 | −0,469 |
| 2028 | 5,000 | −2,692 | −0,196 | 2,112 |
| 2029 | 10,000 | −5,383 | −0,800 | 3,817 |
| 2030 | 15,000 | −8,075 | −1,155 | 5,770 |
| 2031 | 15,000 | −8,075 | −1,770 | 5,155 |
| 2032 | 15,000 | −8,075 | −1,733 | 5,192 |
| 2033 | 15,000 | −8,075 | −1,697 | 5,228 |
| 2034 | 15,000 | −8,075 | −1,662 | 5,263 |
| 2035 | 15,000 | −8,075 | −1,629 | 5,296 |
| 2036 | 15,000 | −8,075 | −1,597 | 5,328 |
| 2037 | 15,000 | −8,075 | −1,566 | 5,359 |
| 2038 | 15,000 | −8,075 | −1,536 | 5,389 |
| 2039 | 15,000 | −8,075 | −1,508 | 5,417 |
| 2040 | 15,000 | −8,075 | −1,481 | 5,444 |

Note : `foncier_autres` est calculé à partir des valeurs arrondies du JSON (ex. 2032 : 5,192 − 15 + 8,075 = −1,733 ; en
valeurs exactes −1,732774).

### 10.2 Tableaux 1 et 3 (`tableaux_v7.py:46-53, 74, 120-131`)

`F32 = fon("2032")`, `FC = fon("2040")` (CR = "2040", `tableaux_v7.py:22`).

| Ligne | 2032 | À terme (2040) | Statut affiché |
|---|---|---|---|
| Taxe nationale sur la valeur du sol (taux 0,24 %) | +15,0 | +15,0 | HYP |
| Déductibilité de la taxe sur le sol, calendrier de recouvrement | −1,7 (= −0,473 report − 1,260 déductibilité + 0 calendrier) | −1,5 (= −0,221 − 1,260) | DED |
| Droits de mutation divisés par deux | −8,1 | −8,1 | OBS |
| Taxe communale sur la valeur de marché | 0,0 | 0,0 | HYP |
| **Solde** | **+5,2** (5,192) | **+5,4** (5,444) | |

La ligne « −1,7 / −1,5 » ne contient **aucun calendrier des ventes** en 2032 et 2040 (il est nul) : c'est le report de
paiement plus la déductibilité. Le −0,469 de 2027 et le +0,234 de 2030 passent par cette même ligne `foncier_autres` dans
le bouclage annuel.

---------------------------------------------------------------------------------------------------------------------

## 11. Étape 10 — Variantes −50 % à −100 % (`f5`, sortie `foncier5.md` / `foncier5.json`, tableau 7)

### 11.1 Entrées

- `PARTS = foncier3.json["parts_recette_nationale"]` ; architecture B ; `D_FR, T, K` de `fc` ; `R = 0,03` (`f5:32-35`).
- `SOL = SOL_TOT = 6 655,874` ; `BATI = BATI_TOT = 6 559,751` ; `REC_COMM = 45,307572` ; `NLOG` ; `CHAMP = PART_CHAMP`.
- `DEBUT = 2028` (lu dans `parametres.json`, défaut 2028 ici, `f5:39`), `N = 3`.

### 11.2 Interpolation des hausses PO et bailleurs (`f5:41-46`)

Moindres carrés de degré 1 sur les six scénarios `B_*` de `foncier3.json` (E = 9, 10, 12, 15, 18 et 8,07) :

```
PO(E)   = 0,30104351 × E + 0,20261785      (Md€)
BAIL(E) = 0,16629924 × E − 8,8e−16          (Md€)
ECART   = max |PO(E_k) − hausse_po_fr(E_k)| = 0,0046395 Md€   (atteint à E = 8,07 : 2,632039 contre 2,636482)
```

Valeurs utilisées : E = 8,200194 → PO = 2,671233, BAIL = 1,363686 ; E = 16,390740 → PO = 5,136944, BAIL = 2,725768 ;
E = 15 → PO = 4,718270 (foncier3 exact : 4,715860 ; l'écart sur le report 2040 est de 0,0001 Md€).

### 11.3 Trajectoire avec une baisse x des droits (`f5:49-69`)

Identique à 9.2, avec trois changements :
- `tx[a] = T × (1 − x × pas[a])` ; `dm = −x × D_FR × f` (au lieu de 0,5 et DEMI) ;
- `po = max(PO(E), 0)`, `bail = max(BAIL(E), 0)` ;
- `ded = … si deduc sinon 0` (variante sans déductibilité = scénario central de `f5`).
Les valeurs ne sont pas arrondies avant le calcul du net (arrondi à 10⁻³ seulement dans le JSON, `f5:107`).

Pas de palier pour x : 100 × T × x/3 ; x = 0,5 : 0,967775 point ; x = 1 : 1,935550 point.

### 11.4 Taux et taxe qui annule le solde 2040 (`f5:72-83`)

```
taux_sol(E) = 100 × E / (SOL − E/R)                     # même formule que f3 (κ = 0, r = 3 %)
e_neutre(x, deduc) : bisection sur [0 ; 40], 60 itérations ; si net_2040(m) < 0 alors lo = m sinon hi = m ; renvoie (lo+hi)/2
```

En régime de 2040, `net_2040(E) = E − x·D_FR + rep_2040(PO(E)) + ded(E)` avec `rep_2040 = −(nouveau − remb_2040)` et
`ded = −(0,20 × 0,2119923 + 0,25 × 0,16629924) × E = −0,083973 × E`. Sans déductibilité : E ≈ x·D_FR − rep_2040. Avec :
E ≈ (x·D_FR − rep_2040)/0,916027 : la déductibilité ôte 8,40 % du rendement (« environ un dixième »).

### 11.5 Tableau des variantes (`foncier5.json["variantes"]`)

| x | Coût x·D_FR | E sans déduct. | taux_sol (%) | €/logement | Net 2032 | Net 2040 | E avec déduct. | taux (%) |
|---|---|---|---|---|---|---|---|---|
| 0,5 | 8,074781 | 8,200194 | 0,128479 | 158,289 | −0,143 | −0,000 | 8,963697 | 0,141003 |
| 0,6 | 9,689737 | 9,838304 | 0,155474 | 189,909 | −0,2 | −0,000 | 10,754326 | 0,170774 |
| 0,7 | 11,304694 | 11,476413 | 0,182940 | 221,530 | −0,2 | −0,000 | 12,544956 | 0,201115 |
| 0,8 | 12,919650 | 13,114522 | 0,210888 | 253,150 | −0,2 | −0,000 | 14,335586 | 0,232042 |
| 0,9 | 14,534606 | 14,752631 | 0,239331 | 284,770 | −0,2 | −0,000 | 16,126216 | 0,263572 |
| 1,0 | 16,149562 | 16,390740 | 0,268282 | 316,391 | −0,274 | −0,000 | 17,916846 | 0,295724 |

(Net 2032 à une décimale pour 0,6 à 0,9, tel que dans `foncier5.md` ; valeurs exactes dans `foncier5.json`.)

Exemple −50 % : taux = 820,0194/(6 655,874 − 8,200194/0,03) = 820,0194/6 382,5342 = 0,128479 % ; €/logement = 8,200194e9 ×
0,6214249 × 0,9462948 / 30 464 194,77 = 158,29 €.

### 11.6 Trajectoire −50 % (x = 0,5 ; E = 8,200194 ; sans déductibilité)

Recalcul indépendant (identique à `foncier5.json["variantes"]["50"]["annuel"]`) :

| Année | pas | tx (%) | Taxe sol | DMTO | Cal. (perdu / retrouvé) | Nouveau | Remb. | Stock | Report | Déduct. | **Net** |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2027 | 0 | 5,8066 | 0,000 | 0,000 | −0,4689 (−0,4689 / 0) | 0,0000 | 0,0000 | 0,0000 | 0,000 | 0 | **−0,469** |
| 2028 | 1/3 | 4,8389 | 2,733 | −2,692 | 0,0000 (−0,3907 / +0,3907) | 0,1113 | 0,0000 | 0,1113 | −0,111 | 0 | **−0,069** |
| 2029 | 2/3 | 3,8711 | 5,467 | −5,383 | 0,0000 (−0,3126 / +0,3126) | 0,2226 | 0,0076 | 0,3296 | −0,215 | 0 | **−0,131** |
| 2030 | 1 | 2,9033 | 8,200 | −8,075 | +0,2344 (0 / +0,2344) | 0,3339 | 0,0226 | 0,6508 | −0,311 | 0 | **+0,049** |
| 2031 | 1 | 2,9033 | 8,200 | −8,075 | 0 | 0,3339 | 0,0447 | 0,9595 | −0,289 | 0 | **−0,164** |
| 2032 | 1 | 2,9033 | 8,200 | −8,075 | 0 | 0,3339 | 0,0659 | 1,2563 | −0,268 | 0 | **−0,143** |
| 2033 | 1 | 2,9033 | 8,200 | −8,075 | 0 | 0,3339 | 0,0863 | 1,5416 | −0,248 | 0 | **−0,122** |
| 2034 | 1 | 2,9033 | 8,200 | −8,075 | 0 | 0,3339 | 0,1059 | 1,8159 | −0,228 | 0 | **−0,103** |
| 2035 | 1 | 2,9033 | 8,200 | −8,075 | 0 | 0,3339 | 0,1247 | 2,0796 | −0,209 | 0 | **−0,084** |
| 2036 | 1 | 2,9033 | 8,200 | −8,075 | 0 | 0,3339 | 0,1428 | 2,3331 | −0,191 | 0 | **−0,066** |
| 2037 | 1 | 2,9033 | 8,200 | −8,075 | 0 | 0,3339 | 0,1602 | 2,5768 | −0,174 | 0 | **−0,048** |
| 2038 | 1 | 2,9033 | 8,200 | −8,075 | 0 | 0,3339 | 0,1769 | 2,8111 | −0,157 | 0 | **−0,032** |
| 2039 | 1 | 2,9033 | 8,200 | −8,075 | 0 | 0,3339 | 0,1930 | 3,0363 | −0,141 | 0 | **−0,015** |
| 2040 | 1 | 2,9033 | 8,200 | −8,075 | 0 | 0,3339 | 0,2085 | 3,2528 | −0,125 | 0 | **−0,000** |

Le solde 2032 (−0,143) est négatif parce que le report de paiement n'a pas atteint son niveau de 2040 (−0,268 contre
−0,125) ; c'est ce que dit la note du tableau 7.

Variante −50 % **avec** déductibilité (E = 8,963697 ; PO = 2,901 ; BAIL = 1,4907) : nets 2027 −0,469 ; 2028 +0,175 ; 2029
+0,108 ; 2030 +0,284 ; 2031 −0,178 ; 2032 −0,155 ; 2033 −0,133 ; 2034 −0,112 ; 2035 −0,091 ; 2036 −0,071 ; 2037 −0,052 ;
2038 −0,034 ; 2039 −0,017 ; 2040 0,000 ; déductibilité pleine −0,7527 (dès 2031), report 2032 −0,291, 2040 −0,136 (calcul
indépendant ; `foncier5.json` ne stocke pas cette trajectoire).

Variante −100 % (E = 16,390740, sans déductibilité) : tx 5,8066 → 3,8711 → 1,9356 → 0 ; nets 2027 −0,938 ; 2028
−0,134 ; 2029 −0,253 ; 2030 −0,357 ; 2031 −0,315 ; 2032 −0,274 ; 2033 −0,235 ; 2034 −0,197 ; 2035 −0,161 ; 2036
−0,126 ; 2037 −0,093 ; 2038 −0,061 ; 2039 −0,030 ; 2040 −0,000. Calendrier : −0,9377 en 2027 (0,03 × 1,93555 × 16,149562),
0 ensuite, et **aucune** récupération en 2030 (ventes retrouvées au taux nul). Report 2040 −0,241 ; stock 2040 6,255.

### 11.7 Repère « 15 Md€ » (`f5:112-117`)

`trajectoire(15, 0,5, deduc)` avec PO, BAIL interpolés :
- sans déductibilité : 2027 −0,469 ; 2028 +2,112 ; 2029 +4,237 ; 2030 +6,610 ; 2031 +6,414 ; **2032 +6,452** ; 2033
  +6,488 ; 2034 +6,522 ; 2035 +6,556 ; 2036 +6,588 ; 2037 +6,618 ; 2038 +6,648 ; 2039 +6,676 ; **2040 +6,704** ;
- avec déductibilité : identique à B_E15 de foncier3 (2032 +5,192 ; 2040 +5,444).
Écart à terme : 6,704 − 5,444 = 1,260 = déductibilité pleine. La note : « marge de 5,4 à 6,7 Md€ par an à terme ».

---------------------------------------------------------------------------------------------------------------------

## 12. Étape 11 — Taux communal et options de rendement communal (`f5:125-139`)

### 12.1 Formules

```
E50 = 8,200194 ; s1 = SOL − E50/R = 6 655,874 − 273,339815 = 6 382,534185       # sol après la taxe nationale −50 %
tc(Δ) = (REC_COMM + Δ) / (s1 + BATI/K) = (45,307572 + Δ) / 8 022,471935         # taux moyen sur le sol
taux bâti = tc/K
pa = (SOL_BATI[S14] + BATI[S14]/K) / Σ_PRIV (SOL + BATI/K) = 0,6449549          # part A des logements des ménages
moyenne(Δ) = Δ × 1e9 × pa × CHAMP / NLOG                                       # €/logement
```

La hausse communale n'est pas capitalisée (s1 ne dépend que de la taxe nationale) ; la part des ménages est celle de la
base sol + bâti/4 avant capitalisation.

### 12.2 Valeurs (`foncier5.json["communal"]`)

| Δ (Md€) | tc sol (%) | tc bâti (%) | €/logement |
|---|---|---|---|
| 0 | 0,564758 | 0,141190 | 0 |
| 2,5 | 0,595921 | 0,148980 | 50,085 |
| 5 | 0,627083 | 0,156771 | 100,170 |
| 10 | 0,689408 | 0,172352 | 200,339 |

Calcul +2,5 : 2,5e9 × 0,6449549 × 0,9462948 / 30 464 194,77 = 50,08 € ; écart de taux 2,5/8 022,4719 = 0,031163 point
(« 0,03 point »). Pour mémoire, le taux communal moyen du scénario B_E15 (s1 = 6 155,874) est 0,581178 % : il dépend de E
par la capitalisation de la taxe nationale.

Contrôle de sensibilité (hors code) : avec la part des ménages recalculée sur les valeurs capitalisées
((4 136,126 × 6 382,534/6 655,874 + 4 857,194/4)/8 022,472 = 0,64575), la hausse serait 50,14 € au lieu de 50,08 € :
négligeable.

---------------------------------------------------------------------------------------------------------------------

## 13. Autres chiffres de la note recalculés

| Phrase de note.tex | Calcul | Résultat |
|---|---|---|
| « sur un terrain de 200 000 euros, elle coûte environ 490 euros par an » | 0,0024366970 × 200 000 | 487,34 € (part nationale seule ; la part communale du sol, 0,5812 %, s'y ajoute : 1 162,36 €, total 1 649,70 € = `g6.B_E15.nu`) |
| « que le terrain soit vide ou porte un immeuble de 600 000 euros » | part nationale sur le bâti = 0 en B | vrai pour la part nationale ; la part communale du bâti vaut 0,1452946 % × 600 000 = 871,77 € (`g6.B_E15.construire`), contre 2 148,85 € aujourd'hui (TAU0 × 600 000) |
| « Au taux national de 0,24 %, [la valeur] baisse de 0,24/3,24, soit 7,5 % » | 0,24367/3,24367 | 7,512 % (0,24/3,24 = 7,41 %) |
| « Chaque point de droits de mutation représente 2,8 Md€ » | 16,149562/5,80665 | 2,7812 |
| « environ 300 euros par logement » | section 7.2 | 289,55 € |
| tab3 « Assiette du sol : 6 156 Md€ » | 6 655,874 − 500 | 6 155,874 |
| tab1 « Droits de mutation 17,7 → 8,1 » | section 3.5 | 17,658 → 8,075 |
| « solde … −0,5 Md€ en 2027 » (ensemble des mesures) | foncier 2027 = −0,469 ; autres mesures 0 en 2027 dans `bouclage4.json` (solde 2027 = −0,469) | −0,469 |

---------------------------------------------------------------------------------------------------------------------

## 14. Approximations et hypothèses non vérifiées

1. **« À terme » = 2040, pas le régime permanent.** Le report de paiement est encore à −0,221 (B_E15) et −0,125 (−50 %) en
   2040, alors que son régime stationnaire est positif (+0,457 et +0,259) : le stock (5,74 Md€ en 2040 pour B_E15) tend
   vers 15,25 Md€, les remboursements avec intérêts à 3 % dépassent les nouveaux reports dès 2051. Conséquences : le
   solde permanent B_E15 serait 15 − 8,075 − 1,260 + 0,457 = +6,12 Md€ au lieu de +5,44 ; et la taxe qui « finance
   exactement » la baisse de 50 % en régime stationnaire serait 8,0748 − 0,259 ≈ 7,82 Md€ (approximation : PO linéaire en
   E) au lieu de 8,20. Le choix 2040 est prudent pour la recette mais la phrase « finance exactement à terme » dépend de
   l'horizon tronqué. Par ailleurs I_REP = 3 % est un taux **nominal** (commentaire `fc:305`) appliqué à des montants en
   Md€ de 2025 : en termes réels le remboursement est surestimé.
2. **Capitalisation intégrale et immédiate** (r = 3 %, κ = 0, ΔS = −E/r) : hypothèse théorique (audit §2.4 (a)) ; la note
   cite Bozio et al. (IPP n° 71, 93 à 96 % de capitalisation des hausses de taxe foncière à 3 %), non relu ici. La
   capitalisation n'est appliquée ni à la part communale, ni à l'assiette des droits de mutation restants (la baisse du
   prix des biens réduirait les 8,07 Md€ de droits restants ; non compté, audit §2.6 Q3).
3. **D_FR** repose sur deux séries non revérifiées (CYCLE « CSL 2025 », DMTO_TOT « OFGL ») et sur une correction
   proportionnelle RAP_PERM = 0,96687 identique pour les autres biens ([S, non vérifié] dans le code). L'audit cite
   « × 0,9655 », valeur qui n'apparaît pas dans le code.
4. **Aucune réaction des volumes de ventes** dans la trajectoire ; avec σ = 6 %/pt, le coût de la moitié serait 6,59 au
   lieu de 8,07 Md€ (`foncier.json`). Choix prudent.
5. **Année de ventes 2025** : 8,07 Md€ pour la moitié ; 7,21 aux ventes 2023-2024, 10,01 à celles de 2022.
6. **Parts sectorielles fixes** : la part des logements des ménages (0,6214 en B) et des sociétés à l'IS hors HLM
   (0,2120) est calculée sur les valeurs **avant** capitalisation, avec un taux national uniforme ; HLM_SOL = 603 Md€
   (« majorant ») n'a pas été recalculé ici ; HLM_BATI = tous les logements des sociétés non financières (1 087,4).
7. **Extrapolation par PART_CHAMP** : les agrégats Insee (S14) sont France entière, mais `PART_CHAMP` rapporte les
   logements du modèle aux logements des particuliers de **métropole** (32 193 133). La moyenne par logement vaut donc
   E × men_log / 32,19 M : elle répartit la charge des ménages (DOM compris dans l'assiette Insee) sur les seuls logements
   de métropole. Le nombre de logements des particuliers des DOM n'a pas été vérifié ; l'effet est une légère surestimation
   de la moyenne par logement (ordre de quelques %).
8. **S14 N2111** comprend le sol sous tous les bâtiments des ménages (y compris non résidentiels et entrepreneurs
   individuels) ; il est traité comme « logements des ménages ». Les terrains nus des ménages (451,9) sont dans `nus`.
9. **Taux effectifs de déductibilité** DED_IS = 0,20 et DED_BAIL = 0,25 : hypothèses (décompositions « 25 % × ~80 % » et
   « ≈ 40 % × ~60 % » non sourcées). La déductibilité des variations de la part communale pour les entreprises n'est pas
   comptée.
10. **PHI = 3 % par point** : calibrage approximatif sur Bérard et Trannoy (2018) (« +26 % de ventes le mois précédant une
    hausse de 0,7 point ») ; la conversion en part des ventes annuelles n'est pas détaillée dans le code.
11. **ELIG = 25 %, RECOURS = 50 %, H_REP = 1/15** : hypothèses sans source.
12. **Interpolation linéaire des hausses PO** dans `f5` : erreur maximale 0,0046 Md€ sur la hausse, soit ≤ 0,0006 Md€ sur
    le report (×0,125).
13. **REC_COMM = 45,31 Md€** est construite (TAU0 × biens bâtis privés) ; elle ne sert qu'aux taux communaux affichés.
14. **Valeurs du modèle communal** : prix médians DVF 2023-2024 non recalés sur 2025 (prix 2025 inférieurs de 1,5 %,
    docstring `sm:12-13`) ; part du sol par résidu pour les appartements ; taxe actuelle proportionnelle à la valeur dans
    chaque commune.
15. **Non vérifié ici** : les taux légaux (art. 1594 D, 1584, 1647 V CGI), l'affectation des frais d'assiette (inclus dans
    T = 5,807 % alors que `foncier5.md` parle de « part départementale et communale »), le chiffre 19,2 Md€ (Insee IA 91),
    les données DVF et REI elles-mêmes.

---------------------------------------------------------------------------------------------------------------------

## 15. Divergences entre code et textes

| # | Texte | Ce qu'il dit | Ce que donne le code | Écart |
|---|---|---|---|---|
| 1 | `annexe_foncier.tex` §Trajectoire et tableau `tab:fon4_traj` | « premier avis à l'automne 2029 ; part nationale par tiers en 2029, 2030 et 2031 » ; taxe +5,0 en 2029, net −0,5 en 2028, +2,1 en 2029 | départ 2028 (`parametres.json`) : taxe +5,0 en 2028, net −0,469 en 2027, +2,112 en 2028 | toute la table est décalée d'un an (colonnes 2028-2032 de l'annexe = 2027-2031 du JSON) ; idem tableau `tab:fon4_var` (colonnes « 2029 / 2031 » = valeurs 2028 / 2030 du JSON) |
| 2 | `audit_chiffrages.tex` §2.4-2.5 | « Un tiers en 2029 » ; « Ventes retardées en 2028 −0,47 … baisse annoncée pour 2029 » ; report « 0,51 en 2032, 0,25 à terme » ; solde 2032 « 15 − 8,07 − 1,26 − 0,51 » | ventes retardées en **2027** ; report −0,473 en 2032, −0,221 en 2040 ; solde 2032 = 15 − 8,075 − 1,260 − 0,473 = 5,192 | audit établi avec départ 2029 (le même 5,2 sort par compensation d'arrondis) |
| 3 | `audit_chiffrages.tex` §2.5 | « Les sociétés à l'IS hors HLM paient 20 % de la taxe … à un taux effectif de 21,2 % » | part payée entr_is = 21,2 % ; taux effectif DED_IS = 20 % | rôles inversés ; produit identique (0,636 Md€) |
| 4 | `audit_chiffrages.tex` §2.2 | facteur « × 0,9655 » | RAP_PERM = 0,966866 | 16,703 × 0,9655 = 16,127 contre 16,150 |
| 5 | `tab3.tex`, `tab1.tex` | ligne « Déductibilité de la taxe sur le sol, calendrier (de recouvrement) » −1,7 / −1,5 | = report de paiement (−0,473 / −0,221) + déductibilité (−1,260) ; calendrier des ventes nul en 2032 et 2040 | libellé trompeur : le report de paiement n'est pas nommé |
| 6 | `tab3.tex` | DMTO divisés par deux, statut « OBS » | DEMI est déduit d'une simulation (D0 du modèle / F_2324, correction RAP_PERM) | statut plutôt DED/simulation |
| 7 | `tab1.tex` | DMTO 2025 = 17,7, « Après réforme » 8,1 ; total foncier 61,8 → 67,3 | solde −8,075 par rapport à 16,150 ; 17,658 − 16,150 = 1,508 non réparti (0,553 majoration, 0,955 inexpliqué) ; colonne « Après » sans la déductibilité/report | 67,3 − 61,8 = +5,42 ≈ solde +5,44 par coïncidence de −1,508 et −1,481 |
| 8 | `foncier5_variantes.py` docstring et `foncier5.md` | « scénario central : sans déductibilité » | le scénario central publié (B_E15, tab3, bouclage4) **inclut** la déductibilité (−1,260) | deux conventions coexistent : tab7 (sans) et tab3 (avec) ; la note les juxtapose (« 5,4 à 6,7 ») |
| 9 | `foncier5.md` | « Recette communale actuelle sur le champ : 45,3 Md€ » | REC_COMM = TAU0 × tous biens bâtis privés France entière (construit) | ni « actuelle » (44,179 Insee ; 42,571 TFPB REI métropole), ni « sur le champ » du modèle |
| 10 | `annexe_foncier.tex` | « payée à 62,1 % par les logements des ménages, 8,5 % par les terrains non bâtis et 30,3 % par les sociétés » | parts qui se recouvrent (nus des sociétés comptés deux fois, S15 omis) : somme 100,9 % | 0,9 point |
| 11 | `bouclage4.py` docstring ; `note.tex` ligne 2 (commentaire) ; `foncier4_calculs.py` docstring ; `foncier4.md` | scénario « B_E10 » | `parametres.json` → B_E15 ; `f4:35` REC = "B_E15" | commentaires périmés (les chiffres suivent bien B_E15) |
| 12 | `parametres.json` | `"architecture_fonciere": "C : taxe communale inchangée + taxe nationale …"` | les scripts utilisent l'architecture B (part communale à double taux sol = 4 × bâti) ; la note décrit B | champ descriptif non lu ; désignation « C » incohérente avec B |
| 13 | `fc` trajectoire et `foncier.json` | `premier_avis = 2029`, `annuel` (architecture A) | non utilisés par la note ; f3 part en 2028 | sortie périmée qui peut induire en erreur (ex. `foncier.json["annuel"]["2029"]` ≠ chiffres de la note) |
| 14 | `foncier.json["par_point"]` | 0,01 point = 0,747 Md€ | base A (sol + bâti/4) ; en B, 0,01 point = 0,616 Md€ | la note (0,05 point ≈ 3 Md€) suit B, à juste titre |
| 15 | `note.tex` (capitalisation) | « valeur … baisse de 0,24/3,24, soit 7,5 % » | 0,24367/3,24367 = 7,512 % | arrondi intermédiaire (0,24/3,24 = 7,41 %) ; le 7,5 % est juste |
| 16 | `audit_chiffrages.tex` §2.5 | « Un point de taux vaut 2,78 Md€, ce qui correspond à 277 Md€ de ventes » | D_FR/T = 278,1 Md€ | 1 Md€ |
| 17 | `annexe_foncier.tex` §Variantes | « Seule substitution aux droits (8,1 Md€) : net −0,8 Md€ par an » | B_substitution : 2040 −0,806 ; 2032 −0,947 | conforme pour 2040 ; non « par an » (−0,95 en 2032) |
| 18 | `foncier5.md` | « part départementale et communale, taux de 5,81 % » | T inclut les frais d'assiette (0,1067 point) | libellé incomplet |

Points vérifiés **conformes** entre code et note : 15 Md€ ; 0,244 % ; 6 156 Md€ ; 7,5 % ; −8,1 ; 16,1 ; 2,8 Md€/point ;
−1,7/−1,5 ; +5,2/+5,4 ; −0,5 en 2027 ; ≈ 300 € ; 490 € ; 3 Md€ par 0,05 point ; 3,5 % et 0 à 2,4 points ; tableau 7
entier (6 lignes) ; +6,7/+5,4 ; +50 € et 0,03 point par 2,5 Md€ communaux ; « environ un dixième » (8,4 %).


---

# 3. Impôt sur les sociétés (IS) — dossier de calcul complet

Rédigé le 16/12/2026 à partir du code et des sorties JSON présents dans le dépôt `fiscalite/` (aucun script de la chaîne n'a été relancé ; les valeurs intermédiaires absentes des JSON ont été recalculées par réimplémentation des formules, avec `is/simulation_is.py` importé en lecture seule). Toutes les valeurs ci-dessous sont soit lues dans un fichier de sortie (indiqué), soit recalculées et contrôlées contre ces fichiers (écart indiqué).

## 3.0 Conventions de lecture

- **Nombres** : point décimal (notation Python), sauf citations de textes. Md€ = milliards d'euros.
- **Signe** : dans les tables de coût de la déduction de `is3`/`is4` (`brut`, `chemin`, `chemin_gen`), + = coût pour l'État ; dans les tables `annuel`, `annuel_caisse`, `is5.json`, `bouclage4.json` et les tableaux publiés, + = recette, − = coût.
- **Exercice / encaissement (caisse)** : `is3.json["annuel"]` est indexé par *exercice* (année de réalisation du bénéfice). L'impôt d'un exercice e est supposé encaissé en e+1 (solde et acomptes « environ un an plus tard », `is3_reforme.py:365`). `is4.json["annuel_caisse"][a]` = valeur de l'exercice a−1 (`is4_reforme.py:366` `ex = str(a - 1)`), sauf la suppression du CIR (profil propre, hors chaîne publiée). `is5.json`, `bouclage4.json`, tableaux 4 et 8 : années d'encaissement.
- **Euros** : `is3`/`is4` produisent des Md€ *courants* (investissement et bases croissant de 3 %/an après 2027). `is5` convertit en « Md€ de 2025 » en divisant la valeur de l'année d'encaissement a par D(a) = 1.03^(a−2025) (`is5_variantes.py:27`, G = `parametres.json["croissance_nominale"]` = 0.03, AREF = `annee_reference` = 2025). K25 = 1.03^(AREF−2025) = 1 (`is5_variantes.py:28`, `bouclage4.py:26`).
- **Conséquence du décalage d'un an + déflation par l'année d'encaissement** : une grandeur de l'exercice e exprimée en euros de e et proportionnelle à 1.03^(e−2027) vaut, en Md€ de 2025, X_2027 × 1.03^(e−2027) / 1.03^(e+1−2025) = X_2027 / 1.03^3 = X_2027 / 1.092727. Toute série « en régime » de `is3`/`is4` exprimée en euros de 2027 est donc divisée par 1.092727 dans les tableaux publiés.
- **Statuts** (demandés) : **OBS** observé dans une source publiée ; **DED** déduit par calcul d'une donnée observée ; **CAL** calé ; **HYP** hypothèse/choix de l'auteur. Le code utilise ses propres marques ([E] empirique, [S] simulation, [H] hypothèse, [C] choix) ; elles sont citées quand elles existent.
- **Références** `fichier:ligne` : lignes du fichier tel qu'il est au commit `3d91523` (HEAD au 16/12/2026). Chemins relatifs à `fiscalite/`.

### 3.0.1 Chaîne d'exécution et fichiers

| Étape | Script | Lit | Écrit | Rôle pour l'IS |
|---|---|---|---|---|
| 1 | `is/simulation_is.py` (importé, jamais exécuté par la chaîne) | — | rien à l'import (seulement `mkdir(exist_ok=True)` de `is/sorties`) | paramètres de base, plans d'amortissement |
| 2 | `note8p/calculs/is3_reforme.py` | simulation_is | `note8p/sorties/is3.json`, `is3_calculs.txt` | taux réduit, déduction (départs 2027/28/29), niches, table `annuel` par exercice |
| 3 | `note8p/calculs/is4_reforme.py` | `is3.json`, `parametres.json`, variable d'env. `DEDUCTION_TAUX_FINAL` | `is4.json`, `is4_calculs.txt` | facteurs prudents des niches, logiciels acquis, passage à 100 %, table `annuel_caisse` |
| 4 | `note8p/calculs/pal_calculs.py` → `pal_pertes.national()` | `donnees_oat10_bce.csv` | `pal.json` | coût de la revalorisation des déficits |
| 5 | `note8p/calculs/is5_variantes.py` | relance is4 avec `DEDUCTION_TAUX_FINAL`=0.5 puis 1.0, puis sans variable ; `is3.json`, `pal.json`, `parametres.json` | `is5.json`, `is5.md` (et réécrit `is4.json`) | composantes en Md€ de 2025, calendrier « départ 2028 » |
| 6 | `note8p/calculs/bouclage4.py` | `is5.json` (+ foncier, IR, PFU), `pal.json` | `bouclage4.json`, `bouclage4.txt` | lignes `is_net_prudent`, `is_revalorisation_deficits` du solde |
| 7 | `note8p/calculs/tableaux_v7.py` | `is5.json`, `bouclage4.json`, `is4.json` | `tableaux/tab4.tex`, `tableaux_v7.json` | tableau 4 (2032 / à terme) |
| 8 | `note8p/calculs/tableaux_variantes.py` | `is5.json` | `tableaux/tab8.tex` | tableau des variantes 50 % / 100 % |

Paramètres de `note8p/parametres.json` utilisés : `croissance_nominale` = 0.03 ; `annee_reference` = 2025 ; `deduction_taux_final` = 0.5 (« décision du 16/12/2026 » : la note suit le texte, 50 %) ; `doublons_partie3.niches_is_conservees` = [`credits_culture`] ; `doublons_partie3.niches_is_retirees` = [`mecenat_reduction_vers_deduction`, `zonages_fermes_aux_entrants`, `credit_famille`] ; `doublons_partie3.facteurs_prudents` = {mécénat 0.85, culture 0.75, zonages 0.8, famille 0.9}. Le scénario retenu par `bouclage4.py:30` et `tableaux_v7.py:18` est donc `is5.json["50"]`.

État des sorties au moment de la rédaction : `is3.json` et `pal.json` datés du 15/12/2026 09:33 ; `is4.json`, `is5.json`, `bouclage4.json` du 16/12/2026 20:14 ; `tableaux_v7.json`, `tab4.tex`, `tab8.tex` du 16/12/2026 20:16. `is4.json` est la version 50 % (clé `is_reinvest_deduction_75_puis_100` nulle partout), cohérente avec `parametres.json`. Contrôle : la réimplémentation de `is3` (déduction, 3 départs) reproduit `is3.json` à 0 près (écart max 0.0e+00) ; celle de `is4` (TF = 0.5) reproduit `is4.json` à 0 près sur les clés de réinvestissement.

## 3.1 Paramètres de base (`is/simulation_is.py`)

Ce module fixe les hypothèses communes ; `is3_reforme.py:29-30` et `is4_reforme.py:38-40` l'importent.

| Nom | Ligne | Formule / valeur dans le code | Valeur numérique | Unité | Source citée dans le code | Statut |
|---|---|---|---|---|---|---|
| TAU | 21 | 0.25 | 0.25 | taux | « taux normal (droit permanent, sans contribution exceptionnelle) » | OBS (droit) |
| I_2025 | 22 | 75.5 + 8.5 | 84.0 | Md€ 2025 | « autres machines et équipements + TIC des SNF, 2025 (Insee 8.212) » | OBS (somme) |
| G | 23 | 0.03 | 0.03 | /an | « croissance nominale de l'investissement » | HYP |
| AN1 | 24 | 2027 | 2027 | année | première année de la réforme (repère t = 0) | HYP (convention) |
| I1 | 25 | I_2025 × (1+G)^(AN1−2025) | 89.1156 | Md€ 2027 | 84.0 × 1.0609 | DED |
| PARTS | 26 | (0.60, 0.75, 0.90) | 0.75 retenu (`is3_reforme.py:36` PART = 0.75 ; `is4_reforme.py:248` PART_IMP = 0.75) | part | « part de cet investissement faite par des sociétés imposables (non mesurée) » | HYP |
| R | 27 | 0.05 | 0.05 | /an | taux d'actualisation nominal (entreprises et État) | HYP |
| DUREE | 28 | 7 | 7 | ans | « durée d'amortissement type des machines » | HYP |
| H | 29 | 40 | 40 (is3/is4 utilisent leur propre H = 60) | ans | horizon | — |
| BASE_NORMALE | 36 | 256.8 | 256.8 | Md€ (exercice 2025) | DGFiP Statistiques n° 51 (sept. 2026), graphique 2 | OBS (provisoire) |
| BASE_REDUITE | 37 | 30.6 | 30.6 | Md€ (exercice 2025) | idem | OBS (provisoire) |
| BFI | 42 | {2023: .01, 2024: 0, 2025: .01, 2026: .02, 2027: .02} | — | /an | Voies et moyens t. I PLF 2025-2026 ; 2026-2027 : « hypothèse H7 » | OBS 2023-25 / HYP 2026-27 |
| A25 | 43 | Π_{a=2026}^{2027}(1+BFI[a]) | 1.0404 | facteur | 1.02 × 1.02 | DED/HYP |
| AB | 44 | A25 | 1.0404 | facteur | bases 2025 portées en 2027 | DED/HYP |
| R_ETAT | 125 | 0.0325 | 0.0325 | /an | « taux d'emprunt de l'État (hypothèse, 3 à 3,5 %) » | HYP |
| PIB_2027 | 126 | 2991.0 × 1.03^2 | 3173.15 | Md€ | Insee 2025, porté à 3 %/an | DED |
| REDUIT | 128 | (1.7 × (1+G)^(AN1−2019), 0.10 × BASE_REDUITE × AB) | (2.153509138, 3.183624) | Md€ 2027 | 1.7 = 2.2 Md€ (coût officiel 2019, écart de 13 points) ramené à 10 points (ligne 50-53) | DED (bas) / DED (haut) |

Remarques. (i) 1.7 est un arrondi : 2.2 × 10/13 = 1.6923 ; le code utilise 1.7. (ii) Les bases de bénéfice sont portées en 2027 par AB = 1.0404 (croissance du bénéfice fiscal, BFI), alors que l'investissement est porté par 1.03^2 = 1.0609 et que la déflation finale (is5) utilise 1.03 par an : deux taux de croissance coexistent pour 2026-2027. (iii) `I_2025` = 84.0 dans le code ; plusieurs textes écrivent 84,1 (voir § 3.13).

Bases 2027 (`is3_reforme.py:59-61`) : B_N = 256.8 × 1.0404 = 267.17472 ; B_R = 30.6 × 1.0404 = 31.83624 ; POINT = (B_N + B_R)/100 = 2.9901096 Md€ (lu dans `is3.json["bases_2027"]` : 267.17472000000004, 31.83624, 2.9901096000000003).

## 3.2 Plans d'amortissement (`simulation_is.plan`, lignes 57-77)

### 3.2.1 Ce que calcule la fonction

`plan(regime)` renvoie le vecteur d = (d_0, …, d_7) (longueur DUREE+1 = 8) des fractions du prix déduites aux exercices 0 (exercice d'acquisition), 1, …, 7. Somme = 1. Convention de demi-année la première année.

- **Linéaire** (ligne 60) : d = [0.5/7] + [1/7]×6 + [0.5/7] (prorata de demi-année la 1re année, solde la 8e).
- **Dégressif** (lignes 62-74) : taux = 2.25/7 (coefficient 2.25 pour une durée > 6 ans, CGI art. 39 A) ; reste_0 = 1 ; pour k = 0..6 : deg_k = taux × reste_k × (0.5 si k = 0 sinon 1) ; d_k = deg_k si k = 0, sinon max(deg_k, reste_k/(7−k)) (bascule au linéaire sur la durée restante, l'exercice d'acquisition comptant pour une année entière dans les années restant à courir : BOI-BIC-AMT-20-20-30 § 260, commentaire « correction du 16/11/2026 ») ; d_6 = reste_6 (solde) ; d_k = min(d_k, reste_k) ; reste_{k+1} = reste_k − d_k ; d_7 = 0.
- **Mélange** : is3/is4 prennent la moyenne simple des deux plans (« plan actuel moitié linéaire, moitié dégressif [H] », `is3_reforme.py:20`, `chemin_mix` ligne 98-99 ; `is4_reforme.py:263` divise par `len(plans)` = 2). Statut : HYP.

### 3.2.2 Détail du dégressif

| k | reste_k | taux×reste×(0.5 si k=0) | reste/(7−k) | d_k retenu | règle active |
|---|---|---|---|---|---|
| 0 | 1.0000000000 | 0.1607142857 | 0.1428571429 | 0.1607142857 | dégressif |
| 1 | 0.8392857143 | 0.2697704082 | 0.1398809524 | 0.2697704082 | dégressif |
| 2 | 0.5695153061 | 0.1830584913 | 0.1139030612 | 0.1830584913 | dégressif |
| 3 | 0.3864568149 | 0.1242182619 | 0.0966142037 | 0.1242182619 | dégressif |
| 4 | 0.2622385529 | 0.0842909634 | 0.0874128510 | 0.0874128510 | linéaire restant |
| 5 | 0.1748257020 | 0.0561939756 | 0.0874128510 | 0.0874128510 | linéaire restant |
| 6 | 0.0874128510 | 0.0280969878 | 0.0874128510 | 0.0874128510 | solde |

### 3.2.3 Fractions par exercice (k = 0 : exercice d'acquisition)

| k | linéaire 7 ans | dégressif 7 ans | mélange (moyenne) | logiciel acquis 3 ans (`is4_reforme.py:252`) |
|---|---|---|---|---|
| 0 | 0.0714285714 | 0.1607142857 | 0.1160714286 | 0.1666666667 |
| 1 | 0.1428571429 | 0.2697704082 | 0.2063137755 | 0.3333333333 |
| 2 | 0.1428571429 | 0.1830584913 | 0.1629578171 | 0.3333333333 |
| 3 | 0.1428571429 | 0.1242182619 | 0.1335377024 | 0.1666666667 |
| 4 | 0.1428571429 | 0.0874128510 | 0.1151349969 | — |
| 5 | 0.1428571429 | 0.0874128510 | 0.1151349969 | — |
| 6 | 0.1428571429 | 0.0874128510 | 0.1151349969 | — |
| 7 | 0.0714285714 | 0.0000000000 | 0.0357142857 | — |
| Σ | 1.0000000000 | 1.0000000000 | 1.0000000000 | 1.0000000000 |

Plan « bonus » de fraction b (`simulation_is.plan_bonus`, ligne 80-82 ; `is3_reforme.py:94`) : d^b = b·e_0 + (1−b)·d, e_0 = (1, 0, …, 0). La différence au plan ordinaire est d^b − d = b·(e_0 − d) : elle est **linéaire en b**.

### 3.2.4 Valeurs actualisées z(r) = Σ_k d_k/(1+r)^k (`is3_reforme.py:50-51`)

| r | z linéaire | z dégressif | z mélange | z logiciel |
|---|---|---|---|---|
| G = 3 % (sert au coût permanent) | 0.9033910285 | 0.9351299602 | 0.9192604944 | 0.9570135084 |
| R = 5 % (coût actualisé, entreprise) | 0.8472903903 | 0.8966161770 | 0.8719532837 | 0.9304430767 |
| R_ETAT = 3.25 % | 0.8960421342 | 0.9301224012 | 0.9130822677 | 0.9536049735 |
| ρ = 7.1 % (TMEI) | 0.7944579649 | 0.8597012124 | 0.8270795887 | 0.9041739886 |

1 − z(3 %) : linéaire 0.0966089715 ; dégressif 0.0648700398 ; mélange 0.0807395056 ; logiciel 0.0429864916. Ce facteur est le « coût permanent par euro d'investissement de l'année et par point de b » (§ 3.3.4).

## 3.3 Déduction immédiate, équipements (`note8p/calculs/is3_reforme.py`, § 2)

### 3.3.1 Ce qui est calculé

Le coût budgétaire, exercice par exercice, de la déduction immédiate d'une fraction b(t) du prix des équipements neufs éligibles achetés à l'exercice t, le reste suivant le plan ordinaire. Seuls les millésimes achetés depuis la réforme changent de plan ; les anciens gardent leur plan (`simulation_is.py:6-10`).

### 3.3.2 Formules exactes

```
is3_reforme.py:87-95  chemin(reg, bonus):  c = zeros(h+n) ; pour t = 0..h-1 :
    c[t : t+n] += TAU * PART * I1 * CR[t] * ((b(t)*E0 + (1-b(t))*anc) - anc)       # anc = plan(reg), n = 8, h = 60
  => C_reg(e) = TAU*PART*I1 * Σ_{v ≤ e, e-v ≤ 7} 1.03^(v-2027) * b(v) * (E0[e-v] - d_reg[e-v])     (+ = coût)
is3_reforme.py:98-99  chemin_mix = (chemin('lin') + chemin('deg')) / 2
is3_reforme.py:102-105 perm(b, reg) = TAU*PART*b*I1*(1 - z(d_reg, G)) ; perm(b,'mix') = moyenne lin/deg
is3_reforme.py:108-109 va(b, r) = TAU*PART*I1*b*(1 - zmix(r))
is3_reforme.py:115-125 départs s ∈ {2027, 2028, 2029} : t0 = s-2027 ;
    f_prog(t) = 0 si t < t0 ; 0.25 si t = t0 ; 0.5 sinon        (25 % la 1re année puis 50 %)
    brut = chemin_mix(f_prog)[:14]   (exercices 2027..2040, Md€ courants, + = coût)
is3_reforme.py:349   annuel[a]['is_deduction_50_depart_s'] = -brut[a]   arrondi à 3 décimales (ligne 357)
```

Paramètres : TAU = 0.25 (OBS) ; PART = 0.75 (HYP, « part de l'investissement éligible faite par des sociétés imposables : 75 % [H] ») ; I1 = 89.1156 Md€ (DED) ; CR[t] = 1.03^t (HYP G) ; H = 60 ; E0 = (1,0,…,0). Constante TAU×PART×I1 = 16.70917500 Md€.

### 3.3.3 Contribution de chaque millésime (départ 2028, plan mélangé, Md€ courants, + = coût)

Ligne v : TAU×PART×I1×1.03^(v−2027)×b(v)×(e_0 − d_mix)[a−v]. La colonne « total » d'un exercice est la somme verticale ; elle reproduit `is3.json["deduction"]["departs"]["2028"]["brut"]`.

| millésime \ exercice | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | 2037 | 2038 | 2039 | 2040 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v=2028 (I=91.7891, b=0.25) | +3.8032 | -0.8877 | -0.7011 | -0.5746 | -0.4954 | -0.4954 | -0.4954 | -0.1537 | 0 | 0 | 0 | 0 | 0 |
| v=2029 (I=94.5427, b=0.5) | 0 | +7.8346 | -1.8286 | -1.4444 | -1.1836 | -1.0205 | -1.0205 | -1.0205 | -0.3165 | 0 | 0 | 0 | 0 |
| v=2030 (I=97.3790, b=0.5) | 0 | 0 | +8.0696 | -1.8835 | -1.4877 | -1.2191 | -1.0511 | -1.0511 | -1.0511 | -0.3260 | 0 | 0 | 0 |
| v=2031 (I=100.3004, b=0.5) | 0 | 0 | 0 | +8.3117 | -1.9400 | -1.5323 | -1.2557 | -1.0826 | -1.0826 | -1.0826 | -0.3358 | 0 | 0 |
| v=2032 (I=103.3094, b=0.5) | 0 | 0 | 0 | 0 | +8.5611 | -1.9982 | -1.5783 | -1.2933 | -1.1151 | -1.1151 | -1.1151 | -0.3459 | 0 |
| v=2033 (I=106.4087, b=0.5) | 0 | 0 | 0 | 0 | 0 | +8.8179 | -2.0581 | -1.6256 | -1.3321 | -1.1486 | -1.1486 | -1.1486 | -0.3563 |
| v=2034 (I=109.6009, b=0.5) | 0 | 0 | 0 | 0 | 0 | 0 | +9.0824 | -2.1199 | -1.6744 | -1.3721 | -1.1830 | -1.1830 | -1.1830 |
| v=2035 (I=112.8890, b=0.5) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +9.3549 | -2.1835 | -1.7246 | -1.4133 | -1.2185 | -1.2185 |
| v=2036 (I=116.2756, b=0.5) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +9.6356 | -2.2490 | -1.7764 | -1.4557 | -1.2551 |
| v=2037 (I=119.7639, b=0.5) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +9.9246 | -2.3165 | -1.8297 | -1.4993 |
| v=2038 (I=123.3568, b=0.5) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +10.2224 | -2.3860 | -1.8846 |
| v=2039 (I=127.0575, b=0.5) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +10.5290 | -2.4575 |
| v=2040 (I=130.8693, b=0.5) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +10.8449 |
| **total exercice** | **3.8032** | **6.9469** | **5.5399** | **4.4093** | **3.4544** | **2.5524** | **1.6234** | **1.0082** | **0.8801** | **0.9065** | **0.9337** | **0.9617** | **0.9906** |
| is3.json brut 2028 | 3.8032 | 6.9469 | 5.5399 | 4.4093 | 3.4544 | 2.5524 | 1.6234 | 1.0082 | 0.8801 | 0.9065 | 0.9337 | 0.9617 | 0.9906 |

Lecture : la 1re année (2028) seul le millésime 2028 joue, au quart (+3.8032). À partir de 2029 chaque millésime apporte un gain de trésorerie à l'État les 7 exercices suivants (amortissements qui n'ont plus lieu) ; le coût net décroît jusqu'à ce que les 8 derniers millésimes soient tous à b = 0.5 (exercice 2036 pour un départ en 2028 : millésimes 2029-2036), date à partir de laquelle C(e) = perm(0.5) × 1.03^(e−2027).

### 3.3.4 Coût permanent (formule `perm`) : pourquoi la déduction de 50 % coûte encore ≈ 0.7 Md€ par an à terme

En régime établi (b constant pour tous les millésimes encore en cours d'amortissement) :

```
C(e) = TAU*PART*b * Σ_{k=0..7} I_{e-k} * (E0[k] - d[k])          avec I_{e-k} = I_e / 1.03^k
     = TAU*PART*b * I_e * Σ_k (E0[k] - d[k]) / 1.03^k
     = TAU*PART*b * I_e * (1 - z(d, G))                         (Σ_k E0[k]/1.03^k = 1)
```

Si l'investissement ne croissait pas (G = 0), z(d, 0) = Σ d_k = 1 et le coût serait nul : la déduction n'est qu'un avancement de déductions de même total. Avec G = 3 %, la déduction immédiate porte sur les achats de l'année (I_e), tandis que les amortissements récupérés portent sur des achats plus anciens, donc plus petits : la différence, 1 − z(d, 3 %), ne s'annule jamais. C'est un coût **permanent** qui croît comme l'investissement (constant en euros de 2025).

| Grandeur | Calcul | Valeur (Md€ de 2027) | Contrôle JSON |
|---|---|---|---|
| perm(0.5) linéaire | 0.25×0.75×0.5×89.1156×0.0966089715 | 0.8071281056 | is3 `50_bornes_plan`[1] = 0.8071281056222425 |
| perm(0.5) dégressif | 0.25×0.75×0.5×89.1156×0.0648700398 | 0.5419624232 | is3 `50_bornes_plan`[0] = 0.5419624232394156 |
| perm(0.5) mélange | moyenne | 0.6745452644 | is3 `cout_permanent_2027.50` = 0.674545264430829 ; is4 `permanents_2027.equip_50` = 0.6745452644308291 |
| perm(1.0) mélange | 2 × perm(0.5) | 1.3490905289 | is3 `cout_permanent_2027.100` = 1.349090528861658 |
| perm logiciels b = 0.5 | 0.25×0.75×0.5×32.8879×0.0429864916 | 0.1325376972 | is4 `log_50` = 0.1325376972087382 |
| perm logiciels b = 1 | 2 × précédent | 0.2650753944 | is4 `log_100` = 0.2650753944174764 |

Contrôle : brut(2040) départ 2028 = perm(0.5) × 1.03^13 = 0.6745452644 × 1.4685337135 = 0.9905924621 ; `is3.json` : 0.9905924620657727 (identique). Idem `permanent` 2040 = 0.990592462065773.

**En Md€ de 2025, années d'encaissement** (ce qu'affichent les tableaux 4 et 8) : (perm équipements + perm logiciels)/1.03^3 = (0.674545 + 0.132538) / 1.092727 = 0.738595, dont équipements 0.617304 et logiciels 0.121291. `is5.json["50"]["composantes"]["deduction"]["2040"]` = -0.739. C'est le −0.7 « à terme » du tableau 4. À 100 % : 2 × 0.738595 = 1.477190 ; `is5.json["100"]…["2040"]` = -1.478 (−1.5 du tableau 8).

Valeur actualisée d'une année d'achats (`va`, ligne 108) : va(0.5, 5 %) = 0.25×0.75×89.1156×0.5×(1−0.8719532837) = 1.0697774956 ; va(0.5, 3.25 %) = 0.7261617997 ; va(1, 5 %) = 2.1395549913 (lus dans `is3.json`, recalculés identiques). Ces grandeurs ne servent pas au solde.

Première année d'une déduction intégrale dès 2027 (`is3_reforme.py:314`) : chemin_mix(b≡1)[0] = 0.25×0.75×89.1156×(1−0.1160714286) = 14.7697171875 Md€ de 2027 (linéaire 15.515663, dégressif 14.023772). `is3.json["long_terme"]["deduction_integrale_1re_annee_2027"]` = 14.769717187500003.

### 3.3.5 Séries par exercice (Md€ courants, + = coût), trois départs — `is3.json["deduction"]["departs"]`

| exercice | départ 2027 | départ 2028 | départ 2029 | 2028, 50 % d'emblée | 2028 `permanent` (repère) | annuel `…_2028` (arrondi, signe recette) | annuel `…_2029` |
|---|---|---|---|---|---|---|---|
| 2027 | 3.692429 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | -0.0 | -0.0 |
| 2028 | 6.744571 | 3.803202 | 0.000000 | 7.606404 | 0.347391 | -3.803 | -0.0 |
| 2029 | 5.378497 | 6.946908 | 3.917298 | 6.059220 | 0.715625 | -6.947 | -3.917 |
| 2030 | 4.280882 | 5.539852 | 7.155315 | 4.838708 | 0.737094 | -5.54 | -7.155 |
| 2031 | 3.353794 | 4.409308 | 5.706048 | 3.834747 | 0.759207 | -4.409 | -5.706 |
| 2032 | 2.478074 | 3.454408 | 4.541587 | 2.959027 | 0.781983 | -3.454 | -4.542 |
| 2033 | 1.576083 | 2.552417 | 3.558041 | 2.057035 | 0.805442 | -2.552 | -3.558 |
| 2034 | 0.978795 | 1.623365 | 2.628989 | 1.127984 | 0.829606 | -1.623 | -2.629 |
| 2035 | 0.854494 | 1.008158 | 1.672066 | 0.854494 | 0.854494 | -1.008 | -1.672 |
| 2036 | 0.880129 | 0.880129 | 1.038403 | 0.880129 | 0.880129 | -0.88 | -1.038 |
| 2037 | 0.906532 | 0.906532 | 0.906532 | 0.906532 | 0.906532 | -0.907 | -0.907 |
| 2038 | 0.933728 | 0.933728 | 0.933728 | 0.933728 | 0.933728 | -0.934 | -0.934 |
| 2039 | 0.961740 | 0.961740 | 0.961740 | 0.961740 | 0.961740 | -0.962 | -0.962 |
| 2040 | 0.990592 | 0.990592 | 0.990592 | 0.990592 | 0.990592 | -0.991 | -0.991 |

Pics : départ 2027 6.7446 (2028) ; 2028 6.9469 (2029) ; 2029 7.1553 (2030). Cumul 2027-2040 identique pour les trois : 34.010341 (identité : c_{s+1}(e) = 1.03 × c_s(e−1), donc S_{s+1} = 1.03 × (S_s − c_s(2040)) ; l'égalité S_{s+1} = S_s équivaut à S_s = c_s(2040) × 1.03/0.03, vérifiée parce que 2040 est en régime : 0.9905924621 × 1.03/0.03 = 34.010341).

Décomposition linéaire / dégressif, départ 2028 (Md€ courants, + = coût) :

| exercice | 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 | 2036 | 2037 | 2038 | 2039 | 2040 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| linéaire | 0.0000 | 3.9953 | 7.6156 | 6.5963 | 5.5465 | 4.4651 | 3.3513 | 2.2041 | 1.3298 | 1.0531 | 1.0847 | 1.1173 | 1.1508 | 1.1853 |
| dégressif | 0.0000 | 3.6111 | 6.2782 | 4.4834 | 3.2721 | 2.4437 | 1.7535 | 1.0426 | 0.6865 | 0.7071 | 0.7284 | 0.7502 | 0.7727 | 0.7959 |
| mélange | 0.0000 | 3.8032 | 6.9469 | 5.5399 | 4.4093 | 3.4544 | 2.5524 | 1.6234 | 1.0082 | 0.8801 | 0.9065 | 0.9337 | 0.9617 | 0.9906 |

La table `is3.json["annuel"]` contient aussi `is_deduction_50_depart_s_permanent` = −perm(0.5)×1.03^t (perm(0.25)×1.03^t l'année du départ) : simple repère, non utilisé en aval.

## 3.4 Fin du taux réduit (`is3_reforme.py` § 1, lignes 66-83)

```
TR_STAT = 0.10 * B_R                         = 0.10 * 30.6 * 1.0404       (ligne 66)
TR_PRUD = sim.REDUIT[0] = 1.7 * 1.03^(2027-2019)                         (ligne 67)
CAL_TR  = {2027: 0.5}                        # 20 % en 2027 (5 points sur 10), 25 % dès 2028   (ligne 68)
tr_prud[e] = CAL_TR.get(e, 1.0) * TR_PRUD * 1.03^(e-2027)                (ligne 69, exercice e)
tr_stat[e] = CAL_TR.get(e, 1.0) * TR_STAT * 1.03^(e-2027)                (ligne 70)
```

| Paramètre | Valeur | Unité | Source (code) | Statut |
|---|---|---|---|---|
| 10 points | 0.10 | taux | 25 % − 15 % | OBS (droit) |
| B_R | 31.83624 | Md€ 2027 | 30.6 (DGFiP n° 51) × AB | OBS × HYP |
| TR_STAT | 3.183624 | Md€ 2027 | mécanique | DED |
| 1.7 | 1.7 | Md€ 2019 | « chiffre officiel de 2019 (2,2 Md€ pour un écart de 13 points, soit 1,7 Md€ pour 10 points) » (`simulation_is.py:50-53`) ; CPO cité | OBS (2.2) → DED (1.7, arrondi de 1.6923) |
| 1.03^8 | 1.2667700814 | facteur | G sur 2019-2027 | HYP |
| TR_PRUD | 2.1535091384 | Md€ 2027 | retenu au bouclage (« série prudente ») | DED/HYP |
| CAL_TR | {2027: 0.5} | — | 20 % en 2027 dans is3 ; après décalage is5 : 20 % pour l'exercice 2028 | HYP (choix) |

Rapport TR_PRUD/TR_STAT = 0.676433 (le code dit « 68 % du rendement statique sur la base de 2025 »). Ce n'est pas une décote calibrée : c'est le chiffre de 2019 actualisé ; l'écart au statique (32 %) joue le rôle de décote implicite.

| exercice | série prudente (Md€ courants) | série statique | `annuel` arrondi |
|---|---|---|---|
| 2027 | 1.076754569179474 | 1.591812 | 1.077 |
| 2028 | 2.2181144125097165 | 3.2791327200000002 | 2.218 |
| 2029 | 2.284657844885008 | 3.3775067015999998 | 2.285 |
| 2030 | 2.353197580231558 | 3.478831902648 | 2.353 |
| 2031 | 2.4237935076385053 | 3.5831968597274404 | 2.424 |
| 2032 | 2.49650731286766 | 3.6906927655192634 | 2.497 |
| 2033 | 2.57140253225369 | 3.8014135484848417 | 2.571 |
| 2034 | 2.648544608221301 | 3.915455954939387 | 2.649 |
| 2035 | 2.7280009464679402 | 4.032919633587569 | 2.728 |
| 2036 | 2.8098409748619786 | 4.153907222595196 | 2.81 |
| 2037 | 2.894136204107838 | 4.278524439273052 | 2.894 |
| 2038 | 2.980960290231073 | 4.406880172451244 | 2.981 |
| 2039 | 3.070389098938005 | 4.539086577624781 | 3.07 |
| 2040 | 3.1625007719061453 | 4.675259174953524 | 3.163 |

En Md€ de 2025 et années d'encaissement, après le décalage d'un an de is5 (§ 3.9) : valeur constante TR_PRUD/1.03^3 = 1.7×1.03^5 = 1.9707659263 (moitié la première année : 0.985383). Les arrondis à 3 décimales en amont donnent 1.971 (et 1.970 en 2035 : 2.571/1.03^9 = 1.970463, artefact d'arrondi). Statique équivalent : TR_STAT/1.03^3 = 2.913467 ; la série retenue vaut donc 0.6764 du statique.

## 3.5 Paquet de niches (`is3_reforme.py` § 3, lignes 143-212)

### 3.5.1 Liste `NICHES` (Voies et moyens, tome II, PLF 2026, M€) et conversion

`cout26[code] = (p2026 si non None sinon p2025) / 1000` (ligne 181), en Md€ « de 2026 ». Statut des montants : OBS (coût 2024 réalisé, 2025 et 2026 prévus, Voies et moyens). Lignes utilisées par le paquet :

| groupe | code | libellé | 2024 r | 2025 p | 2026 p | cout26 (Md€) | décision (code) |
|---|---|---|---|---|---|---|---|
| culture | 320129 | Crédit d'impôt audiovisuel | 224 | 223 | 263 | 0.263 | supprimer |
| culture | 320121 | Crédit d'impôt cinéma | 152 | 164 | 156 | 0.156 | supprimer |
| culture | 320140 | Crédit d'impôt international (tournages étrangers) | 212 | 117 | 125 | 0.125 | supprimer |
| culture | 320135 | Crédit d'impôt jeux vidéo | 66 | 75 | 78 | 0.078 | supprimer |
| culture | 320142 | Crédit d'impôt spectacle vivant | 41 | 47 | 47 | 0.047 | supprimer |
| culture | 320128 | Crédit d'impôt production phonographique | 30 | 31 | 31 | 0.031 | supprimer |
| culture | 320145 | Crédit d'impôt théâtre et cirque | 4 | 4 | 4 | 0.004 | supprimer |
| culture | 320148 | Crédit d'impôt édition musicale | 1 | 2 | 2 | 0.002 | supprimer |
| zonages | 220104 | Exonération ZRR / France Ruralités Revitalisation | 411 | 430 | 376 | 0.376 | fermer aux entrants |
| zonages | 220109 | Exonération ZFRR (entreprises créées) | 0 | 5 | 60 | 0.06 | fermer aux entrants |
| zonages | 220102 | Exonération ZFU-territoires entrepreneurs | 107 | 89 | 89 | 0.089 | fermer aux entrants |
| zonages | 230602 | Entreprises nouvelles en zones (44 sexies) | 48 | 42 | 42 | 0.042 | fermer aux entrants |
| zonages | 230606 | Bassins d'emploi à redynamiser | 5 | 4 | 4 | 0.004 | fermer aux entrants |
| zonages | 230608 | Bassins urbains à dynamiser | 3 | 2 | 2 | 0.002 | fermer aux entrants |
| zonages | 230605 | Zones de restructuration de la défense | 2 | 1 | 1 | 0.001 | fermer aux entrants |
| zonages | 210305 | Crédit d'impôt investissement en Corse | 100 | 83 | 83 | 0.083 | fermer aux entrants |
| mécénat | 210309 | Réduction d'impôt mécénat des entreprises (60 %) | 1635 | 1730 | 1730 | 1.73 | remplacer par une déduction |
| famille | 210308 | Crédit d'impôt famille (crèches d'entreprise) | 209 | 223 | 223 | 0.223 | supprimer |
| brevets (hors bouclage) | 210326 | Boîte à brevets (taux de 10 %) | 1199 | 1258 | None | 1.258 | supprimer |
| CIR (remplacé) | 200302 | Crédit d'impôt recherche (CIR) | 7800 | 8068 | 8041 | 8.041 | recentrer |

Les autres lignes de `NICHES` (CII 200310, crédit recherche collaborative 200311, suramortissement 200401, taxe au tonnage 320119, PTZ 210313, SIIC 300206, SPPICAV 300210, HLM 300102, outre-mer 210325/320136/210322, C3IV 210333, JEI 230604) ne sont pas dans le paquet.

### 3.5.2 Mesures du paquet `PAQ` (lignes 187-196)

| mesure | montant 2026 (Md€) | calcul | profil (exercices, part du montant) | statut (code) |
|---|---|---|---|---|
| CIR plafond groupe + fin tranche 5 % | 0.969 | 0.569 (CPO sept. 2025) + 0.40 (CAE Focus 90) | 1 dès 2028 | S ; remplacé par la suppression du CIR (is4), retiré du solde (partie III) |
| mécénat | 1.0091666666666665 | 1.730 × (1 − 0.25/0.60) | 1 dès 2028 | S (dons inchangés) ; retiré (partie III) |
| crédits culture | 0.7060000000000001 | Σ 8 codes = 263+156+125+78+47+31+4+2 = 706 M€ | 0.5 en 2028, 1 ensuite | S ; **seule niche conservée** |
| zonages fermés aux entrants | 0.657 | 376+60+89+42+4+2+1+83 = 657 M€ | 2028 1/8, 2029 2/8, …, 2034 7/8, 1 dès 2035 | S/H ; retiré (partie III) |
| crédit famille | 0.223 | 223 M€ | 1 dès 2028 | S ; retiré (partie III) |
| boîte à brevets | 1.258 | 1258 M€ (2025, 2026 nc) | 1 dès 2028 | hors bouclage prudent |

Série (ligne 201) : `serie[e] = 0 si e < 2028 ; sinon prof.get(e, 1.0) × montant × 1.03^(e−2026)` (Md€ courants, exercice e). Remarque : le montant est « de 2026 » et la croissance part de 2026 (exposant e−2026), alors que l'investissement et le taux réduit partent de 2027.

| exercice | culture | zonages | mécénat | famille | CIR recentré | brevets |
|---|---|---|---|---|---|---|
| 2027 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| 2028 | 0.374498 | 0.087126 | 1.070625 | 0.236581 | 1.028012 | 1.334612 |
| 2029 | 0.771465 | 0.179480 | 1.102744 | 0.243678 | 1.058852 | 1.374651 |
| 2030 | 0.794609 | 0.277297 | 1.135826 | 0.250988 | 1.090618 | 1.415890 |
| 2031 | 0.818447 | 0.380822 | 1.169901 | 0.258518 | 1.123337 | 1.458367 |
| 2032 | 0.843001 | 0.490308 | 1.204998 | 0.266274 | 1.157037 | 1.502118 |
| 2033 | 0.868291 | 0.606020 | 1.241148 | 0.274262 | 1.191748 | 1.547181 |
| 2034 | 0.894340 | 0.728234 | 1.278382 | 0.282490 | 1.227500 | 1.593597 |
| 2035 | 0.921170 | 0.857236 | 1.316734 | 0.290964 | 1.264325 | 1.641405 |
| 2036 | 0.948805 | 0.882953 | 1.356236 | 0.299693 | 1.302255 | 1.690647 |
| 2037 | 0.977269 | 0.909442 | 1.396923 | 0.308684 | 1.341323 | 1.741366 |
| 2038 | 1.006587 | 0.936725 | 1.438830 | 0.317945 | 1.381562 | 1.793607 |
| 2039 | 1.036785 | 0.964827 | 1.481995 | 0.327483 | 1.423009 | 1.847415 |
| 2040 | 1.067888 | 0.993771 | 1.526455 | 0.337308 | 1.465699 | 1.902838 |


## 3.6 `is4_reforme.py` : niches prudentes, réinvestissement, table en caisse

### 3.6.1 Facteurs prudents `FACT` (lignes 228-233) et séries de niches en caisse (lignes 234-240)

```
FACT = {mecenat: (0.85, 1.0), credits_culture: (0.75, 0.9), zonages: (0.80, 1.0), credit_famille: (0.90, 1.0)}  # (prudent, central) [H]
pour a in 2027..2040 :  ex = a-1
  nic_stat[a] = Σ_k NP3[k].serie[ex]                (0 si ex < 2027)
  nic_prud[a] = Σ_k FACT[k][0] * NP3[k].serie[ex]    -> clé annuel_caisse 'is_niches_rendement_prudent_realisable'
  nic_cent[a] = Σ_k FACT[k][1] * NP3[k].serie[ex]
```
Statut des facteurs : HYP (« justification dans is4.md »). Le CIR recentré et la boîte à brevets ne sont pas dans FACT. Convention caisse = exercice + 1.

| caisse | 0.85×mécénat | 0.75×culture | 0.80×zonages | 0.90×famille | Σ recalculé | is4.json prudent | is4.json statique |
|---|---|---|---|---|---|---|---|
| 2027 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0 | 0.0 |
| 2028 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0 | 0.0 |
| 2029 | 0.9100 | 0.2809 | 0.0697 | 0.2129 | 1.4735 | 1.474 | 1.769 |
| 2030 | 0.9373 | 0.5786 | 0.1436 | 0.2193 | 1.8788 | 1.879 | 2.297 |
| 2031 | 0.9655 | 0.5960 | 0.2218 | 0.2259 | 2.0091 | 2.009 | 2.459 |
| 2032 | 0.9944 | 0.6138 | 0.3047 | 0.2327 | 2.1456 | 2.146 | 2.628 |
| 2033 | 1.0242 | 0.6323 | 0.3922 | 0.2396 | 2.2884 | 2.288 | 2.805 |
| 2034 | 1.0550 | 0.6512 | 0.4848 | 0.2468 | 2.4378 | 2.438 | 2.99 |
| 2035 | 1.0866 | 0.6708 | 0.5826 | 0.2542 | 2.5942 | 2.594 | 3.183 |
| 2036 | 1.1192 | 0.6909 | 0.6858 | 0.2619 | 2.7578 | 2.758 | 3.386 |
| 2037 | 1.1528 | 0.7116 | 0.7064 | 0.2697 | 2.8405 | 2.84 | 3.488 |
| 2038 | 1.1874 | 0.7330 | 0.7276 | 0.2778 | 2.9257 | 2.926 | 3.592 |
| 2039 | 1.2230 | 0.7549 | 0.7494 | 0.2862 | 3.0135 | 3.013 | 3.7 |
| 2040 | 1.2597 | 0.7776 | 0.7719 | 0.2947 | 3.1039 | 3.104 | 3.811 |

### 3.6.2 Réinvestissement : logiciels acquis et passage à 100 % (lignes 248-294)

| Nom | Ligne | Valeur / définition | Unité | Source citée | Statut |
|---|---|---|---|---|---|
| PART_IMP | 248 | 0.75 | part | idem PART | HYP |
| I_EQ27 | 249 | sim.I1 = 89.1156 | Md€ 2027 | Insee 8.212 | DED |
| PART_LOG_ACQ | 250 | 0.40 | part | « part des logiciels acquis (et non produits en interne) [H] » | HYP |
| 77.5 | 251 | 77.5 | Md€ 2025 | « FBCF logiciels et bases de données des SNF, 2025 (Insee 8.212) [E] » | OBS |
| I_LOG27 | 251 | 0.40 × 77.5 × 1.03^2 = 32.887900 | Md€ 2027 | — | DED/HYP |
| PLAN_LOG | 252 | [0.5/3, 1/3, 1/3, 0.5/3] | fractions | « logiciel acquis, linéaire 3 ans, prorata [H] » | HYP |
| H_ | 253 | 60 | ans | horizon | — |
| BASE | 278 | sched((2029, 0.25), (2030, 0.5)) | b(exercice) | départ retenu 2029 (`DEP = 2029`, ligne 30, [C]) | HYP |
| P75 | 279 | sched((2029,.25),(2030,.5),(2032,1.0)) | b | commentaire « v6 : 100 % dès 2032 » (nom trompeur) | — |
| _TF | 280 | float(env DEDUCTION_TAUX_FINAL) si défini, sinon parametres.json `deduction_taux_final` (défaut 1.0) | — | is5 force 0.5 puis 1.0 | choix |
| P100 | 282 | si _TF ≥ 1 : sched((2029,.25),(2030,.5),(2032,1.0)) ; sinon BASE | b | — | HYP |
| LOGB | 283 | sched((2031, 0.5)) | b | « logiciels acquis : 50 % dès l'exercice 2031 » | HYP |
| LOG100 | 284 | si _TF ≥ 1 : sched((2031,.5),(2032,1.0)) ; sinon LOGB | b | — | HYP |

```
is4_reforme.py:256-264 chemin_gen(I0, plans, bonus, h=60):
   out = zeros(h+12) ; pour chaque plan pl de plans, pour t = 0..h-1 :
       out[t : t+len(pl)] += TAU*PART_IMP*I0*(1+G)^t * (b(t)*e0 + (1-b(t))*pl - pl) / len(plans)
is4_reforme.py:267-275 sched(*paliers): b(t) = fraction du dernier palier (an, fr) tel que 2027+t >= an ; 0 avant le premier
is4_reforme.py:286 eq_base = chemin_gen(I_EQ27, [LIN, DEG], BASE)       # = is3 départ 2029 (contrôle ligne 288)
is4_reforme.py:290-294 OPT['b_equipements_75_2033_100_des_2036'] = chemin_gen(I_EQ27, EQ, P100) - eq_base
                       OPT['a_logiciels_acquis_50_2031_75_2033_100_2036'] = chemin_gen(I_LOG27, [PLAN_LOG], LOG100)
is4_reforme.py:350 pkg = OPT[a_logiciels…100_2036] + OPT[b_equipements…100_des_2036]
is4_reforme.py:379 annuel_caisse[a]['is_reinvest_logiciels_acquis'] = -(pkg - OPT[b_equip…])[a-1-2027]  = -logiciels(ex a-1)
is4_reforme.py:380 annuel_caisse[a]['is_reinvest_deduction_75_puis_100'] = -OPT[b_equip…][a-1-2027]
is4_reforme.py:370 annuel_caisse[a]['is_deduction_50_depart_2029'] = is3.annuel[a-1]['is_deduction_50_depart_2029']
```
Les noms des clés (« 75 dès 2033 », « 100 dès 2036 ») sont hérités d'une version antérieure : le code actuel ne contient aucun palier à 75 % ; le passage est 50 % → 100 % à l'exercice 2032 (is4) quand _TF ≥ 1.

### 3.6.3 Coûts par exercice dans le calendrier is4 (Md€ courants, + = coût)

| exercice | équip. BASE (25 % 2029, 50 % dès 2030) | logiciels LOGB (50 % dès 2031) | surcoût équip. P100 − BASE (100 % dès 2032) | logiciels LOG100 (50 % 2031, 100 % dès 2032) | **total variante 50 %** | **total variante 100 %** |
|---|---|---|---|---|---|---|
| 2027 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 2028 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 2029 | 3.9173 | 0.0000 | 0.0000 | 0.0000 | 3.9173 | 3.9173 |
| 2030 | 7.1553 | 0.0000 | 0.0000 | 0.0000 | 7.1553 | 7.1553 |
| 2031 | 5.7060 | 2.8918 | 0.0000 | 2.8918 | 8.5979 | 8.5979 |
| 2032 | 4.5416 | 1.8219 | 8.5611 | 4.8005 | 6.3634 | 17.9031 |
| 2033 | 3.5580 | 0.7198 | 6.8197 | 2.5963 | 4.2778 | 12.9740 |
| 2034 | 2.6290 | 0.1630 | 5.4460 | 0.9044 | 2.7920 | 8.9794 |
| 2035 | 1.6721 | 0.1679 | 4.3160 | 0.3358 | 1.8400 | 6.3239 |
| 2036 | 1.0384 | 0.1729 | 3.3304 | 0.3459 | 1.2113 | 4.7147 |
| 2037 | 0.9065 | 0.1781 | 2.3152 | 0.3562 | 1.0847 | 3.5780 |
| 2038 | 0.9337 | 0.1835 | 1.2696 | 0.3669 | 1.1172 | 2.5702 |
| 2039 | 0.9617 | 0.1890 | 0.9617 | 0.3779 | 1.1507 | 2.3014 |
| 2040 | 0.9906 | 0.1946 | 0.9906 | 0.3893 | 1.1852 | 2.3705 |

Contrôles : équipements BASE 2029-2032 = 3.92 ; 7.16 ; 5.71 ; 4.54 (contrôle imprimé `is4_reforme.py:288`). Logiciels 2031 (1re année, b = 0.5) = 0.25×0.75×32.8879×1.03^4×0.5×(1−1/6) = 2.891845. Surcoût équipements 2032 = 0.25×0.75×89.1156×1.03^5×0.5×(1−0.1160714) = 8.561075. Régime établi : équipements 50 % dès l'exercice 2037 (8 millésimes 2030-2037 à b = 0.5), logiciels 50 % dès 2034 ; variante 100 % : équipements dès 2039 (millésimes 2032-2039), logiciels dès 2035.

### 3.6.4 Table `annuel_caisse` de `is4.json` (variante 50 %, telle qu'écrite, Md€ courants, + = recette)

Clés (lignes 367-386) : `is_fin_taux_reduit_prudent` / `_statique` = is3 annuel[a−1] ; `is_deduction_50_depart_2029` = is3 annuel[a−1] ; `is_niches_hors_cir_statique` = nic_stat ; `is_niches_rendement_prudent_realisable` = nic_prud ; `is_niches_hors_cir_central_realisable` = nic_cent ; `is_cir_suppression_*` (statique, mécanique, prudent = 0.8 × mécanique ; profil W = {1: 0.672, 2: 0.0468, 3: 0.0312, 4: 0.25}, créance = 7.4 × 1.03^(v−2026)) ; `memo_boite_a_brevets_statique_non_comptee` ; `is_reinvest_logiciels_acquis` ; `is_reinvest_deduction_75_puis_100` ; `is_solde_bloc_prudent_avant_reinvestissement` = TR prudent + déduction + niches prudentes + CIR prudent ; `is_recette_nette_bloc_is_prudent` = précédent + les deux réinvestissements ; `is_solde_bloc_statique`. Arrondi à 3 décimales (ligne 387). **Cinq clés seulement alimentent la chaîne publiée** (via is5) : `is_fin_taux_reduit_prudent`, `is_niches_rendement_prudent_realisable`, `is_deduction_50_depart_2029`, `is_reinvest_logiciels_acquis`, `is_reinvest_deduction_75_puis_100` (cette dernière nulle à 50 %). Les clés CIR et soldes de bloc ne sont plus utilisées par le solde publié (le CIR est compté en partie III).

| caisse | TR prud. | TR stat. | déd. 50 % dép. 2029 | niches prud. | niches stat. | logiciels | 75→100 | CIR prud. | CIR stat. | brevets (mémo) | solde av. réinv. | recette nette |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2027 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2028 | 1.077 | 1.592 | -0.0 | 0.0 | 0.0 | -0.0 | -0.0 | 0.0 | 0.0 | 0.0 | 1.077 | 1.077 |
| 2029 | 2.218 | 3.279 | -0.0 | 1.474 | 1.769 | -0.0 | -0.0 | 4.221 | 7.659 | 1.335 | 7.912 | 7.912 |
| 2030 | 2.285 | 3.378 | -3.917 | 1.879 | 2.297 | -0.0 | -0.0 | 4.641 | 7.889 | 1.375 | 4.888 | 4.888 |
| 2031 | 2.353 | 3.479 | -7.155 | 2.009 | 2.459 | -0.0 | -0.0 | 4.976 | 8.126 | 1.416 | 2.183 | 2.183 |
| 2032 | 2.424 | 3.583 | -5.706 | 2.146 | 2.628 | -2.892 | -0.0 | 6.696 | 8.37 | 1.458 | 5.559 | 2.667 |
| 2033 | 2.497 | 3.691 | -4.542 | 2.288 | 2.805 | -1.822 | -0.0 | 6.897 | 8.621 | 1.502 | 7.14 | 5.318 |
| 2034 | 2.571 | 3.801 | -3.558 | 2.438 | 2.99 | -0.72 | -0.0 | 7.103 | 8.879 | 1.547 | 8.554 | 7.834 |
| 2035 | 2.649 | 3.915 | -2.629 | 2.594 | 3.183 | -0.163 | -0.0 | 7.317 | 9.146 | 1.594 | 9.931 | 9.768 |
| 2036 | 2.728 | 4.033 | -1.672 | 2.758 | 3.386 | -0.168 | -0.0 | 7.536 | 9.42 | 1.641 | 11.35 | 11.182 |
| 2037 | 2.81 | 4.154 | -1.038 | 2.84 | 3.488 | -0.173 | -0.0 | 7.762 | 9.703 | 1.691 | 12.375 | 12.202 |
| 2038 | 2.894 | 4.279 | -0.907 | 2.926 | 3.592 | -0.178 | -0.0 | 7.995 | 9.994 | 1.741 | 12.908 | 12.73 |
| 2039 | 2.981 | 4.407 | -0.934 | 3.013 | 3.7 | -0.183 | -0.0 | 8.235 | 10.294 | 1.794 | 13.295 | 13.112 |
| 2040 | 3.07 | 4.539 | -0.962 | 3.104 | 3.811 | -0.189 | -0.0 | 8.482 | 10.602 | 1.847 | 13.694 | 13.505 |

Variante 100 % (reconstruite : `is4.json` n'existe plus sous cette forme, is5 l'a réécrit ; mêmes formules avec _TF = 1.0, arrondi 3 décimales comme ligne 387). Les autres clés sont inchangées par _TF :

| caisse | is_deduction_50_depart_2029 | is_reinvest_logiciels_acquis (TF=1) | is_reinvest_deduction_75_puis_100 (TF=1) |
|---|---|---|---|
| 2027 | 0.0 | 0.000 | 0.000 |
| 2028 | -0.0 | -0.000 | -0.000 |
| 2029 | -0.0 | -0.000 | -0.000 |
| 2030 | -3.917 | -0.000 | -0.000 |
| 2031 | -7.155 | -0.000 | -0.000 |
| 2032 | -5.706 | -2.892 | -0.000 |
| 2033 | -4.542 | -4.800 | -8.561 |
| 2034 | -3.558 | -2.596 | -6.820 |
| 2035 | -2.629 | -0.904 | -5.446 |
| 2036 | -1.672 | -0.336 | -4.316 |
| 2037 | -1.038 | -0.346 | -3.330 |
| 2038 | -0.907 | -0.356 | -2.315 |
| 2039 | -0.934 | -0.367 | -1.270 |
| 2040 | -0.962 | -0.378 | -0.962 |

## 3.7 Revalorisation des déficits reportables (`pal_pertes.py`, `pal.json`)

```
pal_pertes.py:27-31  oat() : dernière ligne de donnees_oat10_bce.csv -> (2025, 3.366/100)  =>  I_OAT = 0.03366  [OBS : OAT 10 ans, moyenne 2025, BCE]
pal_pertes.py:144-147 grille[C, a] = TAU * C * ((1 + I_OAT)^a - 1),  C ∈ {25, 32, 40} Md€, a ∈ {2, 4, 6} ans
pal_pertes.py:148    central = 0.25 * 32 * ((1.03366)^4 - 1)
pal_pertes.py:149    montee[2028+k] = 0.25 * 32 * ((1.03366)^min(k,4) - 1) * min(k/4, 1),  k = 0..8
is5_variantes.py:35,56  deficits[a] = -K25 * DEF.get(a, central si a >= 2032 sinon 0)   (DEF = montee, clés 2028..2036)
bouclage4.py:40      is_revalorisation_deficits = K25 * is5['deficits'][a]
```

| Paramètre | Valeur | Source (code) | Statut |
|---|---|---|---|
| τ | 0.25 | taux normal | OBS |
| C | 32 Md€/an | « déficits imputés par an (25 Md€ en 2007-2010, portés à 32 Md€ au centre, 40 en haut) » ; 25 = « consommation annuelle », CGE 2010 cité par le rapport Carrez n° 3718 | HYP (extrapolé, année monétaire non précisée) |
| a | 4 ans | « âge moyen à l'imputation (2 à 6 ans) [H] » | HYP |
| i | 0.03366 | OAT 10 ans 2025 (`donnees_oat10_bce.csv`) | OBS |
| montée | min(k,4) et min(k/4,1) | « nouveaux déficits seulement » ; is5.md : « Seuls les déficits nés à partir de 2028 sont revalorisés » | HYP (forme ad hoc) |

| C \ a | 2 | 4 | 6 |
|---|---|---|---|
| 25 | 0.427831 | 0.884949 | 1.373357 |
| 32 | 0.547624 | 1.132734 | 1.757897 |
| 40 | 0.684530 | 1.415918 | 2.197372 |

Central : (1.03366)^4 − 1 = 0.1415918038 ; × 0.25 × 32 = 1.1327344305 Md€/an. Fourchette publiée « 0,4 à 2,2 » = C25_a2 … C40_a6.

| année (traitée comme caisse) | k | (1+i)^min(k,4) − 1 | min(k/4,1) | montee (pal.json) | is5 `deficits` (signe recette) |
|---|---|---|---|---|---|
| 2028 | 0 | 0.00000000 | 0.00 | 0.00000000 | -0.0 |
| 2029 | 1 | 0.03366000 | 0.25 | 0.06732000 | -0.067 |
| 2030 | 2 | 0.06845300 | 0.50 | 0.27381198 | -0.274 |
| 2031 | 3 | 0.10441712 | 0.75 | 0.62650274 | -0.627 |
| 2032 | 4 | 0.14159180 | 1.00 | 1.13273443 | -1.133 |
| 2033 | 5 | 0.14159180 | 1.00 | 1.13273443 | -1.133 |
| 2034 | 6 | 0.14159180 | 1.00 | 1.13273443 | -1.133 |
| 2035 | 7 | 0.14159180 | 1.00 | 1.13273443 | -1.133 |
| 2036 | 8 | 0.14159180 | 1.00 | 1.13273443 | -1.133 |
| 2037 | — | (central) | — | — | -1.133 |
| 2038 | — | (central) | — | — | -1.133 |
| 2039 | — | (central) | — | — | -1.133 |
| 2040 | — | (central) | — | — | -1.133 |

Unités : la série n'est ni indexée ni déflatée (K25 = 1) : elle est traitée directement comme Md€ de 2025, constante après 2032. La clé 2028+k est utilisée telle quelle comme année d'**encaissement** par is5/bouclage4, alors que `montee` est construite sur l'âge des déficits nés à partir de 2028 (exercices). Un déficit de l'exercice 2028 imputé sur l'exercice 2029 est encaissé en 2030 : la série publiée est donc, selon la convention exercice + 1, en avance d'un an (prudente : coût compté plus tôt).

## 3.8 `is5_variantes.py` : composantes publiées en Md€ de 2025, départ 2028

### 3.8.1 Formules

```
is5:25-28  G = 0.03 ; AREF = 2025 ; D(a) = 1.03^(a-2025) ; K25 = 1
is5:32-33  PART_NICHES = Σ_{k∈conservées} F[k]*NP[k].montant_2026 / Σ_{k∈F} F[k]*NP[k].montant_2026
is5:38-44  lance(tf) : exécute is4 avec DEDUCTION_TAUX_FINAL=tf, relit is4.json['annuel_caisse']
is5:52     taux_reduit[a] = caisse[a]['is_fin_taux_reduit_prudent'] / D(a)
is5:53     culture[a]     = PART_NICHES * caisse[a]['is_niches_rendement_prudent_realisable'] / D(a)
is5:54-55  deduction[a]   = (caisse[a]['is_deduction_50_depart_2029'] + caisse[a]['is_reinvest_logiciels_acquis']
                             + caisse[a]['is_reinvest_deduction_75_puis_100']) / D(a)
is5:56     deficits[a]    = -K25 * DEF.get(a, central si a >= 2032 sinon 0)
is5:60-62  decale(s, k)[a] = s[min(max(a-k, 2027), 2040)] si a-k >= 2027 sinon 0   (au-delà de 2040 : valeur de 2040)
is5:69     deduction   = decale(deduction, -1)    # avancée d'un an : 1er exercice 2029 -> 2028
is5:70     taux_reduit = decale(taux_reduit, +1)  # retardée d'un an : 1er exercice 2027 -> 2028
is5:71     total[a] = Σ des 4 composantes ; is5:74 cumul_2028_2040 = Σ_{a=2027}^{2040} total[a] (2027 et 2028 nuls)
is5:72-74  arrondis : composantes et total à 3 décimales, cumul à 2 décimales
is5:99     lance(None) : relance is4 avec parametres.json (réécrit is4.json, ici version 50 %)
```

PART_NICHES = 0.75×0.706 / (0.85×1.0091666667 + 0.75×0.706 + 0.80×0.657 + 0.90×0.223) = 0.5295 / 2.1135916667 = **0.2505214268**.

### 3.8.2 Tableau de passage, variante 50 % (`is5.json["50"]`)

| caisse a | D(a) | TR is4 (courant) | TR /D(a) avant décalage | **TR décalé +1** | niches prud. is4 | **culture** = 0.2505×niches/D | déduction /D(a) avant décalage | **déduction décalée −1** | **déficits** | **total** |
|---|---|---|---|---|---|---|---|---|---|---|
| 2027 | 1.06090000 | 0.0 | 0.00000 | 0.0 | 0.0 | 0.0 | 0.00000 | -0.0 | -0.0 | 0.0 |
| 2028 | 1.09272700 | 1.077 | 0.98561 | 0.0 | 0.0 | 0.0 | -0.00000 | -0.0 | -0.0 | 0.0 |
| 2029 | 1.12550881 | 2.218 | 1.97066 | 0.986 | 1.474 | 0.328 | -0.00000 | -3.379 | -0.067 | -2.132 |
| 2030 | 1.15927407 | 2.285 | 1.97106 | 1.971 | 1.879 | 0.406 | -3.37884 | -5.992 | -0.274 | -3.889 |
| 2031 | 1.19405230 | 2.353 | 1.97060 | 1.971 | 2.009 | 0.422 | -5.99220 | -6.991 | -0.627 | -5.225 |
| 2032 | 1.22987387 | 2.424 | 1.97093 | 1.971 | 2.146 | 0.437 | -6.99096 | -5.024 | -1.133 | -3.749 |
| 2033 | 1.26677008 | 2.497 | 1.97115 | 1.971 | 2.288 | 0.452 | -5.02380 | -3.279 | -1.133 | -1.988 |
| 2034 | 1.30477318 | 2.571 | 1.97046 | 1.971 | 2.438 | 0.468 | -3.27873 | -2.078 | -1.133 | -0.771 |
| 2035 | 1.34391638 | 2.649 | 1.97110 | 1.97 | 2.594 | 0.484 | -2.07751 | -1.329 | -1.133 | -0.008 |
| 2036 | 1.38423387 | 2.728 | 1.97077 | 1.971 | 2.758 | 0.499 | -1.32926 | -0.849 | -1.133 | 0.488 |
| 2037 | 1.42576089 | 2.81 | 1.97088 | 1.971 | 2.84 | 0.499 | -0.84937 | -0.739 | -1.133 | 0.598 |
| 2038 | 1.46853371 | 2.894 | 1.97067 | 1.971 | 2.926 | 0.499 | -0.73883 | -0.738 | -1.133 | 0.599 |
| 2039 | 1.51258972 | 2.981 | 1.97079 | 1.971 | 3.013 | 0.499 | -0.73847 | -0.739 | -1.133 | 0.598 |
| 2040 | 1.55796742 | 3.07 | 1.97052 | 1.971 | 3.104 | 0.499 | -0.73878 | -0.739 | -1.133 | 0.598 |

Lecture du décalage : taux réduit publié en a = colonne « TR /D » de a−1 ; déduction publiée en a = colonne « déduction /D » de a+1 (en 2040 : valeur de 2040, faute de 2041). Exemple 2032 : déduction publiée(2032) = avant-décalage(2033) = (−4.542 − 1.822)/D(2033) = −6.364/1.03^8 = -5.023800 → −5.024 ; taux réduit publié(2032) = TR is4(2031)/D(2031) = 2.353/1.03^6 = 1.970600 → 1.971 ; culture(2032) = 0.250521 × 2.146 / 1.03^7 = 0.437133 → 0.437.

### 3.8.3 Tableau de passage, variante 100 % (`is5.json["100"]`)

| caisse a | équip. 50 % (is4) | logiciels (TF=1) | surcoût 100 % (TF=1) | Σ/D(a) avant décalage | **déduction 100 % décalée** | **total 100 %** |
|---|---|---|---|---|---|---|
| 2027 | 0.0 | 0.000 | 0.000 | 0.00000 | -0.0 | 0.0 |
| 2028 | -0.0 | -0.000 | -0.000 | -0.00000 | -0.0 | 0.0 |
| 2029 | -0.0 | -0.000 | -0.000 | -0.00000 | -3.379 | -2.132 |
| 2030 | -3.917 | -0.000 | -0.000 | -3.37884 | -5.992 | -3.889 |
| 2031 | -7.155 | -0.000 | -0.000 | -5.99220 | -6.991 | -5.225 |
| 2032 | -5.706 | -2.892 | -0.000 | -6.99096 | -14.133 | -12.858 |
| 2033 | -4.542 | -4.800 | -8.561 | -14.13279 | -9.943 | -8.653 |
| 2034 | -3.558 | -2.596 | -6.820 | -9.94349 | -6.681 | -5.375 |
| 2035 | -2.629 | -0.904 | -5.446 | -6.68122 | -4.569 | -3.247 |
| 2036 | -1.672 | -0.336 | -4.316 | -4.56859 | -3.306 | -1.969 |
| 2037 | -1.038 | -0.346 | -3.330 | -3.30630 | -2.436 | -1.099 |
| 2038 | -0.907 | -0.356 | -2.315 | -2.43644 | -1.7 | -0.362 |
| 2039 | -0.934 | -0.367 | -1.270 | -1.69973 | -1.478 | -0.141 |
| 2040 | -0.962 | -0.378 | -0.962 | -1.47757 | -1.478 | -0.14 |

Les composantes taux réduit, culture et déficits de la variante 100 % sont identiques à celles de la variante 50 % (contrôlé : égalité exacte dans `is5.json`).

### 3.8.4 Coût de la déduction exercice par exercice dans le calendrier publié (départ 2028, Md€ de 2025)

Le calendrier publié correspond aux exercices suivants (année de caisse − 1) : 25 % en 2028, 50 % en 2029 et 2030, puis 50 % (variante 50) ou 100 % (variante 100) dès 2031 ; logiciels 50 % dès 2030 (et 100 % dès 2031 en variante 100). Montants = colonne publiée, rattachés à l'exercice e = a − 1 :

| exercice e | caisse e+1 | déduction 50 % | déduction 100 % | écart 100 − 50 |
|---|---|---|---|---|
| 2028 | 2029 | -3.379 | -3.379 | 0.000 |
| 2029 | 2030 | -5.992 | -5.992 | 0.000 |
| 2030 | 2031 | -6.991 | -6.991 | 0.000 |
| 2031 | 2032 | -5.024 | -14.133 | -9.109 |
| 2032 | 2033 | -3.279 | -9.943 | -6.664 |
| 2033 | 2034 | -2.078 | -6.681 | -4.603 |
| 2034 | 2035 | -1.329 | -4.569 | -3.240 |
| 2035 | 2036 | -0.849 | -3.306 | -2.457 |
| 2036 | 2037 | -0.739 | -2.436 | -1.697 |
| 2037 | 2038 | -0.738 | -1.7 | -0.962 |
| 2038 | 2039 | -0.739 | -1.478 | -0.739 |
| 2039 | 2040 | -0.739 | -1.478 | -0.739 |


### 3.8.5 Le décalage est exact (pas « à 3 % près ») : contrôle contre la série native départ 2028

Le docstring de is5 (lignes 11-12) dit que le décalage néglige « une année de croissance en plus ou en moins … à 3 % près ». En réalité, toutes les séries décalées sont de la forme X × 1.03^(e−2027) × f(e − départ) : décaler le départ d'un an multiplie la valeur courante par 1.03, ce que la déflation d'une année de plus compense exactement. Contrôle sur la partie équipements (logiciels exclus, car is3 n'a pas de série native logiciels) :

décalé(a) = is3.annuel[a][`is_deduction_50_depart_2029`] / D(a+1) ; natif(a) = −is3.deduction.departs[2028].brut[a−1] / D(a).

| caisse a | décalé (équip.) | natif, depuis `annuel` arrondi | natif exact (`brut`) | écart décalé − natif exact |
|---|---|---|---|---|
| 2027 | -0.000000 | 0.000000 | 0.000000 | -0.00e+00 |
| 2028 | -0.000000 | -0.000000 | -0.000000 | +0.00e+00 |
| 2029 | -3.378839 | -3.378916 | -3.379096 | +2.57e-04 |
| 2030 | -5.992200 | -5.992543 | -5.992464 | +2.64e-04 |
| 2031 | -4.639500 | -4.639663 | -4.639539 | +3.89e-05 |
| 2032 | -3.585497 | -3.584920 | -3.585171 | -3.26e-04 |
| 2033 | -2.726911 | -2.726619 | -2.726942 | +3.11e-05 |
| 2034 | -1.956223 | -1.955896 | -1.956215 | -8.18e-06 |
| 2035 | -1.207888 | -1.207664 | -1.207936 | +4.76e-05 |
| 2036 | -0.728032 | -0.728201 | -0.728315 | +2.83e-04 |
| 2037 | -0.617623 | -0.617214 | -0.617304 | -3.18e-04 |
| 2038 | -0.617484 | -0.617623 | -0.617304 | -1.80e-04 |
| 2039 | -0.617471 | -0.617484 | -0.617304 | -1.67e-04 |
| 2040 | -0.617471 | -0.617471 | -0.617304 | -1.67e-04 |

Écart maximal 3.3e-4 Md€ (arrondis à 3 décimales des tables `annuel`/`annuel_caisse`). En 2040 la valeur décalée est celle de 2040 (clampage de `decale`) ; comme 2040 est en régime, l'écart reste de l'ordre de l'arrondi. Même propriété pour le taux réduit : publié = 1.7×1.03^5 = 1.970766 ; une série native « 20 % pour l'exercice 2028 » donnerait exactement la même valeur.

### 3.8.6 PART_NICHES appliqué à une série dont les profils diffèrent : écart chiffré

`culture[a] = PART_NICHES × nic_prud[a] / D(a)` applique un ratio calculé sur les **montants 2026** à la **série** des quatre niches. Or les profils diffèrent : culture = 0.5 la première année (exercice 2028) puis 1 ; zonages = k/8 (extinction sur 8 ans) ; mécénat et famille = 1 dès 2028. La série exacte de la seule culture, en Md€ de 2025, est 0.75 × serie_culture[a−1] / D(a) = 0.75 × 0.706 × prof × 1.03^(a−1−2026) / 1.03^(a−2025) = 0.5295 × prof / 1.0609 = **0.499104 × prof** :

| caisse | culture publiée (is5) | culture exacte | écart publié − exact | pour info : 0.8×zonages en Md€ 2025 |
|---|---|---|---|---|
| 2027 | 0.0 | 0.0000 | +0.0000 | 0.0000 |
| 2028 | 0.0 | 0.0000 | +0.0000 | 0.0000 |
| 2029 | 0.328 | 0.2496 | +0.0784 | 0.0619 |
| 2030 | 0.406 | 0.4991 | -0.0931 | 0.1239 |
| 2031 | 0.422 | 0.4991 | -0.0771 | 0.1858 |
| 2032 | 0.437 | 0.4991 | -0.0621 | 0.2477 |
| 2033 | 0.452 | 0.4991 | -0.0471 | 0.3096 |
| 2034 | 0.468 | 0.4991 | -0.0311 | 0.3716 |
| 2035 | 0.484 | 0.4991 | -0.0151 | 0.4335 |
| 2036 | 0.499 | 0.4991 | -0.0001 | 0.4954 |
| 2037 | 0.499 | 0.4991 | -0.0001 | 0.4954 |
| 2038 | 0.499 | 0.4991 | -0.0001 | 0.4954 |
| 2039 | 0.499 | 0.4991 | -0.0001 | 0.4954 |
| 2040 | 0.499 | 0.4991 | -0.0001 | 0.4954 |

Écart cumulé 2028-2040 : -0.2477 Md€ (publié sous-estime la recette). Année par année : +0.078 en 2029 (surestimation : la culture n'est qu'à moitié, mais le ratio inclut le mécénat et la famille à plein), puis −0.093 (2030), −0.077, −0.062 (2032), −0.047, −0.031, −0.015 (2035), ≈ 0 dès 2036 (fin de l'extinction des zonages, profils de nouveau proportionnels). Effet sur les chiffres publiés : 2032 culture 0.437 → 0.499 (+0,4 → +0,5 au tableau 4) ; solde 2032 −3.749 → −3.687 (reste −3,7) ; solde 2029 −2.132 → −2.210 (−2,1 → −2,2) ; 2030 −3.889 → −3.796 (−3,9 → −3,8) ; 2031 −5.225 → −5.148 (−5,2 → −5,1) ; 2035 −0.008 → +0.007 ; cumul 50 % −14.88 → −14.64 (−14,9 → −14,6) ; cumul 100 % −45.09 → −44.85 (−45,1 → −44,8). « À terme » inchangé (+0,6).

## 3.9 Convention exercice / encaissement : récapitulatif des décalages

| Composante | Calendrier dans is3/is4 (exercice) | Caisse is4 | Décalage is5 | Calendrier publié (exercice → caisse) |
|---|---|---|---|---|
| Taux réduit | 20 % ex. 2027, 25 % dès 2028 | 2028 (moitié), 2029+ | +1 (retardé) | 20 % ex. 2028 → caisse 2029 (0.986) ; 25 % dès ex. 2029 → 2030+ (1.971) |
| Culture | ex. 2028 à 50 %, 2029+ à 100 % | 2029, 2030+ | aucun | ex. 2028 → caisse 2029 |
| Déduction équipements | 25 % ex. 2029, 50 % dès 2030 (100 % dès 2032 si TF=1) | 2030 … | −1 (avancé) | 25 % ex. 2028, 50 % ex. 2029-2030, 50/100 % dès ex. 2031 |
| Logiciels acquis | 50 % dès ex. 2031 (100 % dès 2032 si TF=1) | 2032 … | −1 | 50 % dès ex. 2030 (100 % dès 2031) |
| Déficits | clés 2028+k de `montee` | — | aucun | utilisées comme caisse ; coût dès caisse 2029 |

Le libellé du tableau 4 (« exercices : 25 % en 2028, 50 % dès 2029, logiciels en 2030 ») et la phrase de la note « Porter la déduction à 100 % à partir de l'exercice 2031 » sont cohérents avec ce tableau.

## 3.10 Pourquoi la version 100 % « coûte encore 1,5 » en 2040 — et le constat que sa transition est achevée

Dans le calendrier publié, les millésimes à b = 0.5 (exercices 2029 et 2030) et le millésime 2028 (b = 0.25) cessent de produire des amortissements résiduels après l'exercice 2030 + 7 = 2037 ; à partir de l'exercice 2038 (caisse 2039), les 8 millésimes encore en cours sont tous à b = 1 (équipements) — logiciels dès l'exercice 2034. Numériquement (Md€ de 2025, caisse) : 2037 −2.436 ; 2038 −1.700 ; **2039 −1.478 ; 2040 −1.478**. Le régime établi est donc atteint en 2039. La valeur −1.478 est le coût permanent 2 × (0.674545 + 0.132538) / 1.03^3 = 1.477190, exactement le double du −0.739 de la variante 50 % (linéarité en b, § 3.2.3).

Le solde 100 % de 2040, −0.140 (affiché −0,1), est donc un **déficit permanent** : 1.971 + 0.499 − 1.478 − 1.133 = −0.141 (arrondis), et non un reste de transition. Le texte de la note (`note8p/note.tex`, § IS) écrit au contraire : « En 2040, le bloc est presque revenu à l'équilibre (−0,1 Md€), mais la transition n'est pas achevée, les biens amortis sur longue durée n'ayant pas fini de sortir. » Le modèle ne contient aucun bien à longue durée (plans de 7 ans et 3 ans seulement ; bâtiments hors champ) : l'affirmation est contredite par le code. Ce que la formule perm dit : avec une croissance de 3 %, une déduction intégrale coûte en permanence τ·s·I·(1 − z(3 %)) ≈ 8.07 % × 0.1875 × I pour les équipements, soit 1.48 Md€ de 2025 avec les logiciels.

Remarque sur le clampage de `decale` : la valeur 2040 décalée devrait être la caisse 2041 du calendrier is4 (non calculée) ; is5 réutilise 2040. Comme 2040 (caisse is4, exercice 2039) est déjà en régime pour les deux variantes, l'erreur est nulle (en Md€ de 2025).

## 3.11 Entrée dans le solde et dans les tableaux

```
bouclage4.py:30  IS5 = is5.json['100' si parametres.deduction_taux_final >= 1.0 sinon '50']['composantes']   -> '50'
bouclage4.py:36  is_net_prudent[a] = (IS5.taux_reduit[a] + IS5.culture[a] + IS5.deduction[a]) * K25
bouclage4.py:40  is_revalorisation_deficits[a] = K25 * IS5.deficits[a]
bouclage4.py:45  solde[a] = Σ des lignes sauf 'reserve_plus_values' et 'variante_cir_tiers_restant'
tableaux_v7.py:18  IS5 = is5.json['50'] ; :38-41 is_lignes(an) = {taux_reduit, culture, deduction, pertes = bouclage4.is_revalorisation_deficits}
tableaux_v7.py:22  CR = '2040' (« à terme ») ; :44-45 IS32, ISC et assertion |Σ IS32 − (is_net_prudent + deficits)(2032)| < 0.01
tableaux_v7.py:135-149 tableau 4 : lignes taux réduit, culture, déduction, déficits ; solde = Σ ; arrondi à 1 décimale, signe explicite
tableaux_variantes.py:71-91 tableau 8 : colonnes 2029, 2030, 2031, 2032, 2035, 2040 ; composantes de '50' ; déduction 50 et 100 ; totaux et cumul
```

| caisse | bouclage4 `is_net_prudent` | `is_revalorisation_deficits` | somme | is5 total 50 % |
|---|---|---|---|---|
| 2027 | 0.0 | -0.0 | 0.0 | 0.0 |
| 2028 | 0.0 | -0.0 | 0.0 | 0.0 |
| 2029 | -2.065 | -0.067 | -2.132 | -2.132 |
| 2030 | -3.615 | -0.274 | -3.889 | -3.889 |
| 2031 | -4.598 | -0.627 | -5.225 | -5.225 |
| 2032 | -2.616 | -1.133 | -3.749 | -3.749 |
| 2033 | -0.856 | -1.133 | -1.989 | -1.988 |
| 2034 | 0.361 | -1.133 | -0.772 | -0.771 |
| 2035 | 1.125 | -1.133 | -0.008 | -0.008 |
| 2036 | 1.621 | -1.133 | 0.488 | 0.488 |
| 2037 | 1.731 | -1.133 | 0.598 | 0.598 |
| 2038 | 1.732 | -1.133 | 0.599 | 0.599 |
| 2039 | 1.731 | -1.133 | 0.598 | 0.598 |
| 2040 | 1.731 | -1.133 | 0.598 | 0.598 |

Le docstring de `bouclage4.py` (lignes 1-9) décrit encore l'ancienne entrée (`is_recette_nette_bloc_is_prudent` de is4, séries « déflatées de 3 %/an (euros de 2027 environ) ») : le code lit is5 (Md€ de 2025). La variable `i = IS[y]` (is4 caisse, ligne 33) n'est plus utilisée, ni `PART_NICHES` (lignes 28-29) ; `PART` de `tableaux_v7.py:20` non plus.

### 3.11.1 Contrôle des chiffres publiés

| Chiffre publié | Valeur exacte (source) | Arrondi | OK |
|---|---|---|---|
| Tab. 4, taux réduit 2032 / terme : +2,0 / +2,0 | 1.971 / 1.971 | +2.0 / +2.0 | oui |
| Tab. 4, culture : +0,4 / +0,5 | 0.437 / 0.499 | +0.4 / +0.5 | oui (mais exact 0.499 en 2032, § 3.8.6) |
| Tab. 4, déduction : −5,0 / −0,7 | -5.024 / -0.739 | −5.0 / −0.7 | oui |
| Tab. 4, déficits : −1,1 / −1,1 | -1.133 / -1.133 | −1.1 | oui |
| Tab. 4, solde : −3,7 / +0,6 | -3.749 / 0.598 | −3.7 / +0.6 | oui |
| Tab. 8, solde 50 % 2029 / 2030 / 2031 / 2032 | -2.132 / -3.889 / -5.225 / -3.749 | −2.1 / −3.9 / −5.2 / −3.7 | oui |
| Tab. 8, solde 50 % 2035 / 2040 | -0.008 / 0.598 | 0.0 / +0.6 | oui (−0.008 affiché « 0,0 ») |
| Tab. 8, cumul 50 % | -14.88 | −14.9 | oui |
| Tab. 8, solde 100 % 2032 / 2035 / 2040 | -12.858 / -3.247 / -0.14 | −12.9 / −3.2 / −0.1 | oui |
| Tab. 8, cumul 100 % | -45.09 | −45.1 | oui |
| Tab. 8, déduction 100 % 2040 | -1.478 | −1.5 | oui |
| Note : 100 % coûte 9,1 de plus en 2032, 3,2 en 2035, 0,7 en 2040 | -9.109 / -3.240 / -0.739 | −9.1 / −3.2 / −0.7 | oui |

Cumul 2028-2040 = Σ des totaux 2027…2040 (2027 et 2028 nuls) ; 50 % : -2.132 + -3.889 + -5.225 + -3.749 + -1.988 + -0.771 + -0.008 + 0.488 + 0.598 + 0.599 + 0.598 + 0.598 = -14.881.

## 3.12 Approximations et hypothèses non vérifiées

- **Part imposable de l'investissement, 75 %** (HYP, « non mesurée ») : tous les coûts de la déduction lui sont proportionnels. À 60 % ou 90 % (bornes de `PARTS`), la déduction 50 % à terme vaut −0.591 ou −0.887 au lieu de −0.739 ; en 2032, −4.019 ou −6.029 au lieu de −5.024 (proportionnalité exacte).
- **Plan actuel moitié linéaire, moitié dégressif** (HYP) : coût permanent 50 % (équipements, € 2027) 0.542 (tout dégressif) à 0.807 (tout linéaire) au lieu de 0.675.
- **Durée unique de 7 ans** pour tous les équipements éligibles (HYP) ; informatique (8.5 Md€) incluse avec la même durée.
- **Croissance de 3 %/an de l'investissement, des niches et du taux réduit** (HYP), mais croissance du bénéfice fiscal de 1.02/an en 2026-2027 pour porter les bases en 2027 (AB = 1.0404) : deux hypothèses coexistent.
- **Taux réduit** : coût officiel 2019 (2.2 Md€ pour 13 points), arrondi à 1.7 pour 10 points (au lieu de 1.692), indexé à 3 %/an depuis 2019 ; ni la base 2025 observée (30.6), ni une élasticité n'interviennent dans la série retenue.
- **Facteurs prudents des niches** (0.75 pour la culture) : HYP, sans calibrage.
- **Logiciels acquis** : 40 % de 77.5 Md€ (HYP), plan linéaire 3 ans avec demi-année (HYP).
- **Déficits** : C = 32 Md€/an extrapolé de 25 Md€ (2007-2010), âge moyen 4 ans (HYP) ; montée en charge ad hoc (min(k,4), min(k/4,1)) ; série non indexée sur la croissance ; clés traitées comme années de caisse (en avance d'un an sur la convention exercice + 1).
- **Encaissement à exercice + 1** pour tous les effets (y compris acomptes) : approximation ; la déflation par l'année d'encaissement réduit tout montant « de 2027 » d'un facteur 1/1.092727.
- **Pas d'interaction** : la déduction peut rendre des sociétés déficitaires (leur avantage est alors différé et leur déficit revalorisé) — non compté ; la part imposable de 75 % est la seule prise en compte des pertes.
- **Pas d'effet de retour** (investissement induit, bénéfices) : choix de prudence affiché.
- **Montant culture 2026** = prévisions VM PLF 2026 (OBS de prévision), crédit audiovisuel en hausse (263 contre 223 en 2025).
- **Clampage 2040 et horizon** : `decale` réutilise 2040 pour 2041 ; sans effet ici (régime atteint).
- **Arrondis à 3 décimales** en cascade (is3 `annuel`, is4 `annuel_caisse`, is5) : écarts ≤ 4e-4 Md€, visibles seulement sur 1.970 vs 1.971 (2035).

Vérification des chiffres de sensibilité ci-dessus : −0.739 × 0.60/0.75 = -0.591 ; × 0.90/0.75 = -0.887 ; 2032 : −5.024 × 0.8 = -4.019, × 1.2 = -6.029.

## 3.13 Divergences entre code et textes

| Texte | Ce qu'il dit | Ce que fait le code (chiffres) |
|---|---|---|
| `note8p/note.tex` (§ IS, paragraphe sur le tableau 8) | « En 2040, … la transition n'est pas achevée, les biens amortis sur longue durée n'ayant pas fini de sortir » (variante 100 %). | Transition achevée en caisse 2039 : déduction 100 % = −1.478 en 2039 et 2040 (= 2 × −0.739) ; le −0.14 de 2040 est un solde permanent. Aucun bien à longue durée dans le modèle. |
| `is5_variantes.py:11-12` (docstring) | décalage « à 3 % près sur la ligne décalée » | Exact au arrondi près (écart max 3.3e-4 Md€, § 3.8.5). |
| `is5_variantes.py:53` / tableau 4 et 8 | culture = PART_NICHES × niches prudentes | Mauvaise imputation temporelle : 2029 +0.078, 2030 −0.093, 2032 −0.062 ; cumul −0.248 Md€ ; culture 2032 exacte 0.499 (+0,5) au lieu de 0.437 (+0,4). |
| tableau 4, légende | « Rendements après une décote de 10 à 25 % pour la réaction des entreprises » | Dans la chaîne 50 % publiée, seule la culture subit une décote (25 %) ; le taux réduit retenu (1.971) vaut 67.6 % du statique (2.914 en Md€ 2025), soit une décote implicite de 32 % ; le facteur 0.90 (crédit famille) ne concerne qu'une niche retirée. |
| `note8p/audit/audit_chiffrages.tex` §§ 3.1-3.4 et bilan | déduction −7,0 (2032) / −1,4 (2040) ; IS hors déficits +2,4 ; tableau de la déduction : −3,4 en 2030, −6,0 en 2031, −14,2 en 2033 ; passage à 100 % ; solde −1,8 / +4,1 | Chiffrage d'avant (départ 2029, 100 % dès 2032, sans décalage). Chiffres actuels (50 %) : déduction −5.024 (2032) / −0.739 (2040) ; IS hors déficits 2032 : 1.971 + 0.437 − 5.024 = −2.616 (bouclage4). L'en-tête du document le reconnaît (« Les sections 3 et 4 décrivent encore le chiffrage d'avant »). |
| `audit_chiffrages.tex` § 3.4 | régime établi : « 25 % × 75 % × 84,1 × 8 % = 1,3 Md€, plus 0,25 pour les logiciels : 1,5 » | Code : 1 − z_mix(3 %) = 0.08074 ; I1 = 89.1156 (€ 2027) puis /1.03^3 ; équipements 100 % = 1.2346, logiciels 100 % = 0.2426 (Md€ 2025), total 1.478 (même ordre, décomposition différente : 1.235 + 0.243). |
| `audit_chiffrages.tex` § 3.4 | « Le modèle donne 14,8 Md€ (euros de 2027) … 11 % d'amortissement ordinaire la première année » | Code : 14.7697 ; d_mix[0] = 0.11607 (11.6 %). Cohérent. |
| `note8p/annexes/annexe_is.tex` | « 25 % pour l'exercice 2029, 50 % ensuite », trajectoire en Md€ courants avec réinvestissement −6,66 (2034), −8,98 (2037)… et paliers 75 % (2033) / 100 % (2036) | Code is4 : départ 2029 dans is4 mais publié avec un départ 2028 (décalage is5) ; aucun palier à 75 % dans le code ; à 50 %, réinvestissement = logiciels seuls (−0.720 en 2034, −0.173 en 2037). La colonne « réinvestissement » et la « recette nette » de l'annexe ne correspondent à aucune version actuelle de `is4.json`. |
| `annexe_is.tex`, `audit_chiffrages.tex` | investissement éligible 84,1 Md€ en 2025 | Code : I_2025 = 75.5 + 8.5 = 84.0 (I1 = 89.1156). |
| `is4_reforme.py` noms de clés et `is4.md` § 6 | « deduction_75_puis_100 », « 75_2033_100_des_2036 », « 75 % en 2033, 100 % en 2036 » | Code : 100 % dès l'exercice 2032 (P100), aucun palier 75 % ; `is4.md` donne encore réinvesti −4,41 (2034), −7,04 (2037). |
| `bouclage4.py` docstring | entrée `is_recette_nette_bloc_is_prudent`, euros de 2027 | Code : is5 composantes, Md€ de 2025 ; `IS[y]` lu mais inutilisé. |
| `is3.md` (l. 28-30) | tableau des trois départs en Md€ courants, coût permanent 0,67 (€ 2027) | Cohérent avec is3.json (ex. départ 2028 : 3.80, 6.95, 5.54) ; mais il ne dit pas que le chiffre publié est 0.739 en Md€ de 2025 logiciels compris. |
| tableau 4, statut « DED » de la déduction | déduit | Dépend de trois HYP non mesurées (part imposable 75 %, plan mélangé, croissance 3 %) ; « HYP » ou « DED sous HYP » serait plus exact. |
| `is5.md` (texte des déficits) | « le coût monte de 2029 à 2032 » | Conforme au code ; mais la convention de caisse (exercice + 1) placerait la montée de 2030 à 2033 (§ 3.7). |


## 3.14 Récapitulatif des contrôles numériques effectués

| Contrôle | Résultat |
|---|---|
| Réimplémentation `chemin_mix`, 3 départs, vs `is3.json` | écart max 0.0e+00 |
| Réimplémentation `chemin_gen` (TF = 0.5) vs `is4.json` (clés logiciels, 75→100) | écart max 0 |
| Reconstruction is5 50 % et 100 % (déduction) depuis is4 caisse | identique à 3 décimales pour chaque année |
| Décalage vs série native départ 2028 (équipements) | écart max 3.3e-4 Md€ |
| brut(2040) = perm(0.5) × 1.03^13 | 0.990592462 = 0.990592462 |
| Régime 50 % en Md€ 2025 = (perm équip. + perm logiciels)/1.03^3 | 0.738595 vs 0.739 publié |
| Régime 100 % = 2 × régime 50 % | 1.477190 vs 1.478 publié |
| Taux réduit publié = 1.7 × 1.03^5 | 1.970766 vs 1.971 |
| Déficits central = 0.25 × 32 × (1.03366^4 − 1) | 1.132734 = pal.json |
| Somme is5 (3 composantes) = bouclage4 `is_net_prudent` | égalité à 1e-3 pour 2027-2040 |
| Tableau 4 et tableau 8 vs is5.json | tous les chiffres demandés retrouvés (§ 3.11.1) |
| `git status --short` après rédaction | aucun fichier suivi modifié (voir fin de session) |


---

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


---

# Chiffres du chiffrage dont l'origine est inconnue, incertaine ou non revérifiée

> **Avertissement (16 décembre 2026).** Ce fichier décrit le chiffrage du commit `a1bd33b`, c'est-à-dire l'ancien scénario foncier : taxe nationale calibrée sur 15 Md€ et droits de mutation divisés par deux. Le scénario central est désormais une taxe de 0,5 % de la valeur du sol (28,5 Md€ après capitalisation) avec suppression intégrale des droits, chiffrée selon trois calendriers. Les calculs à jour sont dans `note8p/calculs/foncier6_calendriers.py` (`sorties/foncier6.json`), `foncier3_calculs.py` et `bouclage4.py`. Le résumé, les conventions et la façon de transposer les effets de ce fichier sont dans `note8p/POUR_CORENTIN.md`. Les parties IR-CSG, IS et PFU restent valables, sauf le solde d'ensemble (+4,7 en 2032 et +8,9 à terme au lieu de +0,2 et +4,8).

Cette liste recense les nombres du chiffrage (code de `note8p/calculs` et des modules qu'il appelle, puis texte de `note8p/note.tex`) dont on ne connaît pas, ou n'a pas pu vérifier, l'origine. Elle est faite pour Corentin, qui saura peut-être d'où ils viennent.
Classes : **(S)** source citée dans le code mais non revérifiée ici ; **(I)** origine introuvable ; **(H)** hypothèse d'auteur assumée ; **(E)** écart inexpliqué entre deux sources ou deux calculs.
Quand l'origine d'un nombre n'a pas été trouvée, la ligne le dit. Les chiffres déjà vérifiés le 17/11 (`sorties/verification_bilan_*.md`) n'y figurent que s'ils posent un autre problème.

Conventions :
- Les montants sont en Md€ de 2025. « Solde » désigne le solde publié : +0,243 en 2032 et +4,842 à terme (2040). Un effet positif améliore ce solde.
- Les références renvoient au commit `a1bd33b`. Pendant l'inventaire, une autre session modifiait l'arbre de travail : `foncier3_calculs.py` (report), `is5_variantes.py`, des sorties et `is6_*`, non committés. Certaines valeurs de trajectoire peuvent donc changer après régénération.
- Les effets sont calculés à la main, par lecture du code et des JSON, sans exécuter aucun script. Quand c'est une simple règle de trois, je l'écris. Sinon, j'indique « non chiffré ».

## Les dix chiffres à faire confirmer en priorité (classés par effet sur les soldes publiés)

1. **Normalisation des droits de mutation : série « CSL 2025 » et choix de 2025 comme année des ventes** — (S/E).
   - Où : `foncier_calculs.py:87-91`. Droits sur les logements : 13,568 Md€ en 2025, contre 12,12 en moyenne sur 2023-2024.
   - Mécanisme : la moitié des droits (8,075) est proportionnelle à moyenne(2023-2024) / 2025.
   - Effet de CYCLE[2025], chaque année dès 2031 : +10 % → solde +0,73 ; −10 % → solde −0,90.
   - Effet du niveau de ventes retenu : celui de 2023-2024 → +0,86 ; celui de 2022 → **−1,93** (la marge de 2032 devient négative).
   - À demander : les valeurs de la série T321 du Compte du logement 2025 sont-elles exactes, et 2025 est-elle une année « normale » ?
2. **Part de l'investissement faite par des sociétés imposables : 75 %** — (H, « non mesurée »).
   - Où : `is/simulation_is.py:26`, `is4_reforme.py:165,248`.
   - Effet en 2032 : ±0,50 pour ±10 % ; 60 % → +1,0 ; 90 % → −1,0. La marge de 2032 s'annule à 78,6 %.
   - Effet à terme : ±0,07.
3. **Âge moyen des déficits au moment où ils sont imputés : 4 ans** — (H).
   - Où : `pal_pertes.py:148`. La mesure coûte 1,133 Md€ par an.
   - Effet : ±10 % → ∓0,12 par an ; 2 ans → +0,59 ; 6 ans → −0,63.
4. **Fin du taux réduit d'IS : « chiffre officiel de 2019 », 2,2 Md€ pour 13 points** — (I : le document n'est pas nommé).
   - Où : `is/simulation_is.py:50-54`. Recette d'environ 1,97 par an.
   - Effet : ±10 % → ±0,20 ; prendre la valeur statique du dossier (2,913) → +0,94.
5. **Droits de mutation 2025 de référence : 16,703 (OFGL) contre 17,658 (Insee)** — (E, 0,955 inexpliqué).
   - Où : `foncier_calculs.py:88`, tableau 1.
   - Effet sur base Insee : coût +0,46, donc solde 2032 de +0,24 à −0,22 et solde à terme de 4,84 à 4,38.
6. **Taux effectifs de déduction de la taxe sur le sol** — (H).
   - Valeurs : DED_IS 0,20 (= 25 % × « ~80 % bénéficiaires ») et DED_BAIL 0,25 (= 40 % × « ~60 % au réel »).
   - Où : `foncier_calculs.py:309`. Coût total 1,260 (0,636 pour l'IS, 0,624 pour les bailleurs).
   - Effet : ±10 % → ∓0,13 ; DED_BAIL à ±10 points → ±0,25.
7. **Logiciels acquis : 40 % des 77,5 Md€ de FBCF en logiciels des sociétés non financières** — (H).
   - Où : `is4_reforme.py:250`.
   - Effet de ±10 % : 2031 ∓0,24 ; 2032 ∓0,14 ; à terme ∓0,01.
8. **Déficits imputés par an : 32 Md€** — (E/I).
   - Où : `pal_pertes.py:145-152`, qui écrit « 25 Md€ en 2007-2010, portés à 32 » sans montrer de calcul. La contre-expertise lit environ 35 dans DGFiP n° 51 (non revérifié).
   - Effet : 35 → −0,11 par an ; ±10 % → ∓0,11.
9. **Coût du retour du PFU à 30 % : 1,2 Md€** — (E, sur l'attribution de la source).
   - Où : `pfu_options.py:10,20`. Le code cite le « Sénat, rapport n° 205 ». Or ce rapport donne 1,5 prévu ; le 1,2 constaté vient d'un rapport du Sénat sur le PLFSS 2027.
   - Effet : fourchette 1,1-1,3, soit ±0,1.
10. **Écart inexpliqué de l'IR : 7,517 Md€** — (I).
    - Où : `ircsg4_modele.py:204`.
    - Effet sur le solde : nul par construction.
    - Mais cet écart entre dans la recette à tenir (237,665). S'il est mal mesuré, le barème se trompe au plus de 0,57 point (0,29 point pour la moitié), et tous les cas-types bougent (Julie, effort des retraités, Antoine).

## IR-CSG

L'identité de la recette à tenir ne fait pas intervenir l'impôt observé (OBS), les avantages conservés (KEPT) ni les avantages gardés (GARD), tant que l'écart inexpliqué UNEX est positif (`1_ir_csg.md` §10). Une erreur sur l'IR change donc les taux du barème, pas le solde. Repère de conversion : 1 Md€ ≈ 0,076 point de barème (13,1 Md€ par point).

| Cl. | Chiffre | Où il sert | Ce qu'il détermine ; effet si faux | Origine connue | Ce qui manque | Qui / où chercher |
|---|---|---|---|---|---|---|
| I | UNEX = 7,517 Md€ (écart entre l'impôt observé ramené et l'impôt que le modèle reconstruit) | `ircsg4_modele.py:204` ; recette à tenir `:263` | Entièrement à la charge du nouveau barème. Solde 0. Barème : au plus ±0,57 point (moitié : 0,29) | Calculé comme un résidu | Ce qui le compose : revenus hors modèle ? calendrier ? CSG mal classée ? | Corentin ; DGFiP n° 53 ; décomposition par case de la 2042 |
| E | F_SAL = 1,20 (passage du net imposable à l'assiette CSG, abattement de 1,75 % déjà compris) puis ACT = 0,9825 appliqué en plus | `ir_csg/ir_csg.py:121-129` ; `ircsg3_droit.py:30` | Abattement de 1,75 % compté deux fois ? +2,03 Md€ sur la recette à tenir, soit ≈ +0,15 point. Solde 0 | Commentaire du code : cas-types OpenFisca de 21 à 250 k€ (« 9,2 % × 1,20 ») | Savoir si ACT doit s'appliquer à une assiette déjà abattue (relevé par la contre-expertise) | Auteur de `ircsg3_droit.py` ; OpenFisca |
| H | Crédit pour revenus de source étrangère : 3,833 × 0,5 = 1,9165 conservés (« moitié supposée sur des revenus du barème [H] ») | `ircsg4_modele.py:173` ; `ircsg4_donnees.py:148` (× 0 dans le tableau des niches) | Entre dans KEPT : aucun effet sur le barème tant que UNEX > 0. Solde 0 | Coût : Évaluation des voies et moyens ; coefficient 0,5 = hypothèse | La part réelle ; la cohérence entre × 0 et × 0,5 | Totaux par case de la 2042 (revenus de source étrangère) |
| S | 33,0 Md€ de salaires de source étrangère (1xF, 1xG), « sans CSG française » | `ir_csg/ir_csg.py:112-119` | Assiette simulée. Non chiffré (±10 % = ±3,3 Md€ d'assiette) | Totaux 2042, revenus 2024 (data.economie.gouv.fr) | Le traitement sans CSG est contesté par la contre-expertise | DGFiP, totaux nationaux de la 2042 |
| I | COUPLES = 13,05 M | `ir_csg/bareme_lisse.py:49` | Individualisation et lissage du barème. ±10 % → ≈ ±1,3 Md€, soit ±0,1 point (règle de trois). Solde 0 | **Aucune** : ENFANTS = 18,0 M est détaillé juste au-dessus (0CF + 0DJ + 0CH/2), COUPLES ne l'est pas | La source ; l'année ; mariés et pacsés seulement ou aussi les concubins ? | IRCOM / DGFiP n° 41 (foyers imposés en commun) ; Insee |
| I | Répartition des familles par nombre d'enfants : 43,5 / 38,6 / 13,1 / 4,8 % (1, 2, 3, 4 enfants et plus ; moyenne 1,79) | `ircsg3_modele.py:45` | Répartition des 18 M d'enfants entre foyers, donc coût de la franchise (16,5) et gagnants/perdants. Non chiffré | **Aucune** dans le code | La source et l'année | Insee (familles selon le nombre d'enfants) ; CNAF |
| S | 43 % des couples ont des enfants à charge (57 % n'ont personne à charge) ; les enfants restants vont aux concubins « en même proportion à tous les niveaux de revenu [H] » | `ircsg3_modele.py:50-60` | Répartition familiale. Non chiffré | DGFiP Analyses n° 8, janvier 2025, revenus 2022 (cité) | Vérification du 57 % ; répartition par revenu des concubins | DGFiP Analyses n° 8 |
| E | CSG sur les pensions : 25,4 Md€ (CCSS) ; 25,82 ailleurs dans le dossier (audit IR) | `ir_csg/ir_csg.py:162` | +0,42 sur l'impôt observé ; barème inchangé (identité). Solde 0 | CCSS, année non précisée à cet endroit | Quel chiffre, pour quelle année | Rapport de la CCSS |
| E | CEHR du barème : 0,5966 dans le code, « 0,55 » dans `audit/audit_chiffrages.tex:133,147,245` | `ircsg_modele.py:36` | Écart de 0,047, soit 0,004 point | CEHR totale 1,39 (DGFiP n° 53 ; pfu/README) ; clé de répartition 1 − capital/RFR [H] | L'origine du 0,55 | Corentin |
| S | Ajustement du droit 2032 : 1,045 = 0,894 (Girardin) + (0,57 − 0,419) | `parametres.json` ; `figure_bilan_v5.py:45` | Le modèle donne maintenant 0,5874 au lieu de 0,57 : écart 0,017, soit 0,0013 point | Décomposition du 17/11 (`verification_bilan_ir.md`), figée dans le code | Un recalcul automatique | — |
| S | CSG induite par la fin de l'abattement : 1,33 Md€ | `figure_bilan_v5.py:45` | Répartition dans la figure bilan seulement | `verification_bilan_ir.md` (valeur figée) | Un recalcul | — |
| H | F_GER = 1,35 (gérants, « hypothèse ») ; F_AUT = 1,15 (autres revenus) | `ir_csg/ir_csg.py:129,144` | CSG reconstituée (impôt observé). Barème inchangé. Non chiffré | Hypothèse | Des cas-types de gérants et d'indépendants | OpenFisca |
| H | Coefficients de retenue des niches : épargne salariale 2,890 × 0,85 ; impatriés × 0,25 ; autres réductions × 0,55 (0,55 × 0,293) | `ircsg4_donnees.py:143,154,159` | Niches supprimées (SUPP 16,826) : ±10 % de SUPP → ∓0,13 point ; épargne salariale ±10 % → ±0,25 Md€. Solde 0 | Coûts : Évaluation des voies et moyens, tome II (PLF 2026), CPO 2026 (tableau 15), DGFiP n° 41 ; coefficients = hypothèses | Le raisonnement derrière chaque coefficient | Corentin |
| H | Part des retraités dans le crédit d'impôt pour l'emploi à domicile : 55,17 % (ajustée par moindres carrés positifs sur les fiches CPO) | `ircsg4_donnees.py` (FICHES) | Effort des retraités : ±10 points → 0,70 Md€ (≈ 50 € par foyer retraité). Solde 0 | Ajustement, pas observation | Une part observée | DGFiP (7DB par âge) ; CPO |
| S | ASPA : taux de recours 50 % (DREES, fin 2016) ; 752 800 allocataires (DREES 2025, fiche 28) ; plafond 12 411,44 € | `ircsg4_modele.py:344-362` | Coût 0,212 dans la recette à tenir : recours ±10 % → ±0,02 Md€ | DREES, cités | Un taux de recours plus récent que 2016 | DREES |
| H | Élasticités du revenu imposable : centrales (0,15 ; 0,20 ; 0,30 ; 0,40), basses (0,05 ; 0,05 ; 0,15 ; 0,20) | `ir_csg/bareme_v3.py:98` ; `synthese/modele_purs.py:343` | Gain d'efficacité 2,385 (1,015-5,161), hors solde | `synthese/modele_purs.py` cite « cours/elasticites-france.tex » | L'étude qui fonde chaque valeur | Cours, note sur les élasticités |
| H | Revenus au PFU : 99,84 Md€ (70,50 + 26,72 + 0,95 + 1,67) ; répartition entre tranches « mixte » | `ir_csg/ir_csg.py:141-144,159` | Part de CEHR due sur le barème ; cas-types. Non chiffré | Le code dit : « La répartition entre tranches des revenus au PFU n'est pas publiée » | Une répartition par tranche | DGFiP (données fiscales individuelles) |
| E | Pont 260,163 → 226,844 : « 33,319 maintenus » comprend 1,669 de calendrier et 0,597 de CEHR ; 1,857 de CSG hors déclarations ; reste inexpliqué 1,86, ou 5,36 si les ≈ 3,5 Md€ de CSG sur les loyers sont fusionnés | `1_ir_csg.md` §15 ; tableau 1 | Affichage du tableau 1 ; effet sur le barème non chiffré | Solde comptable | Le classement de la CSG sur les loyers ; le mot « maintenus » | Corentin ; CCSS |
| H | Frais réels si le forfait disparaissait : le montant déclaré « aurait presque doublé » ; frais déclarés = 1AK + 1BK (26,54 + 8,64 Md€) | `ircsg3_modele.py:40` ; note l. 143 | Donne les 11,6 Md€ de comparaison. Hors solde | 1AK et 1BK : totaux 2042 ; doublement = hypothèse | Un fondement pour le doublement | DGFiP (frais réels selon la distance) |

## Foncier

| Cl. | Chiffre | Où il sert | Ce qu'il détermine ; effet si faux | Origine connue | Ce qui manque | Qui / où chercher |
|---|---|---|---|---|---|---|
| S/E | CYCLE : droits sur les logements de 2021 à 2025 = 16,418 / 16,818 / 13,002 / 11,239 / 13,568 Md€ | `foncier_calculs.py:87` | RAP_PERM = 0,966866 et D_FR = 16,150. CYCLE[2025] ±10 % → moitié des droits à 7,341 / 8,972, soit solde +0,73 / −0,90 chaque année dès 2031. Chaque point de droits (2,8 Md€, note l. 195) bouge de la même façon | Le code dit « CSL 2025 » ; `foncier/notes/inventaire.md:308` renvoie au Compte du logement 2025, série T321 [TEXTE LU] | Les valeurs elles-mêmes ; leur champ (département et commune ? majoration temporaire de 2025 comprise ?) | SDES, Compte du logement ; OFGL |
| H | Niveau de ventes de référence = 2025 | `foncier_calculs.py:99-102` | Ventes au niveau 2023-2024 → moitié 7,21 (solde +0,86) ; au niveau 2022 → 10,01 (solde −1,93) | Choix | Une justification de 2025 comme niveau permanent | Corentin |
| E | Droits 2025, tous biens : 16,703 (OFGL, vérifié le 17/11) contre 17,658 (Insee, tableau 1) | `foncier_calculs.py:88` ; `2_foncier.md` §3.5 | Sur base Insee : moitié 8,537 (+0,46), solde 2032 −0,22 et solde à terme 4,38. Autres séries : DGFiP 2025 « DMTO et droits d'enregistrement » 19,180 (part de l'État 11 %) ; comptabilité nationale, droits d'enregistrement 2024 : 14,663 | OFGL ; Insee | 0,955 d'écart inexpliqué (en plus des 0,553 de normalisation) | OFGL ; Insee (compte des APUL) |
| E | RAP_PERM = 0,966866 dans le code, « × 0,9655 » dans l'audit | `foncier_calculs.py:91` ; `2_foncier.md` | ±0,01 | Calculé | Laquelle des deux valeurs est à jour | — |
| S | D_AUT_FR = (16,703 − 13,568) × 0,967 = 3,03 Md€ (locaux, terrains), « même correction [S, non vérifié] » | `foncier_calculs.py:92` | La moitié (1,52) entre dans le coût : ±10 % → ∓0,15 | Calculé ; la correction est reprise des logements | La correction de la majoration temporaire vaut-elle pour ces biens ? | OFGL ; DGFiP (droits par nature de bien) |
| H | Réaction des ventes σ = 0 (non comptée, l. 195) ; grille σ ∈ {3, 6, 8} % par point de droits, sans source | `foncier_calculs.py:104-105` | σ = 6 → coût 6,59, soit +1,49 favorable non compté | Choix prudent assumé | Une source pour la grille | Littérature sur la sensibilité des transactions aux droits de mutation |
| H | r = 3 % (capitalisation, « 4 % en variante ») | `foncier_calculs.py:43` ; `foncier3_calculs.py:53,96-98` | Recette fixée à 15 : taux 0,254 % (r = 2 %) / 0,239 % (r = 4 %). À taux fixé : 14,46 / 15,29. Change aussi la baisse de valeur (7,5 %) | Hypothèse | — | IPP n° 71 ; Insee (rendement locatif) |
| H | K = 4 (le sol taxé 4 fois plus que le bâti dans la part communale) | `foncier_calculs.py:42` | Recette communale inchangée : solde 0. Détermine gagnants et perdants (appartement neuf 780 → 310 €) | Choix | — | — |
| H | Sol des HLM : 603 Md€ (« majorant ») | `foncier_calculs.py:133` (calcul : `synthese/calculs_foncier.py:246-252`) | Part des entreprises à l'IS, donc déductibilité : ±10 % → ±0,027 ; sans retrait des HLM → −0,27 | Estimation du dossier | Une valeur observée | Insee (comptes de patrimoine des organismes HLM) ; ANCOLS |
| H | DED_IS = 0,20 et DED_BAIL = 0,25 | `foncier_calculs.py:309` | Voir priorité n° 6 : ±0,13 ; DED_BAIL ±10 points → ±0,25 | Le « ~80 % bénéficiaires » et le « ~60 % au réel » ne sont pas sourcés | Part des sociétés bénéficiaires ; part des bailleurs au réel | DGFiP n° 51 (sociétés bénéficiaires) ; totaux 2044 contre 4BE (micro-foncier) |
| H | Report de paiement : ELIG 0,25 ; RECOURS 0,5 ; H_REP 1/15 | `foncier_calculs.py:306-308` | Coût −0,473 en 2032 et −0,221 en 2040. ELIG × RECOURS ±10 % → ∓0,047 / ∓0,022. H_REP 1/12 → +0,026 / +0,056 ; 1/20 → −0,028 / −0,068 | Hypothèses | Exemples de reports existants (taux de recours) | Corentin |
| E | Intérêt du report I_REP = 3 % nominal appliqué à des montants en € de 2025 | `foncier_calculs.py:305` | En unités cohérentes : −0,480 en 2032 et −0,276 en 2040, soit un foncier à terme de 5,389. Effet −0,007 / −0,055 | Convention [C] | La correction est en cours dans une autre session (non committée) | — |
| H | PHI = 0,03 : part des ventes décalée de décembre à janvier par point de baisse annoncée | `foncier_calculs.py:303` | Donne −0,5 en 2027 et le profil 2028-2031 ; effet cumulé ≈ nul. Non chiffré | Le code renvoie à Bérard et Trannoy 2018 (+26 % de ventes le mois qui précède une hausse de 0,7 point) | Le passage d'une hausse ponctuelle à trois baisses annoncées | — |
| I | TAU0_NU = 0,0008 (taux actuel de taxe foncière sur les terrains nus) | `foncier_calculs.py:148` | Base et recette communales sur les terrains nus. Non chiffré | **Aucune** | La source | DGFiP (taxe foncière sur le non-bâti) ; OFGL |
| S | Taxe foncière des ménages en 2017 : 19,2 Md€, « Insee IA 91 » | `foncier/simulation.py:45` | Calage de la taxe foncière du modèle. Non chiffré | IA 91 = André et Meslin, Insee Analyses n° 91 (2023, données 2017) | L'endroit où figure le 19,2 dans la publication | Insee Analyses n° 91 |
| H | Champ du modèle = métropole hors Alsace-Moselle, extrapolé par F_2324 (part du champ dans les droits 2023-2024) | `foncier_calculs.py:41,89-90` | Passage du modèle à la France entière. Non chiffré | Construction | DOM et Alsace-Moselle traités comme la moyenne | — |

## IS

| Cl. | Chiffre | Où il sert | Ce qu'il détermine ; effet si faux | Origine connue | Ce qui manque | Qui / où chercher |
|---|---|---|---|---|---|---|
| H | Part imposable de l'investissement : 75 % (« non mesurée ; 25 % implicite pour les déficitaires ») | `is/simulation_is.py:26` ; `is4_reforme.py:165,248` | 2032 ±0,50 ; à terme ±0,07 ; marge 2032 nulle à 78,6 % ; 60 / 90 % → +1,0 / −1,0 | Hypothèse | La part de l'investissement des sociétés bénéficiaires | Insee ESANE-FARE croisé avec les liasses fiscales ; DGFiP |
| H | Investissement 2025 : 84,0 Md€ (75,5 + 8,5 : autres machines et équipements + TIC des SNF, Insee 8.212 ; vérifié le 17/11) | `is/simulation_is.py:22` | Le coût est proportionnel à I × part imposable : ±10 % → même effet que la ligne précédente | Insee 8.212 | Un périmètre sans bâtiments : c'est un choix | — |
| H | Logiciels acquis : 40 % de 77,5 Md€ (FBCF logiciels et bases de données des SNF, Insee 8.212) ; amortissement linéaire sur 3 ans au prorata [H] | `is4_reforme.py:250-252` | 2031 ±0,24 ; 2032 ±0,14 ; à terme ±0,01 | 77,5 : Insee ; 40 % : hypothèse | La part des logiciels achetés et non produits en interne | Insee (logiciels produits pour compte propre) |
| H | Durée d'amortissement de 7 ans et plan mixte | `is/simulation_is.py:28` | Régime établi 0,739 (100 % : 1,478) ; ±0,12 selon le plan | Hypothèse | Une durée observée | Liasses fiscales |
| H | Croissance nominale de l'investissement : 3 % | `is/simulation_is.py:23` | Régime établi 0,51 (2 %) / 0,95 (4 %) au lieu de 0,74 | Hypothèse commune du dossier | — | — |
| I | Taux réduit : « chiffre officiel de 2019 », 2,2 Md€ pour 13 points → 1,7 pour 10 points | `is/simulation_is.py:50-54,128` | ±10 % → ±0,20 ; valeur statique (2,913) → +0,94 | Document non nommé | Le document et l'année | Évaluation des voies et moyens (dépense fiscale du taux réduit des PME), à vérifier |
| H | Réaction aux suppressions : crédits culture 0,75 (prudent) / 0,9 ; mécénat 0,85, zonages 0,80, famille 0,90 (comptés en partie III) | `is4_reforme.py:228-233` (« [H], justification dans is4.md ») | Culture ±10 % → ±0,05. La note écrit « 0,4 à 0,5 milliard » (l. 216) : correspondance exacte non reconstituée ici | Hypothèses | Selon la contre-expertise, trois crédits s'éteignent peut-être déjà en droit actuel (−0,177 à terme ; non revérifié) | Voies et moyens, tome II, PLF 2026 (dates d'extinction) |
| E/I | Déficits imputés par an C = 32 Md€ (grille 25 / 32 / 40) | `pal_pertes.py:135-152` | 35 → −0,11 par an ; ±10 % → ∓0,11 | 25 Md€ en 2007-2010 (CGE 2010, rapport Carrez n° 3718, `pal_pertes.py:135-136`) ; le « portés à 32 » n'est pas expliqué | Le calcul du 32 ; la valeur de DGFiP n° 51 (≈ 35 selon la contre-expertise) | DGFiP n° 51 ; Corentin |
| H | Âge des déficits a = 4 ans ; montée en charge linéaire sur 4 ans | `pal_pertes.py:148-149` | ±10 % → ∓0,12 ; 2 ans → +0,59 ; 6 ans → −0,63 | Hypothèse (« 2 à 6 ans [H] ») | L'âge moyen des déficits imputés | DGFiP (ancienneté des déficits reportés) |
| S | Indexation : OAT à 10 ans, moyenne 2025 (BCE), 3,366 % | `pal_pertes.py:12,33` | Taux ±10 % → ≈ ±0,12 | BCE (cité) | — | — |
| H | Croissance du bénéfice fiscal : +2 % par an en 2026-2027 (« hypothèse H7 ») | `is/simulation_is.py:38-42` | Bases portées à 2027 (× 1,040) ; ±1 point → ≈ ±0,02 sur le taux réduit | Le PLF 2026 prévoyait +2,5 % ; le tome I du PLF 2027 n'est pas en ligne | Le tome I du PLF 2027 | Voies et moyens, tome I, PLF 2027 |
| E | Baisse à 22,5 % : 6,3 Md€ (note l. 212) = 6,5 / 1,03 | `is4_figure_g7.py:17` | Texte seulement : 2,5 % × 256,8 = 6,42 en € de 2025 ; `is3_reforme.py:294` donne 7,475 (€ de 2027, base à 15 % comprise) | Calcul | Deux déflations successives ? | — |
| E | CIR : 7,4 (2027, Sénat, note de présentation « Remboursements et dégrèvements », PLF 2027) ; 7,8 en 2024 et 8,0 en 2026 (note l. 216) ; profil d'encaissement W [H] ; F_PRUD 0,80 | `is4_reforme.py:171-188` | Hors solde (le CIR est compté en partie III). Variante « tiers restant » 2,6 × 0,8 = 2,1 (`bouclage4.py:44`) | Sources citées | Les 5,2 Md€ de la partie III ne sont pas recalculés dans ce dépôt (I) | Partie III du rapport |

## PFU

| Cl. | Chiffre | Où il sert | Ce qu'il détermine ; effet si faux | Origine connue | Ce qui manque | Qui / où chercher |
|---|---|---|---|---|---|---|
| E | Coût du retour à 30 % : 1,2 Md€ (fourchette 1,1-1,3) | `pfu_options.py:10,20` | ±0,1 sur tous les soldes | Code : « Sénat, rapport n° 205 ». Vérification du 17/11 : le n° 205 (PLFSS 2026, nouvelle lecture) donne 1,5 prévu ; le 1,2 vient d'un rapport du Sénat sur le PLFSS 2027 (avis n° 139 selon la contre-expertise), le 1,3 d'un compte rendu de la commission des finances | Corriger la référence | Sénat, PLFSS 2027 |
| S | Assiette de 79,6 Md€ (revenus 2024), × 1,03 | `pfu_options.py:17` | Variantes. Écart avec les 79,3 de la contre-expertise **résolu** : 2DC + 2TR + 2TS + 3VG + 3AN − 3VH = 79,614 (`pfu/calculs_pfu.py:56`) | Totaux 2042 | — | — |
| E | 82 Md€ × 12,8 % = 10,49 Md€ d'IR forfaitaire, contre 8,43 d'IR hors barème en 2025 (DGFiP n° 53) | `pfu_options.py:17` ; `ir_csg/ir_csg.py:145-146` | Pas d'effet sur le 1,2 (valeur constatée). Variante à 25 % : 2,6 → ≈ 1,8 si l'assiette valait 65,9 (= 8,43 / 12,8 %) ; règle de trois, ordre de grandeur | — | Piste non vérifiée : la case 2DC compte aussi les foyers qui ont opté pour le barème (2OP) | DGFiP (totaux 2042 selon l'option) |
| S | Élasticité de 0,77 (0,22-0,96 ; « Lefebvre, Lehmann et Sicsic ») | `pfu_options.py:5,24` | Variante à 25 % : 3,8 (3,4-4,8), hors solde | Citée sans année ni tableau | La référence complète | Corentin |
| S | Hausse de 2026 : 1,5 Md€ prévu (LCP, 05/12/2025, « SECONDAIRE ») ; taux de 31,4 % (LFSS 2026) | `pfu/donnees/pfu_chiffres.csv` ; `pfu_options.py:3-4,17` | Contexte | Source secondaire | La source primaire | Évaluation préalable du PLFSS 2026 |

## Bouclage et transversal

| Cl. | Chiffre | Où il sert | Ce qu'il détermine ; effet si faux | Origine connue | Ce qui manque | Qui / où chercher |
|---|---|---|---|---|---|---|
| H | Croissance nominale G = 3 % (bases, investissement, PIB) ; conversion en € de 2025 | Tous les scripts | Non chiffré globalement ; IS en régime établi ±0,2 | Convention | — | — |
| E | Plusieurs taux : 5 % (entreprises et État, `is/simulation_is.py:27`), 3,25 % (taux d'emprunt de l'État, « hypothèse, 3 à 3,5 % », `:125`), 3,366 % (OAT 2025, `pal_pertes.py`), 3 % (intérêt du report, nominal), 3 % (capitalisation du sol) | IS, foncier | Non chiffré globalement (voir le report, ligne foncier) | Hypothèses | Un taux unique, ou une justification de chacun | — |
| E | « Près de 0,2 point de PIB » à terme | Note l. 40 et 112 | 4,842 / 2 991 = 0,162 point (PIB 2025 Insee, `is/simulation_is.py:126`) | Calcul | « 0,16 point » serait plus juste | — |
| H | Départ en 2028 ; « à terme » = 2040 | `tableaux_v7.py:22` | 2032 est l'année la plus fragile (marge +0,24) | Choix | — | — |
| H | CRDS : on raisonne à **régime inchangé, comme aujourd'hui** (taux, assiette et durée actuels) | Référence 2032 du bloc IR-CSG | Barème seulement, solde 0. La contre-expertise estime l'écart à ≈ 7,68 Md€ si la CRDS sortait de la référence (non revérifié) | Convention retenue à la demande de l'auteur | La date d'extinction de la CADES n'est pas modélisée : c'est voulu | — |
| H | IR neutre (0) par construction | Bouclage | Toute erreur sur l'IR passe dans les taux, jamais dans le solde | Convention | — | — |
| E | Tableau 1, ligne foncière : 61,8 → 67,3 | `tab1.tex` ; `2_foncier.md:251` | La ligne mélange 17,658 (Insee) et la référence de 16,150. L'écart affiché (5,44) égale le solde foncier à terme (5,444) par coïncidence (17,658 − 8,1 ≈ 8,075 + 1,481) | — | Une base unique pour le tableau | — |
| E | Trajectoire annuelle (note l. 102) : −0,5 en 2027, −1,3 en 2031, +0,2 en 2032, +2,0 en 2033, cumul +0,6 fin 2032 | `bouclage4` ; `tableaux_v7` | Sorties en cours de régénération par une autre session (report, crédits culture, déficits décalés) | Calculé | À reconfirmer après régénération | — |

## Texte de la note (`note8p/note.tex`, version `a1bd33b`)

| Cl. | Chiffre | Où il sert | Ce qu'il détermine ; effet si faux | Origine connue | Ce qui manque | Qui / où chercher |
|---|---|---|---|---|---|---|
| I | 110 Md€ d'élargissement (l. 28) ; 95 Md€ de baisse des taux et 14 Md€ de franchise (l. 110) | Texte | Aucun effet sur le solde | Non retracés dans un JSON par cet inventaire | Le JSON source | `sorties/ircsg4.json` |
| E | Franchise : 14 Md€ (l. 110) contre 16,5 Md€ pour sa suppression (l. 167) | Texte | — | Sans doute deux définitions (coût brut, gain à recette constante) | Une phrase d'explication | — |
| E | « Chaque millier d'euros de franchise coûte de l'ordre de 3 Md€ » (l. 160) | Texte | Coût moyen 16,5 / 4,7 = 3,5 ; l'inventaire a aussi trouvé 2,9 (coût marginal, non relu) | Calcul | Choisir l'un des deux et le dire | — |
| S | 19 Md€ (l. 29) et 19,2 Md€ (l. 143) de niches | Texte | Somme du tableau des niches avec les coefficients [H] ci-dessus | Voies et moyens PLF 2026, CPO 2026, DGFiP n° 41 | Voir les coefficients | — |
| S | Taux marginal maximal de 55 % → 48 % (l. 31 et 135) | Texte | — | 55,4 % dans `pfu_chiffres.csv` (« Cours refaire-l-impot.tex », SECONDAIRE) | La décomposition primaire (45 % + CEHR + CSG non déductible) | Cours |
| E | Julie : 1 608 €, 36 %, « près de 580 € » (l. 135) | Texte | `ircsg4.json` : 1 608,46 ; 35,66 % ; elle garde 1 034,94 aujourd'hui et 1 108,12 demain. 1 608 − 1 035 = 573,5 : le « 580 » n'est pas retrouvé. Les « 10,7 % » et « 3 600 à 5 400 euros » ne sont pas retracés ici | Script | — | — |
| E | Effort des retraités : 9,7 Md€, soit 690 € par foyer (l. 145) | Texte | Réconciliation de l'inventaire : 9,46 Md€ et 673 € ; écart de 0,24 inexpliqué | Modèle | — | `ircsg4.json` |
| E | Gain d'efficacité « de l'ordre de 2 milliards » (1,0-5,2) (l. 153) ; « 1 à 5 Md€ » (l. 162) | Texte | JSON : 2,385 (1,015-5,161) ; `sorties/ircsg4.md` affiche encore 3,0 (1,3-6,3), sortie périmée | Modèle | Arrondir à 2,4 | — |
| S | Bade-Wurtemberg : taux réduit de 30 % ; Karlsruhe +76 / −20 / −40 % ; décision de la Cour fédérale des finances du 20 mai 2026 (l. 184) | Texte | — | « Projections de la ville (2024) », sans document précis | Non revérifié | Ville de Karlsruhe ; BFH |
| S | CPO 2026, tableau 16 : 55 % paient moins (130 €), 45 % plus (161 €), 2,1 Md€ (l. 184) | Texte | Cohérence interne : 0,55 × 130 ≈ 0,45 × 161 ≈ 72 € | CPO, cité | Non revérifié ici | Rapport CPO 2026 |
| S | La valeur du sol bâti a « plus que quadruplé » rapportée au PIB (l. 184, figure g10) | Texte | — | Comptes de patrimoine (figure) | Non revérifié ici | Insee 8.200 |
| E | IPP n° 71, tableau 2.6 : 0,09 % → 93-96 % à 3 % ; « 62 à 64 % à 2 % » (l. 189) | Texte | Avec le même rapport taxe/valeur (0,31-0,32 %) que celui qui donne 93-96 % à 3 %, on obtient **65-67 %** à 2 % | Calcul d'auteur, sans script ni note de lecture | Le rapport taxe/valeur retenu | Rapport IPP n° 71 |
| E | Spector : assiette « d'environ 6 000 milliards » → 3 300 → 80 milliards (l. 189) | Texte | Avec l'assiette du modèle (6 656 Md€) : 90,76 au lieu de 80 (contre-expertise) | *L'Express*, 8/11/2026 (non revérifié) | Dire qu'il s'agit d'un arrondi | — |
| S | 2,8 Md€ par point de droits de mutation (l. 195) | Texte | = D_FR / 5,807 ; ±10 % de CYCLE[2025] → ∓0,25 | Calcul | Dépend de la priorité n° 1 | — |
| E | 6,3 Md€ pour 22,5 % (l. 212) | Texte | Voir la ligne IS : 6,42 sans la seconde déflation | — | — | — |
| S | France Stratégie, rapport 2023 (l. 263) | Texte | Affirmation sur l'investissement | Rapport cité sans page | Non revérifié | Rapport du comité d'évaluation des réformes de la fiscalité du capital |
| E | Appartement neuf de 290 000 € : recette communale 780 → 310 € (l. 292) | Texte | `pal_maires.py` calcule en B_E10 (taux sur le bâti 0,1423 %), alors que le scénario central est B_E15, qui donne 316 € ; « sol 25 % » [H] | Script | Recalculer en B_E15 | — |
| H | Dotation de 5 000 € par logement supplémentaire ; grille 150 000 / 280 000 / 300 000 logements (l. 293) | `pal_maires.py:81-85` | 0,75 à 1,5 Md€ par an | Grille hypothétique ; 279 700 logements commencés en 2025 (SDES, cité) | Le net des démolitions et les zones éligibles ne sont pas modélisés | SDES |
| E | Antoine : 47 100 € ; Béatrice : 58 400 € (l. 300) | `sorties/pal.json` | Calculés sur un barème antérieur (premier taux 0,014459) : 47 061 / 58 421. Avec le barème actuel (0,014717, `pal_bareme.py:16`), la contre-expertise trouve 46 999 / 58 364 (non recalculé ici), soit des arrondis 47 000 / 58 400 | Script | Régénérer `pal.json` | — |
