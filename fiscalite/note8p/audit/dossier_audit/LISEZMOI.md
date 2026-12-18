# Dossier d'audit du chiffrage (version du 18/12/2026)

Ce dossier accompagne la note « Taxer mieux plutôt que davantage ». Elle propose quatre réformes fiscales françaises et
les chiffre :

1. un impôt unique sur les revenus, qui fusionne l'impôt sur le revenu, la CSG et la CRDS ;
2. une taxe nationale sur la valeur du sol, qui remplace les droits de mutation ;
3. pour l'impôt sur les sociétés, la déduction immédiate de la moitié des investissements, financée par la fin de niches ;
4. un prélèvement forfaitaire unique ramené à 30 %, étendu aux livrets et à l'assurance-vie.

Résultat annoncé : le nouvel impôt sur le revenu est à recette égale ; le reste dégage **+9,1 Md€ en 2032 et +13,2 Md€
par an à terme** (2040), gardés comme marge de sécurité.

La note est un chapitre d'un rapport plus large. La « partie III » de ce rapport, écrite par d'autres auteurs, n'est pas
dans ce dossier : elle compte de son côté 5,2 Md€ au titre du crédit d'impôt recherche (voir plus bas).

## Par où commencer

1. `1_documents/fiches.pdf` : **le chiffrage en cinq pages**. Une page d'ensemble, puis une page par réforme, avec
   chaque calcul posé à la main. C'est le document à auditer en premier. Son texte source est dans
   `2_calculs_a_la_main/` (LaTeX lisible).
2. `1_documents/note.pdf` : la note (19 pages), et `annexe_technique.pdf` (18 pages) pour le détail des sources.
   `note.docx` est la même note au format Word.
3. `3_resultats/bouclage4.txt` : le solde année par année, ligne par ligne.
4. `3_resultats/verif_fiches_sortie.txt` : 123 contrôles qui comparent chaque calcul à la main des cinq pages à la
   sortie du modèle.
5. `4_programmes/refaire_bareme.py` : refait le barème de l'impôt sur le revenu à partir de deux fichiers de données,
   sans le modèle. Il se lance tel quel (voir « Ce qui se relance »).

Ordre de priorité si deux documents se contredisent : `fiches.pdf`, puis `note.pdf`, puis `bouclage4.json`, puis
l'annexe technique, puis les programmes. Toute contradiction entre eux est une erreur à signaler.

## Contenu

| Dossier | Fichiers | Ce qu'on y trouve |
|---|---|---|
| 1_documents | `fiches.pdf` | Le chiffrage en cinq pages |
| 1_documents | `note.pdf`, `note.docx`, `annexe_technique.pdf` | La note et son annexe technique |
| 2_calculs_a_la_main | `fiche_*.tex` | Texte source des cinq pages |
| 3_resultats | `parametres.json` | Tous les paramètres du scénario central, avec leur justification |
| 3_resultats | `bouclage4.json` / `.txt` | Solde par année (clé `annuel`, 2027-2040) et selon trois calendriers fonciers (clé `calendriers`, 2027-2050) |
| 3_resultats | `ir_lisse_final.json`, `note_report.json`, `niches.csv` | Impôt sur le revenu : barème, cas types, niches comptées |
| 3_resultats | `foncier6.json` / `.md`, `foncier4.json` | Foncier : trajectoires, sensibilités, calendriers, effet sur la valeur des logements |
| 3_resultats | `is5.json` / `.md`, `pal.json` | Impôt sur les sociétés : déduction immédiate, taux réduit, crédits culture ; pertes reportées |
| 3_resultats | `pfu_options.json`, `tableaux_v7.json` | Prélèvement forfaitaire à 30 % et à 25 % ; tableaux de la note |
| 3_resultats | `verif_fiches_sortie.txt`, `refaire_bareme_sortie.txt` | Sorties des deux programmes de contrôle |
| 4_programmes | `refaire_bareme.py`, `verif_fiches.py` | Contrôles |
| 4_programmes | autres `*.py` | Programmes qui produisent les chiffres |
| 5_donnees | `distribution_revenus.csv`, `taux_marginal_actuel.csv` | Entrées de `refaire_bareme.py` |
| 5_donnees | `ircom_national_revenus2024.csv`, `ir_2042_cases_revenus2024.csv` | DGFiP : revenus déclarés en 2024 par tranche ; cases de la déclaration |
| 5_donnees | `vm_plf2027_tome2.csv` | Les 420 dépenses fiscales du tome II des Voies et moyens, PLF 2027 (M€) |
| 5_donnees | `terrains_secteurs_2025.csv` | Valeur des terrains par secteur (Insee, comptes de patrimoine, fin 2025) |
| 6_contexte | `POUR_CORENTIN.md` | Historique des décisions, conventions, chiffres dont la source n'a pas été retrouvée (§ 4) |
| 6_contexte | `part_imposable_sources.md` | Ce qui fonde l'hypothèse de 75 % d'investissements faits par des sociétés imposables |
| 6_contexte | `recherche_australie.md`, `recherche_bade_wurtemberg.md` | Taxes foncières étrangères, avec le niveau de fiabilité de chaque fait |

