# Dossier d'audit des chiffrages (18/12/2026)

Ce dossier accompagne la note « Taxer mieux plutôt que davantage ». Elle propose quatre réformes fiscales françaises,
chiffrées par l'auteur :

1. un nouvel impôt sur le revenu ;
2. une réforme de la fiscalité foncière ;
3. une réforme de l'impôt sur les sociétés ;
4. un prélèvement forfaitaire unique ramené à 30 %.

Conventions de chiffrage :

- montants en Md€ de 2025 ;
- années d'encaissement ;
- toutes les réformes démarrent en 2028 ;
- « à terme » désigne 2040 ;
- les trois calendriers fonciers sont prolongés jusqu'en 2050.

Ce dossier remplace celui du 16/12. Depuis, le scénario foncier a changé :

| | Ancien scénario | Nouveau scénario |
|---|---|---|
| Taxe nationale sur le sol | calibrée pour rapporter 15 Md€ | 0,5 % de la valeur vénale du sol |
| Droits de mutation immobiliers | divisés par deux | supprimés |
| Calendriers | un seul | trois calendriers de déploiement |

## Par où commencer

Pour la réponse à Sorbon-v4, lire d'abord `7_audit_sorbon_v4/1_AUDIT_V4.md`, puis `1_documents/fiches.pdf`.

1. Lire `1_documents/note.pdf`, la note telle qu'elle est aujourd'hui (18 pages).
2. Lire `2_dossier_de_calcul/6_scenario_16_decembre.md`. C'est le dossier de calcul du nouveau scénario : formule de la
   taxe sur le sol, sensibilité, capitalisation progressive, dévalorisation des logements, tables annuelles 2027-2050 des
   trois calendriers, version cohérente de la déduction à 100 %, PFU à 25 %, cas-types.
3. Pour l'impôt sur le revenu et l'impôt sur les sociétés, lire `1_ir_csg.md` et `3_is.md`. `CALCULS_COMPLETS.md`
   réunit les sept fichiers en un seul bloc.
4. Lire `1_documents/POUR_CORENTIN.md`. On y trouve la méthode de vérification impôt par impôt, les conventions, les
   effets d'assiette non chiffrés (dans les deux sens) et les chiffres dont l'origine n'a pas été retrouvée.
5. Pour remonter un chiffre à sa source, utiliser les dossiers 3 à 5.

## Contenu

| Dossier | Fichiers | Ce qu'on y trouve |
|---|---|---|
| 1_documents | `note.pdf`, `annexe_technique.pdf` | La note et son annexe technique (20 p. ; annexe C foncière à jour) |
| 1_documents | `fiches.pdf` | Une page par réforme : équations, sens de chaque terme, application chiffrée (scénario foncier de Sorbon-v4) |
| 1_documents | `document_travail.pdf` | Document de travail : décisions, variantes, points ouverts |
| 1_documents | `POUR_CORENTIN.md` | Méthode, conventions, effets non chiffrés, chiffres sans source |
| 1_documents | `CADRE.md` | Règles que les auteurs se sont fixées : prudence, neutralité annuelle |
| 2_dossier_de_calcul | `6_scenario_16_decembre.md` | **Le nouveau scénario, en premier** |
| 2_dossier_de_calcul | `1_ir_csg.md`, `3_is.md` | Impôt sur le revenu, impôt sur les sociétés (valables) |
| 2_dossier_de_calcul | `2_foncier.md`, `4_pfu_bouclage.md` | Ancien scénario foncier et ancien bouclage : utiles pour les données et la taxe communale, remplacés pour le reste |
| 2_dossier_de_calcul | `5_chiffres_sans_source.md` | Inventaire des chiffres d'origine inconnue ou non revérifiée |
| 2_dossier_de_calcul | `CALCULS_COMPLETS.md` | Les fichiers 0, 6, 1 à 5 réunis en un seul |
| 3_resultats | `parametres.json` | Paramètres du scénario central (clé `foncier`) |
| 3_resultats | `bouclage4.json` / `.txt` | Solde de l'ensemble, année par année : scénario central 2027-2040 ; calendriers A, B, C 2027-2050 |
| 3_resultats | `foncier3.json`, `foncier6.json` / `.md`, `foncier4.json` | Foncier : trajectoires, cas-types, sensibilité, calendriers, capitalisation |
| 3_resultats | `is3.json`, `is5.json` / `.md`, `is6.json` / `.md` | IS : taux effectifs, déduction de 50 et 100 %, version cohérente |
| 3_resultats | `ircsg4.json`, `pfu_options.json`, `pal.json`, `tableaux_v7.json` | IR, PFU, déficits, tableaux de la note |
| 4_programmes | `*.py` | Programmes qui produisent les chiffres |
| 5_donnees | `terrains_secteurs_2025.csv` | Valeur du sol par secteur (Insee, comptes de patrimoine, fin 2025) |
| 6_recherches | `recherche_australie.md`, `recherche_bade_wurtemberg.md` | Recherches documentaires, avec le niveau de fiabilité de chaque fait |
| 7_audit_sorbon_v4 | `1_AUDIT_V4.md`, `2_rapport_ir.md`, `3_rapport_sources.md`, `4_verif_deduction.py` | Audit de Sorbon-v4 : verdict, contre-calcul IR, vérification des sources, reconstruction indépendante de la déduction |

## Décisions des auteurs

Ce sont des choix assumés, pas des erreurs. On peut en discuter les conséquences, mais il ne faut pas les signaler
comme des fautes de chiffrage.

