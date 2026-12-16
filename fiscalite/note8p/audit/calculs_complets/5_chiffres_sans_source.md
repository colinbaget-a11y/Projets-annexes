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