## Conventions

- Montants en Md€ de 2025, par année d'encaissement ; + = recette pour les administrations publiques.
- Toutes les réformes démarrent en 2028 ; « à terme » = 2040.
- Référence : le droit actuel supposé inchangé. La CRDS est comptée comme maintenue après 2033.
- Les totaux sont calculés avant arrondi.
- Aucune réaction favorable des contribuables n'est comptée (travail, ventes immobilières, investissement). Une partie
  des réactions défavorables l'est, par des décotes : 15 % sur les niches de l'impôt sur le revenu absentes des
  données, 25 % sur les crédits culture, 20 % sur le dernier tiers du crédit d'impôt recherche.

## Décisions des auteurs

Ce sont des choix assumés. On peut en discuter les conséquences, mais ce ne sont pas des erreurs de chiffrage.

| Sujet | Décision |
|---|---|
| Impôt sur le revenu | individuel ; quotient conjugal et quotient familial supprimés ; abattement par enfant calé pour coûter autant que le quotient familial (17,1 Md€) ; forfait de 500 € à la place de la déduction de 10 % et des frais réels |
| Barème | taux marginal sans marche, 8 % au premier euro, 48 % à la limite, forme m(y) = m0 + (M − m0)/(1 + (y½/y)²) ; un seul paramètre calculé, y½, pour tenir la recette |
| Avantages gardés | garde d'enfants, dons (réduction ramenée à 50 %), épargne retraite, pensions alimentaires, handicap et dépendance ; prestations sociales exonérées |
| Avantages supprimés | abattement de 10 % et CSG réduite des retraités, exonération des heures supplémentaires, exonération des étudiants, une trentaine de niches |
| Foncier | taxe de 0,5 % de la valeur du sol ; droits de mutation supprimés en entier ; trois marches 2028-2030 (convention de chiffrage ; dix et vingt ans en variantes) ; taxe foncière communale à recette inchangée, le sol taxé quatre fois plus que le bâti ; report de paiement pour les propriétaires occupants modestes |
| Impôt sur les sociétés | taux de 25 % gardé ; déduction immédiate de 50 % (25 % pour l'exercice 2028, logiciels dès 2030) ; pertes reportées revalorisées ; fin du taux réduit de 15 %, des crédits culture, des niches outre-mer |
| Crédit d'impôt recherche | supprimé en entier. Les deux premiers tiers sont comptés par la partie III du rapport (5,2 Md€) ; ce dossier ne compte que le dernier tiers (2,6 × 0,8 = 2,1 Md€), et seulement à partir de 2032 |
| Épargne | prélèvement forfaitaire à 30 % (25 % seulement en variante) ; plan d'épargne en actions et livret d'épargne populaire gardés ; autres livrets et assurance-vie soumis au prélèvement forfaitaire par cinquièmes de 2028 à 2032 |
| Solde | affecté à rien : c'est la marge de sécurité |
| Non chiffré, par choix | qui gagne et qui perd au nouvel impôt sur le revenu (effort net des retraités, couples à un seul revenu) ; partage du solde entre l'État, la sécurité sociale et les collectivités |

## Fragilités déjà identifiées

Les auteurs les connaissent et les écrivent dans les cinq pages. Inutile de les présenter comme des découvertes ; en
revanche, dire si elles sont mal mesurées, si elles jouent dans l'autre sens, ou si l'une d'elles suffit à renverser
la conclusion.

**Impôt sur le revenu**

- Les revenus sont connus par foyer (25 tranches de l'IRCOM), pas par personne. Le partage entre conjoints est une
  hypothèse, réglée pour retrouver le coût publié du quotient conjugal (12,5 Md€).
- Les « taux d'aujourd'hui sur l'assiette élargie » (309 Md€, 20,6 % des revenus) appliquent à tous les adultes le
  taux réel d'un salarié seul sans enfant. C'est une image de ce que donnerait le droit actuel sans niches ni
  quotients, pas une simulation du droit actuel.
- La recette à tenir (234,7 Md€) additionne des recettes publiées (impôt sur le revenu 82,1 ; CSG 138,9) et deux
  chiffres issus du modèle, non vérifiés sur source : CRDS 7,7 et contribution sur les hauts revenus des revenus du
  barème 0,6.
- La courbe dépasse le taux marginal actuel à deux endroits, de 4 points au plus.
- Si l'assiette était surestimée de 6 %, il faudrait 53 % au sommet au lieu de 48.

**Foncier**

- La recette suppose que la taxe se retrouve entièrement dans le prix du sol (S' = S·r/(r + t)), avec r = 3 %.
- La valeur du sol privé (6 656 Md€) vient des comptes de patrimoine de l'Insee ; le contenu des terrains non bâtis
  (565 Md€) est mal connu.
- Le coût de la fin des droits de mutation est pris en moyenne 2016-2025 (18,8 Md€) et non sur 2025 (16,2).
- Les parts de la taxe payées par les sociétés à l'impôt sur les sociétés (21 %) et par les bailleurs (17 %), et les
  taux de 20 % et 25 % qui leur sont appliqués, sont des hypothèses.

**Impôt sur les sociétés**

- 75 % des investissements faits par des sociétés imposables : mesuré nulle part.
- Plan d'amortissement actuel supposé moitié linéaire, moitié dégressif, sur sept ans.
- Coût du taux réduit (2,8 Md€) : chiffre donné oralement en commission ; le calcul direct donne 3,1.
- Pertes revalorisées : 35 Md€ déduits par an, vieux de quatre ans en moyenne, sont des hypothèses.
- Crédit d'impôt recherche : les 5,2 Md€ de la partie III supposent un coût de 7,8 Md€, alors que le coût exécuté en
  2025 est de 7,3 ; le dernier tiers vaudrait alors 1,7 au lieu de 2,1. La date de 2032 est une convention prudente.
- Niches outre-mer : la moitié du gain est comptée dès 2028, sans justification écrite.

**Épargne**

- Le coût du retour à 30 % (1,2 Md€) est le rendement prévu de la hausse de 2026, pas une recette constatée.
- Le coût des avantages des livrets et de l'assurance-vie est le coût officiel, mesuré contre le barème de l'impôt sur
  le revenu et non contre le prélèvement forfaitaire.

## Pièges de lecture

- `bouclage4.json` : la colonne `reserve_plus_values` est imprimée mais **hors solde** ; `ir_financement_externe` vaut
  toujours zéro. Après 2040, l'impôt sur le revenu, l'impôt sur les sociétés et le prélèvement forfaitaire sont figés à
  leur valeur de 2040 ; seul le foncier continue.
- `pfu_options.json` : les étiquettes « bas » et « haut » sont inversées.
- `ir_simple.py` contient aussi un ancien barème par segments, qui ne sert plus. Seuls comptent la construction des
  foyers types, la recette à tenir (`cible`) et le calcul du droit actuel (`cas_old`). Le barème retenu est dans
  `ir_lisse.py` et `ir_lisse_final.py`.
- `POUR_CORENTIN.md` est un historique : ses sections 0 à 0 ter décrivent des versions successives (par exemple un
  premier taux de 1,29 %, abandonné). Seul son § 4, les chiffres sans source, est à jour pour l'audit.
- Tableau 1 de la note : la colonne « Recettes 2025 » donne les droits de mutation de l'Insee (17,7). Le solde part des
  droits au taux permanent (16,15).
- `taux_marginal_actuel.csv` s'arrête à 250 000 € de revenu. Au-delà, `refaire_bareme.py` garde le dernier taux
  (52,3 %), alors que le taux actuel atteint 55,1 % avec la contribution sur les hauts revenus : les 309 Md€ sont donc
  très légèrement sous-estimés.
- Les données individuelles de la DGFiP ne sont pas accessibles : rien ici ne repose sur une microsimulation.

## Ce qui se relance

- `python3 4_programmes/refaire_bareme.py`, depuis la racine du dossier, avec numpy seul. Il doit redonner, à
  quelques euros près, y½ = 51 490 € et un abattement de 5 060 € par enfant, ainsi qu'une assiette de 1 499 Md€ et
  309 Md€ pour les taux d'aujourd'hui. Sa sortie attendue est dans `3_resultats/refaire_bareme_sortie.txt`.
- Tout ce qui se refait à la main ou au tableur à partir de `parametres.json` et de `bouclage4.json`.
- Les autres programmes sont fournis pour être lus. Ils ne se relancent pas ici : ceux du foncier demandent la base
  des ventes immobilières (plusieurs Go), ceux de l'impôt sur le revenu l'arborescence d'origine.

## Consigne à donner au relecteur

> Tu es un économiste spécialiste de la fiscalité française et des finances publiques. Tu audites le chiffrage de
> quatre réformes fiscales. Ton but est de trouver ce qui est faux ou indéfendable, pas de valider.
>
> Lis d'abord `LISEZMOI.md` en entier (décisions des auteurs, fragilités déjà connues, pièges de lecture), puis
> `1_documents/fiches.pdf`, puis `1_documents/note.pdf`. Sers-toi de `3_resultats/` et de l'annexe technique pour
> remonter un chiffre à sa source.
>
> **1. Refais les calculs.** Pour chacune des cinq pages de `fiches.pdf`, refais toi-même chaque calcul posé, à partir
> des chiffres donnés, et vérifie que les totaux des tableaux tombent juste, année par année. Lance
> `4_programmes/refaire_bareme.py` et vérifie qu'il redonne le barème annoncé ; lis son code et dis si la méthode fait
> bien ce qu'elle prétend. Vérifie que `fiches.pdf`, `note.pdf` et `bouclage4.txt` donnent partout les mêmes chiffres.
>
> **2. Cherche les erreurs de fond.** Mauvaise assiette, mauvaise année, double compte (en particulier entre lignes du
> solde, et avec les 5,2 Md€ de crédit d'impôt recherche comptés ailleurs), effet oublié de plus de 0,5 Md€, recette
> comptée brute alors qu'elle réduit une autre assiette, confusion entre exercice et encaissement.
>
> **3. Vérifie le droit.** Chaque fois qu'un impôt français est décrit (assiette, taux, seuil, déductibilité, date
> d'effet), dis si la description est exacte en droit 2025-2026, avec la référence. Vérifie en particulier le calcul du
> taux réel de la tranche à 30 % (35,7 %), le taux marginal maximal actuel (55 %), le fonctionnement de la créance de
> crédit d'impôt recherche, l'amortissement dégressif, et la composition du prélèvement forfaitaire (12,8 + 18,6).
>
> **4. Mets les hypothèses à l'épreuve.** Pour chacune des fragilités listées dans `LISEZMOI.md`, dis si la valeur
> retenue est défendable au vu de ce que tu sais de la littérature et des données, donne une fourchette raisonnable, et
> calcule ce que le solde de 2032 et le solde à terme deviennent aux bornes. Dis quelle combinaison plausible
> d'hypothèses ferait passer le solde sous zéro, et à quelle date. Juge aussi le barème lui-même : un économiste de la
> fiscalité optimale trouverait-il sa forme et ses taux défendables ?
>
> **5. Sources.** Pour les chiffres signalés comme non vérifiés ou sans source (`LISEZMOI.md` et § 4 de
> `6_contexte/POUR_CORENTIN.md`), donne la source et la valeur si tu les connais avec certitude. N'invente aucune
> référence : si tu n'es pas sûr, dis-le.
>
> Ne signale pas comme des erreurs les décisions des auteurs listées dans `LISEZMOI.md`, les écarts d'arrondi d'un
> dixième de milliard ni les questions de rédaction.
>
> **Format de la réponse.** Commence par un verdict en trois phrases : le solde annoncé est-il crédible, prudent ou
> optimiste. Puis un tableau des erreurs, de la plus grave à la moins grave : où elle se trouve (document, page ou
> fichier), pourquoi c'est une erreur, de combien elle déplace le solde de 2032 et le solde à terme, la correction la
> plus simple. Puis les hypothèses contestables, avec ta fourchette. Termine par la liste de ce que tu n'as pas pu
> vérifier. Ne confirme pas un chiffre que tu n'as pas refait toi-même, et distingue toujours ce que tu as recalculé
> de ce que tu juges plausible.
