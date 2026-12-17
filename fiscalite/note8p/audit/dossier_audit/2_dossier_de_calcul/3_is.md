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

