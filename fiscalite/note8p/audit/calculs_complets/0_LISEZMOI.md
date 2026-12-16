# Dossier de calcul complet : « Taxer mieux plutôt que davantage » (Robert de Sorbon), partie fiscale

> **Avertissement (16 décembre 2026).** Ce fichier décrit le chiffrage du commit `a1bd33b`, c'est-à-dire l'ancien scénario foncier : taxe nationale calibrée sur 15 Md€ et droits de mutation divisés par deux. Le scénario central est désormais une taxe de 0,5 % de la valeur du sol (28,5 Md€ après capitalisation) avec suppression intégrale des droits, chiffrée selon trois calendriers. Les calculs à jour sont dans `note8p/calculs/foncier6_calendriers.py` (`sorties/foncier6.json`), `foncier3_calculs.py` et `bouclage4.py`. Le résumé, les conventions et la façon de transposer les effets de ce fichier sont dans `note8p/POUR_CORENTIN.md`. Les parties IR-CSG, IS et PFU restent valables, sauf le solde d'ensemble (+4,7 en 2032 et +8,9 à terme au lieu de +0,2 et +4,8).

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
  foncier B_E15 (taxe nationale sur le sol 15 Md€, DMTO −50 %, avec déductibilité) ; IS avec déduction immédiate 50 % ;
  PFU 30 %.

## Fichiers
| fichier | contenu |
|---|---|
| `1_ir_csg.md` | fusion IR-CSG-CRDS : base IRCOM, foyers, cible 237,665, calage du barème, cascade, variantes ircsg8 |
| `2_foncier.md` | DMTO, assiette sol/bâti, taux national, trajectoire B_E15, variantes −50 à −100 %, taxe communale |
| `3_is.md` | taux réduit, crédits culture, déduction immédiate 50/100 %, déficits, passage is3 → is4 → is5 |
| `4_pfu_bouclage.md` | PFU 30 %, formule et table annuelle complète du bouclage 2027-2040, ordre d'exécution (généré par `generer_4_pfu_bouclage.py`) |
| `CALCULS_COMPLETS.md` | concaténation des cinq fichiers, à donner d'un bloc |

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
