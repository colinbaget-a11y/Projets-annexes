# Vérifications du bloc « fusion IR-CSG-CRDS » demandées par le relecteur externe (17/12/2026)

Méthode : lecture du code et des sorties ; recalculs sur une **copie hors dépôt** de `ir_csg/`, `synthese/`, `donnees/`,
`note8p/calculs|sorties` (import de `ircsg4_modele`, puis bissections en mémoire). Aucun fichier existant du dépôt n'a été
modifié. Contrôle de la copie : recette 237,66478 = `ircsg4.json:final/recette_modele` ; `ircsg4_cas.py` relancé dans la
copie redonne à l'identique `sorties/tab_cas_types.tex` et toutes les clés de `ircsg4.json`.
Abréviations : `DC` = `note8p/audit/calculs_complets/1_ir_csg.md` ; `R6` = `note8p/sorties/ircsg6_rapprochement.md` ;
`A7` = `note8p/sorties/ircsg7_assiette.md` ; `J:` = clé de `note8p/sorties/ircsg4.json` ; « recalcul » = calcul fait pour
cette vérification. Md€.

## 1. Tableau de passage des assiettes

Base : revenus **2024** (IRCOM 2024 par tranche de RFR, totaux par case des 2042 des revenus 2024), portés en **2025** par
×1,023 (activité) et ×1,033 (remplacement) (`synthese/modele_purs.py:72`, DC §4.1). Colonne « net » = revenu après
cotisations, assiette du nouvel impôt (facteurs `ir_csg/bareme_v3.py:46-52`).

| Catégorie | Modèle 2024, imposable | Modèle 2025, net (assiette du nouvel impôt) | Source citée (revenus 2024) | Cases 2042 | Dans la fusion |
|---|---:|---:|---|---|---|
| Salaires | 828,45 (DC §1.3) | 917,0 (828,45 × 1,082 × 1,023, recalcul) | 823,9 = 1xJ 795,0 + heures sup. exonérées 21,8 + particuliers employeurs 7,1 (`ir_csg/ir_csg.py:110-119`) ; R6:9 | 1AJ-1DJ… | **oui** |
| Gérants et associés | 30,87 | 34,4 | 30,7 (`ir_csg.py:119` ; R6:10) | 1GB, 1HB | **oui** |
| Pensions, retraites, invalidité | 385,19 | 419,8 (× 1,055 × 1,033 ; DC §4.3 : 419,79) | 383,9 = 1xS 374,4 + invalidité 9,5, sur 391,5 (`ir_csg.py:120-122`) ; DGFiP catégoriel 400,79 (`donnees/dgfip_revenus_categoriels_2024.csv:5`) | 1AS…, 1AZ… | **oui** |
| Chômage, préretraites (« autres revenus imposables ») | 37,20 | 38,4 | 37,0 (`ir_csg.py:119` ; R6:11) ; DGFiP catégoriel « remplacement » 37,05 (csv:3) | 1AP… | **oui** |
| Autres remplacements (indemnités journalières, invalidité hors pensions) | non isolés | — | CSG CCSS 2025 : 2,3 (R6:84) | — | **non modélisés** (IJ imposables : dans les salaires) |
| Indépendants BA / BIC / BNC, nets | 6,68 / 26,36 / 52,60 = 85,65 (`ir_csg.py:205-206`) | 92,9 (× 1,06 × 1,023) | DGFiP Statistiques n° 53, tableau 1 (calés) ; R6:15 | 5xx | **oui** (BIC et BNC non professionnels compris : 12,1 + 5,8, R6 §1) |
| Revenus fonciers, nets | 28,26 (`ir_csg.py:206`) | 30,6 | id. ; cases 4BA 34,95, 4BE 8,48 brut (`donnees/ir_2042_cases_revenus2024.csv`) | 4BA, 4BE | **oui** (CSG 9,2 % et CRDS fusionnées ; prélèvement de solidarité 7,5 % supposé maintenu, R6:95) |
| Dividendes, intérêts, assurance-vie (RCM) | 70,50 (`ir_csg.py:158`) | non vieilli | DGFiP catégoriel 70,4992 (csv:22) ; n° 53 : 69,93 (2024), 60,93 (2025) (`pfu/calculs_pfu.py:66`) | 2DC, 2TR, 2TS, 2CH, 2DH… | **non**, option 2OP comprise (§2) |
| Plus-values mobilières | 26,72 (`ir_csg.py:158`) | non vieilli | DGFiP catégoriel 26,7246 (csv:26) | 3VG, 3UA… | **non** |
| Plus-values professionnelles à long terme ; immobilières | 0,95 ; 1,67 | non vieilli | csv:24 ; case 3VZ 1,674 | 3VZ | **non** |
| Salaires de source étrangère | 33,0 retirés (`ir_csg.py:119`) | — | 1AF-1DF 19,7 + 1AG-1DG 13,3 (A7:83-84) | 1AF, 1AG | **non** (dont 13,3 imposables au barème en France : exclus à tort, A7:84) |
| Autres pensions (étrangères, alimentaires, rentes) | exclues | — | 17,0 (R6:14) ; le code retire 391,5 − 383,9 = 7,6 de l'IRCOM | — | **non** |
| Revenus exonérés hors déclaration (épargne salariale, IJ ALD, impatriés) | absents | — | coût VM 2025 : 3,28 retenus (DC §9.2) | — | hors assiette ; recette supposée acquise (−3,28 dans la recette à tenir) |
| **Total fusionné** | 1 395,6 (somme) | **1 533,2** = actifs 1 113,37 + retraités 419,79 (DC §4.3) | RFR IRCOM 1 375,1 | | |

