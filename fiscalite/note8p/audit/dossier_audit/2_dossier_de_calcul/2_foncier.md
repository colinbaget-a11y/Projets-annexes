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
