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