Les 99,84 de revenus « hors barème » ne servent plus à définir l'assiette fusionnée (bénéfices et loyers sont calés sur
113,905 depuis le 16/12, `ir_csg.py:198-216`) : ils ne servent qu'à répartir par tranche l'IR hors barème (10,25) et la CEHR.

## 2. Revenus du capital mobilier au barème sur option (2OP) ; les 99,84 Md€

**Réponse.** Le modèle exclut **tous** les revenus du capital mobilier et toutes les plus-values, option pour le barème
comprise (`ir_csg.py:152-159` ; A7:91 ; `note8p/calculs/ircsg_annexe.py:31`). Mais l'impôt retiré de la recette à remplacer
n'est que l'impôt **hors barème** mesuré par la DGFiP (10,25 en 2024, 8,43 en 2025 ; `ir_csg.py:150,242`). Donc :
l'IR au barème payé par les optants sur leurs revenus financiers **reste dans les 226,8 à remplacer**, alors que leur
revenu n'est pas dans l'assiette. 2 540 106 foyers ont coché 2OP (case 2OP du fichier des 2042) ; ni le montant ni l'impôt
ne sont publiés (A7:91). Indice (recalcul) : la case 3UA « plus-value avant abattement », qui n'existe que sous option,
porte 4,73 Md€ (abattements 3SG 0,77 + 3SL 2,41). Aucune règle n'est écrite pour l'option après réforme.

**Origine des 99,84** (revenus 2024, `ir_csg.py:158-159`) : 70,50 (RCM, csv:22) + 26,72 (plus-values mobilières, csv:26)
+ 0,95 (plus-values professionnelles à long terme, csv:24) + 1,67 (plus-values immobilières, case 3VZ).

**Passage aux 79,6 de l'assiette PFU** (`pfu/calculs_pfu.py:56` ; `pfu/sorties/calculs_pfu.txt:14`), cases 2042 de 2024, recalcul :