| Sujet | Décision |
|---|---|
| Taxe sur le sol | 0,5 % de la valeur du sol ; droits de mutation immobiliers supprimés en totalité |
| Calendrier | Le calendrier rapide A (2028-2030) est une **convention de chiffrage**. Une transition sur 10 ou 20 ans est présentée comme possiblement préférable |
| PFU | 30 % en scénario central ; 25 % seulement en variante |
| Référence | droit actuel inchangé ; la CRDS est comptée comme maintenue après 2033 |
| Recettes supplémentaires | aucune réaffectation : elles servent de marge de sécurité |
| Mécanismes | aucun mécanisme compensatoire, aucune franchise ni exonération en plus de celles décrites |
| Effets de comportement | non chiffrés, sauf s'ils sont observés. Le PFU à 30 % coûte 1,2 Md€, rendement prévu de la hausse de 2026 (CCSS, octobre 2026) |
| Écart inexpliqué de l'IR (10,1 Md€) | traité comme une erreur du modèle et gardé dans la recette à tenir (décision du 18/12, qui annule le retrait du 17/12) : premier taux 1,29 % |
| Niches supprimées le 18/12 | dans le barème : titres-restaurant, transport, chèques-vacances, apprentis ; dans le solde : cotisations salariales des heures supplémentaires (+1,88), tiers restant du CIR dès 2032 (+2,08), niches outre-mer de l'IS (+0,65), livrets (+1,13) et assurance-vie (+0,58) au PFU. Micro-régimes et LMNP : non chiffrés faute de coût officiel |

## Pièges connus (à ne pas signaler comme des découvertes)

**Sur les documents**

- `2_foncier.md`, `4_pfu_bouclage.md` et une partie de `5_chiffres_sans_source.md` décrivent l'ancien scénario foncier.
  Dans `5_chiffres_sans_source.md`, les effets liés aux droits de mutation doublent avec la suppression totale, et ceux
  de la déductibilité sont multipliés par 1,9.
- Ordre de priorité en cas de désaccord : `note.pdf`, puis `6_scenario_16_decembre.md`, puis `bouclage4.json`, puis les
  programmes.
- Dans l'annexe technique, hors annexe C, certaines formulations de calendrier sont anciennes (« premier palier
  2029 »). La note et `bouclage4.json` font foi.

**Sur le bouclage et l'IS**

- Une colonne de `bouclage4.json` est imprimée mais **hors solde** : `reserve_plus_values`. Le tiers restant du CIR
  (`cir_tiers_restant`) est dans le solde depuis le 18/12.
- Après 2040, l'IS, l'IR et le PFU sont figés à leur valeur de 2040 ; seul le foncier continue sa trajectoire.
- `is3.json` et `is4` chiffrent aussi la suppression du crédit d'impôt recherche et d'autres niches. Elles ne sont pas
  dans le solde par ce canal : comptent la fin du taux réduit, les crédits culture, la déduction immédiate, la
  revalorisation des déficits et, ajoutés dans `bouclage4.py` le 18/12, le tiers restant du CIR et les niches outre-mer. Les séries d'IS sont en euros courants ; `bouclage4.py` les ramène en euros de 2025.

**Sur le foncier**

- La recette annuelle des calendriers B et C applique une règle de trois : taux de l'année × assiette finale. C'est une
  borne basse, qui sous-estime la recette de 0,2 Md€ au plus si le marché anticipe, et d'environ 1 Md€ s'il est myope
  (§ 6.5).
- Annexe C, cas (c) : la suppression des droits y est actualisée à r, alors que la note l'actualise à r + t. L'annexe
  donne donc −1,7 % au lieu de −2,4 %, et le dit.
- Tableau 1 de la note : la colonne « Recettes 2025 » donne les droits de mutation de l'Insee (17,7). Le solde est
  calculé sur le taux permanent (16,1). La note du tableau l'explique.

**Sur le PFU et les données**

- `pfu_options.json` : les étiquettes « bas » et « haut » sont inversées.
- Les données individuelles de la DGFiP ne sont pas accessibles. Le modèle d'impôt sur le revenu repose sur 25 tranches
  de revenu publiées, représentées par des foyers types.

## Consigne à donner au relecteur

> Tu es un économiste spécialiste de la fiscalité française. Audite le chiffrage de ces quatre réformes en cherchant
> les erreurs qui comptent : mauvaise assiette, mauvaise année, double compte, effet oublié de plus de 0,5 Md€, règle
> de droit mal décrite, calcul qui ne se refait pas à partir des chiffres donnés.
>
> Lis d'abord `LISEZMOI.md` (décisions des auteurs et pièges déjà connus), puis `note.pdf`, puis
> `6_scenario_16_decembre.md`.
>
> Pour le foncier, refais à la main :
> - la recette T = S·r·t/(r+t) ;
> - le net de 2032 et de 2040 ;
> - la sensibilité ;
> - la récurrence de la capitalisation progressive ;
> - les soldes des calendriers A, B et C, avec le déficit annuel maximal et le besoin de financement cumulé maximal.
>
> Vérifie aussi que l'assiette du sol (6 656 Md€) a le bon champ, et que le coût des droits de mutation (16,15 Md€)
> est le bon point de départ.
>
> Pour l'impôt sur les sociétés, vérifie la version cohérente de la déduction à 100 % et ses taux effectifs. Pour le
> PFU, vérifie la variante à 25 %. Pour l'impôt sur le revenu, refais le calage du barème à recette constante.
>
> Dans les chiffres listés comme sans source (`5_chiffres_sans_source.md`, `POUR_CORENTIN.md` § 4), donne une source
> si tu en connais une. Ignore les écarts d'arrondi et les questions de rédaction.
>
> Pour chaque erreur, indique où elle se trouve, pourquoi c'est une erreur, combien elle déplace le solde de 2032 et
> celui de 2040, et la correction la plus simple. Dis explicitement ce que tu n'as pas pu vérifier. Ne confirme pas un
> chiffre que tu n'as pas refait.
