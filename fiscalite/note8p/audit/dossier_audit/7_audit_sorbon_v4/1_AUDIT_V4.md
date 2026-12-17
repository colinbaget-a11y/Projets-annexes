# Audit du document « Sorbon-v4 » (18/12/2026)

## Verdict

L'arithmétique de Sorbon-v4 est juste partout où on l'a refaite, et toutes les sources vérifiées existent et disent
ce qu'il leur fait dire. Quatre points changent pourtant les chiffres :

1. **Foncier.** Le coût des droits de mutation est calculé sur les ventes de 2025 (16,2 Md€). Les auteurs ont décidé
   de le calculer sur la moyenne 2016-2025 du ratio droits/PIB (0,665 %), soit 18,8 Md€. Le gain foncier net passe de
   5,5 à 4,2 Md€ en 2032.
2. **IS.** La page IS garde des paramètres antérieurs au 17/12 : taux réduit 2,0 Md€ (au lieu de 2,8) et déficits
   imputés 32 Md€ (au lieu de 35).
3. **PFU.** Sorbon-v4 a raison : les 1,2 Md€ de la hausse de 2026 sont une prévision de la CCSS, pas un rendement
   constaté. Nos documents ont été corrigés.
4. **IR.** Le modèle de populations synthétiques tourne et se reproduit, mais son premier taux (1,7 %) est trop haut
   d'environ 0,3 à 0,6 point. Le nôtre (0,66 %) est probablement trop bas d'environ 0,4 à 0,8 point. Mis sur des
   définitions comparables, les deux convergent vers **1,0 à 1,5 %, centre vers 1,3 %** (`2_rapport_ir.md`).

## 1. Foncier (scénario de Sorbon-v4 : 0,25 % sur le sol, droits divisés par deux)

Tout se refait.

| Contrôle | Résultat |
|---|---|
| Capitalisation | S' = L/(r+t) = S·r/(r+t) = 6 656 × 0,03/0,0325 = 6 144 Md€ (−7,7 %) |
| Recette | T = 0,25 % × 6 144 = 15,36 Md€ |
| Taux communaux | b = 45,3 / (6 560 + 1,2 × 6 144) = 0,325 % ; s = 1,2 × b = 0,39 % |
| Achat à 300 000 € | droits 17 400 € → 8 700 € |
| Parcelle de 500 000 € | 1 950 € ; avec 2 M€ de bâti, 8 550 € |
| Si les ventes montent de 10/20/30 % | perte de droits 7,3 / 6,5 / 5,7 Md€ |
| Déductibilité | (0,20 × 0,212 + 0,25 × 0,166) × T = 0,0839 T = 1,29 Md€ |

**Désaccord : la base des droits de mutation.**

- Décision des auteurs : D̄ = 16,15 × 0,665/0,571 = 18,82 Md€, donc demi-suppression à 9,41 Md€ (Sorbon-v4 : 8,1).
- Gain net 2032 : 15,4 − 9,4 − 1,3 − 0,5 = **+4,2 Md€** (Sorbon-v4 : 5,5) ; à terme +4,4.
- Avec les ventes de 2025, on retrouve exactement les 5,5 de Sorbon-v4.
- Point mineur : la ligne 2030 de Sorbon-v4 (6,1) prend un report de déductibilité de 0,3 Md€. Avec la règle des
  reports à l'échelle T/28,53, on trouve 0,56.

**Solde de l'ensemble avec ce foncier et nos IS/PFU, IR neutre (Md€ de 2025)**

| 2027 | 2028 | 2029 | 2030 | 2031 | 2032 | 2035 | 2040 |
|---|---|---|---|---|---|---|---|
| −0,6 | +0,6 | +0,2 | +0,6 | **−1,0** | +0,6 | +3,8 | +4,5 |

Avec les droits calculés sur les ventes de 2025 : +0,3 en 2031, +1,9 en 2032, +5,9 en 2040.

## 2. Impôt sur les sociétés

**La déduction immédiate.** Elle a été reconstruite de façon indépendante, sans lire le code des auteurs
(`4_verif_deduction.py`). Hypothèses :

- d0 = 0,1161 ;
- équipements : moyenne du linéaire sur 7 ans et du dégressif à coefficient 2,25 ;
- logiciels amortis sur 1/6, 1/3, 1/3, 1/6 ;
- part déduite : 25 % en 2028, puis 50 % ;
- s = 75 %.

| Année | 2029 | 2030 | 2031 | 2032 | 2033 | 2035 | 2040 |
|---|---|---|---|---|---|---|---|
| Coût (Md€) | 3,38 | 6,00 | 7,00 | 5,03 | 3,29 | 1,42 | 0,74 |