| Poste | Md€ |
|---|---:|
| Assiette PFU = 2DC 50,14 + 2TR 10,43 + 2TS 1,35 + 3VG 18,78 + 3AN 0,37 − 3VH 1,44 | **79,61** |
| + assurance-vie (2CH 1,95 ; 2DH 4,27 ; 2ZZ 0,91 ; 2UU 0,51) | 7,64 |
| + autres RCM (2EE 0,56 ; 2TZ 0,22 ; 2FU 0,17 ; 2GO 0,03 ; 2TT 0,02) − frais 2CA 0,09 | 0,91 |
| (écart résiduel sur les RCM : 70,50 − 70,46) | 0,04 |
| + plus-values avant abattement 3UA | 4,73 |
| + moins-values 3VH (si la ligne DGFiP est brute des pertes : non vérifié) | 1,44 |
| + gains à taux spéciaux (3TJ, 3VI, 3SJ, 3SK, 3VD, 3VT) | 0,41 |
| **+ plus-values mobilières non réconciliées** (26,72 − 24,29 ; 3,9 si la ligne DGFiP est nette des pertes) | **2,43** |
| + plus-values professionnelles à long terme 0,95 ; immobilières 1,67 | 2,62 |
| = revenus hors barème du modèle | **99,84** |

**Chiffres DGFiP 2025 du relecteur (61 et 17).** Ils sont dans le dépôt : n° 53, RCM 69,932 (2024) → **60,933** (2025) ;
revenus divers, dont plus-values, 23,704 → **17,457** (`pfu/calculs_pfu.py:66-67`). Total 93,64 (2024) → 78,39 (2025), −16 %.
Le PFU les utilise (assiette 2025 : 67,0, `calculs_pfu.txt:16`). Le bloc IR-CSG, lui, garde 99,84 **en revenus 2024, non vieillis**.

**Non réconcilié.** (a) 99,84 contre 93,64 sur la même année 2024 : écart 6,20 = 0,57 (RCM, deux publications) + 5,64
(29,34 de plus-values du modèle contre 23,70 de « revenus divers » : définition de cette ligne non lue). (b) 2,4 à 3,9 de
plus-values mobilières sans case identifiée. (c) Montant et impôt des revenus sous 2OP. (d) Contrôle indirect : 12,8 % ×
79,6 = 10,19 pour 10,25 d'impôt hors barème mesuré en 2024 ; cela ne prouve pas que l'option pèse peu, car l'impôt hors
barème contient d'autres taux proportionnels.

## 3. Raccordement CSG-CRDS : 144,8 contre 147,1

**144,8 = 137,0715 (CSG) + 7,6807 (CRDS) = 144,752**, périmètre du modèle, **niveau 2025** (`annexe_ircsg.tex:24` ; R6:88-89,93 ;
DC §4.4 et §7.3 ; `synthese/modele_purs.py:201-230`). Ce n'est pas un chiffre des comptes : c'est la CSG-CRDS reconstruite
sur les revenus des déclarations 2024, vieillie d'un an.

| Composante | 2024 | Facteur | 2025 | Référence officielle citée (CCSS oct. 2026, 2025) |
|---|---:|---:|---:|---:|
| CSG activité (9,2 % × [1,20 × salaires + 1,35 × gérants + 1,15 × bénéfices **et loyers**]) | 107,346 | 1,023 | 109,815 | 110,670 (R6:81) |
| CSG pensions (cible 25,4 ; modèle 25,82, bissection sur un escalier, DC §1.3) | 25,825 | 1,033 | 26,677 | retraites 25,4 (R6:82) |
| CSG chômage | 0,561 | 1,033 | 0,580 | 0,56 (R6:83) |
| Autres remplacements | — | | — | 2,3 (R6:84) |
| **CSG** | 133,732 | | **137,071** | activité + remplacement 138,929 |
| **CRDS** | 7,515 | 1,02205 | **7,681** | totale 9,27 (Insee) ; « 8,1 activité + remplacement » du relecteur : absent de nos sources |
| **Total CSG + CRDS** | 141,247 | | **144,752** | relecteur : 147,1 |

