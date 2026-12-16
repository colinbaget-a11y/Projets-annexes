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
