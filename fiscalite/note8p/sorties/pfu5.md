# PFU à assiette large : taux à recettes constantes (pfu5_assiette_large.py)

| Ligne | Assiette nouvelle | Recette au taux actuel | Statut | Calcul |
|---|---:|---:|---|---|
| Revenus déjà au PFU | 81,99 | — | D/H | 79,6 × 1,03 |
| Livrets A, bleu, LDDS et jeune : intérêts au PFU (impôt et prélèvements sociaux) | 10,39 | 3,26 | D×H | (440 + 165) Md€ × 1,7 % = 10,29, livret jeune ajouté (+1,0 %) ; taxés à 31,4 % |
| Assurance-vie : fin du taux de 7,5 % et de l'abattement après huit ans | 8,01 | 0,57 | D | coût VM 0,57 ; calcul direct entre 0,37 et 0,89 ; les contrats de moins de huit ans (déjà au PFU) entrent dans l'assiette, sans recette nouvelle |
| Épargne salariale : revenus et gains des plans (PEE, PERCO) | 6,32 | 0,81 | D/H | PS déjà payés ; l'entrée (intéressement, participation) est comptée dans la réforme de l'IR ; assiette = coût / 12,8 % [H] |
| Plans d'épargne populaire | 0,95 | 0,12 | D/H | fermés depuis 2003 ; PS déjà payés ; assiette = coût / 12,8 % [H] |
| Autres régimes : FCPR, contrats d'avant 2014, impatriés, abattements sur plus-values de titres | 1,29 | 0,17 | D/H | coûts de l'ordre de la dizaine de M€ ; assiette = coût / 12,8 % [H] |
| Épargne logement d'avant 2018 | 0,00 | 0,00 | H | coût 2027 : 0,158 ; s'éteint de lui-même (PEL de plus de douze ans imposés) ; CEL non compté |
| Livret d'épargne populaire (si supprimé) | 2,10 | 0,66 | D×H | 83,8 Md€ × 2,5 % |

| Cas | Assiette | Recette rendue | Baisse (points) | PFU | dont impôt |
|---|---:|---:|---:|---:|---:|
| lep_garde | 108,95 | 4,93 | 4,53 | 26,87 | 8,27 |
| lep_supprime | 111,05 | 5,59 | 5,03 | 26,37 | 7,77 |
| sans_livrets | 98,56 | 1,67 | 1,69 | 29,71 | 11,11 |
| livret_A_1,5 % | 107,73 | 4,55 | 4,22 | 27,18 | 8,58 |
| livret_A_2,5 % | 113,84 | 6,47 | 5,68 | 25,72 | 7,12 |
| livret_A_3 % | 116,90 | 7,43 | 6,35 | 25,05 | 6,45 |
| épargne salariale, PEP, autres : assiette = coût / 30 % | 104,04 | 4,93 | 4,74 | 26,66 | 8,06 |

Partage (LEP gardé) : État -1,93 Md€, sécurité sociale +1,93 Md€.
Taux retenu 30,0 % (livrets hors de l'assiette) : marge 0,29 Md€ par an à partir de 2032.
Variante, livrets dans l'assiette (LEP gardé) : à 28,0 %, marge 1,23 Md€ ; à 30,0 %, marge 3,41 Md€.
PFU par année : 2027 31,4 ; 2028 31,1 ; 2029 30,8 ; 2030 30,6 ; 2031 30,3 ; 2032 30,0
Avantage du PEA (points d'impôt évités) : 12,8 → 11,4.
Bénéfice distribué, total prélevé : 48,5 → 47,5 %.