**Écart avec 147,1 : 2,35** = CSG 1,86 (138,93 − 137,07 ; ligne « revenus absents des déclarations » de
`audit/audit_chiffrages.tex:139`) + CRDS 0,42 (8,1 − 7,68) + arrondis 0,07. **À périmètre égal l'écart est plus grand** : les
144,75 contiennent la CSG-CRDS des loyers, que les 147,1 excluent : 3,2 (recalcul : 9,7 % × 1,15 × 28,259 × 1,023, revenus
fonciers seuls) à 3,5 (`audit_chiffrages.tex` « ligne mal étiquetée », meublés compris). Écart vrai : **environ 5,6 à 5,9**.
Décomposition lisible dans R6:77-85 : il manque « autres revenus d'activité » 4,2 et « autres remplacements » 2,3, en partie
compensés par un excès sur les pensions (+1,3) ; explication avancée, **non vérifiée poste par poste** (R6:91) : assiettes de
CSG absentes de la déclaration (épargne salariale, prévoyance patronale, indemnités journalières, préretraites). Les
salaires de source étrangère ne jouent pas (pas de CSG française, A7:85). L'année est la même (2025). Convention : ces
assiettes paient après la réforme ce qu'elles paient aujourd'hui (R6:91).

**Lien avec le tableau 1** (`tableaux/tab1.tex` ; DC §15) : 94,31 + 156,583 + 9,27 = 260,163 (Insee 2025) ; remplacés
226,844 = IR au barème net 82,092 + CSG 137,071 + CRDS 7,681 ; maintenus 33,319 = IR 12,218 (hors barème 8,43, CEHR 1,39,
CDHR 0,62, autres 0,10, calendrier 1,67) + CSG 19,512 (capital 17,59, écart Insee/CCSS 0,06, hors déclarations 1,86) +
CRDS 1,589. Le total 226,8 ne dépend pas de l'étiquetage ; la ventilation « capital » / « hors déclarations » des 33,3 est
fausse d'environ 3,5 (loyers).

## 4. Écart inexpliqué (UNEX = 7,517) et sensibilité

**Calcul** (`ircsg4_modele.py:98-204` ; DC §9) : droit 2025 simulé sans aucune niche sur les foyers du modèle (SIMF 258,446)
− charge observée (226,844) = résidu 31,602 ; on en retire frais réels au-delà du forfait 2,525, niches supprimées 16,826,
avantages gardés 1,027, non supprimables ou en extinction 3,706 ; reste **7,517** (`J:decomposition_residu/ecart_inexplique/Md`),
soit IR 6,990 + CSG-CRDS 0,527 (DC §7.3) ; 5,76 au dernier dixième. Il baisse d'autant quand une niche est mal recensée,
et il absorbe l'impôt des optants 2OP (§2).

**Rôle** (`ircsg4_modele.py:231-234, 263-264` ; `J:recette_a_tenir`) : recette à tenir = 228,468 + 3,706 + **max(UNEX, 0) = 7,517**
− 3,283 + 1,257 = **237,665**. L'écart est donc traité comme une erreur du modèle commune au droit actuel et au nouvel
impôt : le barème doit le « rendre ».

**Sensibilité, recalage exact en mémoire** (même bissection que `ircsg4_modele.py:399-407`, poids 1/1/1/1/0,5/0 ; pas une
règle de trois). Un point de ces taux vaut **13,12 Md€** (13,76 si les cinq premiers taux bougent d'autant ; 14,26 avec le
taux de 48 %).