On retrouve le modèle des auteurs, à 0,1 Md€ près en 2035. La logique est saine. Deux paramètres restent fragiles :

- **s = 75 %** (part de l'investissement réalisée par des entreprises imposables). À 100 %, le pic de 2031 passe à
  9,3 Md€.
- **Les 2,8 Md€ du taux réduit.** C'est un chiffre oral du rapporteur général de l'Assemblée nationale (compte rendu
  n° 21 du 18/10/2024), porté en 2025 à 2,9 Md€.

**Erreurs de Sorbon-v4 :**

- taux réduit à 2,0 Md€ (« prudent, 2/3 »), une règle qui n'a pas été décidée ;
- déficits imputés à 32 Md€ au lieu de 35 (DGFiP Statistiques n° 51 : « près de 35 Md€ ») ;
- coquille dans la formule des crédits culture : « /1,032 » au lieu de 1,03².

**Bloc IS retenu**

| Année | 2029 | 2030 | 2031 | 2032 | 2035 | 2040 |
|---|---|---|---|---|---|---|
| Md€ | −1,7 | −2,7 | −4,0 | −2,4 | +0,8 | +1,3 |

## 3. PFU à 30 %

Tout se refait.

| Contrôle | Calcul | Résultat |
|---|---|---|
| Coût sans réaction | 0,014 × 81,99 | 1,15 Md€ |
| Variante à 25 %, statique | | 5,25 Md€ |
| Variante à 25 %, réaction | ΔB = 0,77 × 82 × 0,0933 | 5,89 Md€ |
| Variante à 25 %, coût net | | 3,78 Md€, surcoût 2,6 |

L'élasticité de 0,77 vient de Lefebvre, Lehmann et Sicsic (TEPP WP 2023-5), avec des extrêmes à 0,22 et 0,96.
Correction acceptée : les 1,2 Md€ sont une prévision de la CCSS (« 2026 (p) »).

## 4. Impôt sur le revenu

Voir `2_rapport_ir.md`. En bref :

**Ce qui va.** Le code se reproduit à l'identique : 438 / 64 / 22 populations, barème 1,706 / 15,706 / … / 48.

**Ce n'est pas une source indépendante.** Le code repart des mêmes masses par tranche que nous.

**Ses erreurs :**

- Le calage de l'IR actuel est fait sur une grandeur non comparable. Il omet les heures supplémentaires exonérées,
  les frais réels, les demi-parts et les salaires étrangers.
- La revalorisation de 2025 n'est pas documentée et est trop faible (−12,6 Md€ d'assiette).
- La fourchette 227,5-231,3 est trompeuse : les 22 populations retenues ont toutes la même structure.
- Les contrôles de l'IR net et de la CRDS sont tautologiques.

**Ses apports.** Notre barème du 17/12, appliqué à ses populations, rapporte 216 à 225 Md€ pour une cible de 230,8.
Notre retrait complet de l'écart inexpliqué (10 Md€) est donc probablement trop optimiste. D'où vient l'écart entre
0,66 et 1,71 % :

| Cause | Points |
|---|---|
| Écart inexpliqué | 0,52 |
| Salaires étrangers | 0,27 |
| Revalorisation | 0,28 |

**À vérifier :**

- l'alignement de la CSG des pensions : 11,3 Md€ brut selon le Sénat, 7,5 chez nous ;
- le crédit étranger de 1,9 Md€ compté dans la cible des deux côtés, peut-être un double compte (−0,15 point).

## 5. Sources

Voir `3_rapport_sources.md`. Aucun chiffre vérifié n'est faux :

- IPP n° 129 ;
- Sénat n° 901, p. 176 ;
- CPO, rapport particulier n° 2 ;
- Cour des comptes, déc. 2025, p. 62 ;
- CCSS octobre 2026 ;
- DGFiP n° 51 et n° 53 ;
- Voies et moyens PLF 2027 ;
- Best-Kleven, Bérard-Trannoy, Banzhaf-Lavery, Büttner.

Deux précisions :

- les 4,8 Md€ bruts de l'IPP sont déduits (4,2 + 0,6), pas écrits ;
- Büttner (2023) porte sur la péréquation et le zonage, pas sur une taxe foncière sur le sol.

## 6. Fiches de calcul

`fiches.pdf` : une page par réforme et une page de total. Chacune donne les équations en symboles, la légende de
chaque terme, une application chiffrée et ce qui peut faire bouger le chiffre. La fiche foncière suit le scénario de
Sorbon-v4 avec la base des droits décidée (moyenne 2016-2025). La fiche IR garde le barème du 17/12 et signale
l'estimation centrale vers 1,3 %.