| Recette à tenir | Déplacement | Taux à 0 / 1 / 1,5 / 2 / 3,5 Smic (%) | Taux maximal |
|---|---:|---|---:|
| 237,665 (central) | 0 | 1,42 / 15,42 / 22,42 / 28,69 / 36,31 | 48 |
| 233,906 (−3,759, moitié de l'écart) | **−0,29 point** (−0,14 à 3,5 Smic) | 1,13 / 15,13 / 22,13 / 28,40 / 36,16 | 48 |
| 230,147 (−7,517, tout l'écart) | **−0,57 point** (−0,29 à 3,5 Smic) | 0,85 / 14,85 / 21,85 / 28,11 / 36,02 | 48 |

Le taux marginal maximal ne bouge pas : il est fixé à 48 % par construction (poids nul). Si l'on répartissait sur tous
les taux, plafond compris : −0,26 / −0,53 point, soit 47,7 % / 47,5 % au sommet (7,517 / 14,26). Lecture inverse : si
l'écart correspond à des avantages réels que la réforme supprime, le barème publié prélève jusqu'à 7,5 Md€ de plus que le
droit actuel.

## 5. Frais professionnels (23,1) et pensions (15,3)

**23,1 = 20,572 + 2,525** (`J:cascade_categories/technique_frais` 23,097 ; `ircsg4_modele.py:538-550`).

| Élément | Md€ | Source |
|---|---:|---|
| Suppression de l'abattement de 10 % (salaires, gérants, chômage), sans rien à la place | **+23,96** | recalcul, à l'étape de la cascade |
| Forfait de 500 € (17,57 Md€ de déductions = 500 € × 35,14 M d'adultes, DC §8.3) | **−3,39** | recalcul, id. |
| = étape « forfait » de la cascade | +20,572 | `J:cascade_brute` (étape `forfait`) |
| Frais réels au-delà du forfait de 10 %, supprimés | +2,525 | `J:decomposition_residu/frais_reels_au_dela_du_forfait` |
| **Ligne du tableau 2** | **+23,1** | `tableaux/tab2.tex` |

- L'étape est mesurée au barème **actuel individualisé, CSG déjà non déductible** (ordre de la cascade). Mesurée seule sur
  le droit actuel (recalcul) : +17,90 − 2,59 = +15,31. Au nouveau barème, le forfait de 500 € coûte 3,65
  (`tableaux/tab6.tex`, ligne oui/non/non).
- Frais réels : 36,1 Md€ déclarés par 5,87 M de foyers (cases 1AK-1DK × 1,023, `ircsg4_frais.py:22-45`) ; le modèle simule
  35,9 ; leur avantage au-delà du forfait (2,525) est logé dans le résidu, puis supprimé. Pas de chiffre officiel : la
  déduction de 10 % est dans la norme (`sorties/verification_bilan_ir.md:27`).
- Défauts déjà relevés (DC §8.4, §20.2-3) : le libellé du JSON dit encore « Forfait de 10 % (frais réels gardés) » ; les
  500 € sont répartis comme une moyenne par foyer du point (541 à 925 €), pas par salarié.

**Pensions : 15,3 = 5,997 + 8,877 + 0,419** (`figure_bilan_v5.py:45`, constantes en dur ; `sorties/bilan_v5.json`).

| Étape | Cascade (`J:cascade_brute`) | dont IR / CSG (recalcul) | Tableau 2 | Coût officiel cité |
|---|---:|---|---:|---|
| Abattement de 10 % des pensions | 7,327 | IR 6,045 ; CSG induite 1,283 | 5,997 (= 7,327 − 1,33) | **5,322** (VM PLF 2026, n° 120401, `ircsg4_donnees.py:171`) ; IPP 5,0 ; relecteur 5,35 (PLF 2027) |
| Abattement des personnes âgées | 0,587 | IR 0,587 | 0,419 (VM) | 0,419 (`ircsg4_donnees.py:173`) |
| CSG des retraités alignée | 7,547 | CSG +8,522 ; IR −0,976 | 8,877 (= 7,547 + 1,33) | — |
| **Total** | **15,462** | | **15,293** | |

- « 7,9 » = abattement de 10 % + âge dans la cascade (7,327 + 0,587 = 7,915).
- L'IR simulé de l'abattement de 10 % (6,05) dépasse le coût officiel de **14 %** (5,322) ou 13 % (5,35 du relecteur).
  Le chiffre du relecteur ne change presque rien à l'écart.
- La constante 1,33 est légèrement périmée : le modèle actuel donne 1,28. Sans effet sur le total.
- L'ordre compte : CSG alignée d'abord 8,93, puis abattement 5,97, puis âge 0,56 (recalcul ; même total).
- Limite écrite dans l'annexe (`annexe_ircsg.tex:26`) : la CSG simulée des retraités (30,9) dépasse l'observée (≈ 28,5).

## 6. Cas-type au Smic et cas-types périmés

Barème actuel (`J:bareme/points`, `J:bareme/taux`) : revenu après cotisations 19 176,48 € ; forfait 500 € → 18 676,48 € ;
**impôt 1 538,67 €** (`J:cas_types_nets/smic/nouvel_impot`), **taux moyen 8,02 %** ; taux marginal 15,06 %. Sans forfait :
1 614,86 €, 8,42 %, marginal 15,42 %. Avec les valeurs arrondies de B.1, on retrouve 1 537 €. **Le relecteur a raison** :
le 8,4 % de B.10 est le barème sans forfait. Cause : la table `J:taux` (`ircsg4_modele.py:513-514`, `S[1](grid)/grid`)
n'applique pas le forfait, alors que les cas-types (`ircsg4_cas.py:33-41`) l'appliquent.

| Endroit | Écrit | Recalculé (barème et règles actuels) | Cause |
|---|---|---|---|
| B.10, taux moyen au Smic (`annexe_ircsg.tex:167` et `:169`) | 10,7 → 8,4 % | **8,0 %** | sans forfait |
| B.10, taux marginal au Smic (`:167`) | 15,3 % | 15,1 % (15,4 sans forfait) | sans forfait, grille à 19 000 € |
| B.10, 0,75 Smic (`:167`) | 11,7 % | 11,6 % (11,9 sans forfait) | grille à 14 000 € |
| B.10, 1,1 Smic (`:167`) | 16,6 % | 16,5 % (16,8 sans forfait) | grille |
| B.10, écart de taux moyen Smic–200 000 € (`:169`) | 28,3 points | 28,5 avec forfait (28,3 sans) | sans forfait |
| B.10, 5 Smic 39,7 % ; 400 000 € 42,3 % (`:167`, `:169`) | | 39,7 ; 42,3 (sans forfait ; écart < 0,1) | conforme |
| B.10, tableau de la progressivité (`:172-181`) et phrase « 5,6 Md€… 24 points coûteraient 9,5 » (`:169`) | financements 5,5 à 10,7 ; plafonds 167 700 à 3,0 M€ | financement −1,257 ; 24 points : plafond 826 944 €, 2,79 Md€ ; 23,5 : 2,94 M€, 3,86 (`J:final/pour_atteindre`) | ancien scénario à 5,5-7 Md€ (DC §20.7) |
| B.10, gain d'efficacité (`:165`) | 2,4 Md€ ; 208 000 ETP (86 000–431 000) | 2,385 ; 207 953 (85 799–431 030) (`J:efficacite/jeux`) | conforme |
| **Annexe A** (`annexe_technique.tex:91-92`) | 2,7 (1,2 à 5,9) ; 230 000 ETP (96 000 à 476 000) | 2,4 (1,0 à 5,2) ; 208 000 (86 000 à 431 000) | **périmé** (texte du 17/11, commit 216ecad) |
| B.8, Julie, 2 → 3 Smic (`annexe_ircsg.tex:155`) | 1 111 € gardés, 30,9 % | **1 108 €, 31,1 %** (`J:julie/progressions/2.0_3.0`) | périmé |
| B.8, 1,5 → 2 Smic (`:155`) | 599 €, 25,0 % | **597 €, 25,2 %** (`J:julie/progressions/1.5_2.0`) | périmé |
| B.8, Julie + 200 € (`:155`) | 176 € gardés, « 24 à 21 % » | 175,5 € ; 24,1 → **21,7 %** (`J:julie`) | arrondi (22) |
| B.8, 1,5 Smic marginal 23,8 → 22,2 % (`:155`) | 22,2 | 22,1 avec forfait (22,4 sans, au point exact) | grille à 28 500 € |
| B.8, tableau des cas-types (`sorties/tab_cas_types.tex`) | | identique à la relance | conforme, forfait compris |
| B.8, second conjoint 9,5 → 4,0 % (`:155` ; note) | | 9,53 → 3,98 (`J:second_conjoint`) | conforme |
| B.9, minimum vieillesse 739 / 347 / 802 → 589 / 914 / 1 162 € (`:159-161`) | | 738,7 / 347,3 / 801,6 / 914,4 / 1 161,8 | conforme |
| B.11, trajectoire (`:187`) | financement 1,43 à 5,87 ; actifs −14,4, retraités +9,3, total −5,9 ; « +0,19 point » | −1,045 par an ; −8,06 / +9,70 / total +1,045 ; −0,14 point (`J:annuel_final`) | périmé (DC §20.6) |
| Note, Julie (`note.tex:178`, `:180`) | 1 608 € ; 36 % ; 575 € ; garde 1 108 contre 1 035 | 1 608,5 ; 35,7 % ; 573,5 ; 1 108,1 / 1 034,9 | conforme |
| Note, Antoine (`note.tex:379`) | 47 100 € | **47 000** (46 999, sans forfait) ; 46 200 avec forfait | `sorties/pal.json` du 15/12 (47 061), barème d'avant le 16/12 |
| Note, Béatrice (`note.tex:380`) | 58 400 € | 58 400 (58 364, sans forfait) ; 57 700 avec forfait | pal.json 58 421 ; arrondi inchangé |
| Figures g1 et g2 (`ircsg4_figures.py:38-123`) | courbes de `J:taux` | barème actuel, **sans** le forfait de 500 € (dit « sans niche ni frais réels ») | à signaler en légende |
| Figure g14 (`figures_v6_trois_etats.py:45-58`) | | barème actuel, forfait compris | conforme |

Antoine et Béatrice : le texte ne dit pas s'ils sont salariés ; `pal_bareme.py` n'applique aucun forfait.

## 7. Niches : réalisés 2025 du relecteur et variante prudente

Les valeurs du relecteur (tome II des Voies et moyens, PLF 2027) **ne sont pas vérifiées par nous** (budget.gouv.fr
inaccessible ; l'annexe le dit, `annexe_ircsg.tex:30`). Le code utilise le PLF 2026 (`ircsg4_donnees.py:113-178`).

| Niche | Code | Relecteur | Écart |
|---|---:|---:|---:|
| Emploi à domicile | 7,029 | 6,88 | −0,149 |
| Garde d'enfants | 1,799 | 1,79 | −0,009 |
| Dons | 2,204 | 2,17 | −0,034 |
| Heures supplémentaires | 2,212 | 2,21 | −0,002 |
| **Total des niches supprimées** (`J:recette_niches_par_dispositif/total_Md`) | **20,109** | **19,915** | **−0,194** |
| Ligne du tableau 2 (hors Girardin 0,894) | 19,215 | **19,021 (19,0)** | −0,194 |

Effet sur le barème (recalage exact en mémoire, poids du calage final) : dans le code, ce que les niches n'expliquent
plus passe dans l'écart inexpliqué (7,52 → 7,71), donc dans la recette à tenir.

| Variante | Recette à tenir | Taux jusqu'à 2 Smic | à 3,5 Smic | Taux à 1 / 1,5 / 2 / 3,5 Smic (%) |
|---|---:|---:|---:|---|
| Valeurs du relecteur (−0,194) | 237,859 | **+0,015 point** | +0,007 | 15,44 / 22,44 / 28,70 / 36,31 |
| Variante prudente : fuite de 10 % sur l'emploi à domicile (0,70 = 10 % de 7,029 ; 0,69 avec 6,88) | 238,37 | **+0,05 point** (0,054 ; 0,052) | +0,03 | 15,47 / 22,47 / 28,74 / 36,33 |
| Les deux | 238,55 | +0,07 point | +0,03 | 15,49 / 22,49 / 28,75 / 36,34 |

Le taux de 48 % ne bouge pas. La ligne « baisse de tous les taux » du tableau 2 passerait de −95,1 à −94,9 (relecteur) ou
−94,4 (fuite). La répartition par foyer n'a pas été refaite (seuls les totaux changent le calage).

## 8. « 208 000 ou 230 000 équivalents temps plein »

| Où | Formulation | Statut |
|---|---|---|
| Annexe B.10, `annexe_ircsg.tex:165` | « 2,4 Md€ par an (1,0 à 5,2 selon les élasticités), dont 0,25 sur les heures et l'effort et 2,1 sur la participation ; environ 208 000 équivalents temps plein (86 000–431 000) » | à jour (`J:efficacite/jeux/central/etp_milliers` = 207,95) |
| Annexe A, tableau « Ce que l'on peut chiffrer », `annexe_technique.tex:91-92` | « 2,7 (1,2 à 5,9 selon les élasticités) [S] … offre de travail : environ 230 000 ETP (96 000 à 476 000), offre et non emploi effectif [S/H] ; annexe seulement » | **périmé** ; aucune sortie actuelle ne donne 230 |
| Note, `note.tex:196` | « gains d'efficacité de l'ordre de 2 milliards d'euros par an » ; note de bas de page « entre 1,0 et 5,2 milliards » ; **aucun chiffre d'emploi** | cohérent avec le JSON |

Les deux annexes se contredisent ; le bon chiffre est 208 000 (2,4 Md€). C'est une offre de travail, pas un emploi effectif.

## Ce qui reste non vérifié

1. Toutes les sources primaires : DGFiP n° 53 et tableau des revenus catégoriels, CCSS d'octobre 2026, Insee, Voies et
   moyens. Seule la cohérence code ↔ sorties ↔ textes est vérifiée.
2. Les chiffres du relecteur : réalisés 2025 des niches et coût de 5,35 de l'abattement des pensions (PLF 2027, tome II) ;
   CRDS « activité + remplacement » de 8,1 (aucune trace dans le dépôt, qui n'a que la CRDS totale, 9,27).
3. Montant des revenus financiers imposés au barème sur option et impôt correspondant (non publiés) ; règle applicable à
   l'option après la réforme (non écrite).
4. Plus-values mobilières : 2,4 à 3,9 Md€ entre la ligne DGFiP (26,72) et les cases 2042 ; contenu de la ligne « revenus
   divers » du n° 53 (23,70 en 2024, 17,46 en 2025) ; les 99,84 ne sont pas vieillis en 2025.
5. Écart de CSG-CRDS avec les comptes à périmètre égal (5,6 à 5,9) : attribué aux assiettes hors déclaration sans
   contrôle poste par poste ; part exacte de la CSG des loyers (3,2 à 3,5).
6. Nature de l'écart inexpliqué (erreur du modèle ou avantages réels) : indécidable sans données individuelles ; la
   sensibilité du §4 en donne la borne (0,57 point).
7. Décomposition brut / forfait des frais (§5) : dépend de l'ordre de la cascade ; modèle de frais calé sur deux nombres.
8. Variante prudente (§7) : calage seul ; ni redistribution par foyer, ni effet sur les cotisations sociales.
9. Figures g1 et g2 : non régénérées ici ; lu dans le code qu'elles tracent le barème sans forfait.
10. Bornes « entre 0,68 et 1,08 Smic », « 1,62 à 1,83 Smic », « 65 000 à 102 000 € » de B.10 : non recalculées.
