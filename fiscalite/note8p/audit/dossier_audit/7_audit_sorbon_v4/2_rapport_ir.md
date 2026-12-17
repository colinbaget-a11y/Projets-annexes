# Audit de la partie IR-CSG du « Sorbon-v4 » de ChatGPT (pages 1 à 3) et de son code

Travail fait hors dépôt, dans `/tmp/claude-0/s/284763578229/scratchpad/audit_v4_ir/` (`run/` : relance à l'identique ; `exp/` : expériences, `grid.py`, `harness.py`, journaux `g0.log` à `g7.log`). Aucun fichier du dépôt n'a été lu en écriture ni importé. Md€ de 2025. « Recalculé » = sorti d'une relance du code ; « supposé » = raisonnement sans calcul.

## Verdict

Le code tourne et **tous les chiffres des pages 1 à 3 se reproduisent**. Mais le barème de ChatGPT (1,7 % au premier euro) est trop haut d'environ 0,3 à 0,6 point, et le nôtre du 17/12 (0,66 %) trop bas d'environ 0,4 à 0,8 point. Une fois les deux modèles mis sur le même pied, ils convergent vers **1,0 à 1,5 % au premier euro, centre vers 1,3 %** (soit environ 1,3 / 15,3 / 22,3 / 28,6 / 36,3 / 48). La raison de l'écart entre eux n'est pas la cible (229,9 contre 230,8), mais ce que chaque modèle fait de l'impôt actuel : le nôtre le surestime de 7 à 11 Md€ et, depuis le 17/12, traite ce surplus comme une recette réelle ; celui de ChatGPT est calé sur l'IR observé, mais en comparant des choses qui ne sont pas comparables.

## 1. Reproduction (recalculé)

Relance de `robustesse_ir_v4.py` (numpy 2.5, pandas 3.1, scipy 1.18 ; 1 min 41) : sortie identique au journal fourni.

| Chiffre du PDF | Relance | |
|---|---|---|
| 1 440 populations ; 438 / 64 / 22 retenues | 438 / 64 / 22 / 22 | conforme |
| Barème 1,7 / 15,7 / 22,7 / 29,0 / 36,5 / 48 | 1,706 / 15,706 / 22,706 / 29,006 / 36,453 / 48 | conforme |
| Rendement arrondi 229,9 (227,5–231,3) | 229,87 (227,50–231,34) | conforme |
| Plage large 224,9–238,7 (438 populations) | 224,92–238,72 (formule de `fixed_curve.py`) | conforme |
| Sans les 3,3 : 2,0 / 16,0 / 23,0 / 29,3 / 36,6 | idem | conforme |
| IR brut 101,8 (99,9–103,5) ; IR net 82,2 | 101,82 (99,95–103,46) ; 82,21 | conforme |
| CSG 134,8 ; CRDS 7,7 | 134,83 ; 7,73 | conforme |
| Abattement pensions 5,3 ; CSG pensions 11,2 et 4,7 (4,0 net) | 5,29 ; 11,20 ; 4,72 ; 3,97 | conforme |
| QF 17,4 ; QC 11,4 | 17,39 ; 11,36 | conforme |
| CSG déductible 20,7 ; forfait 16,0 ; franchise 19,7 ; forfait 500 € 3,3 ; PER 4,1 | 20,67 ; 15,99 ; 19,70 ; 3,32 ; 4,05 | conforme |
| À 20 000 € : 1 800 €, 16,3 %, 9,0 % | 1 798 € ; 16,28 % ; 8,99 % | conforme |

Page 1 : 41,6 M de foyers, 1 375 Md€ de RFR, 91,7 d'IR net : conformes à `ircom_entree.csv`. Le tableau des recettes (92,9 + 156,6 + 9,3 + 1,4 = 260,2 ; champ 227,4 ; écart 32,8) est arithmétiquement juste et identique à notre tableau 1 (94,3 = 92,9 + 1,4 de CEHR ; 156,6 ; 9,3). 82,095 + 137,071 + 7,681 + 0,597 = 227,44.

## 2. Le modèle de ChatGPT part de nos données

`ircom_entree.csv` est la transcription de nos tableaux T1 à T3 (`1_ir_csg.md` du dossier d'audit) : mêmes masses par tranche (salaires 828,45 ; gérants 30,87 ; chômage 37,2 ; pensions 385,2 ; « ind » 113,9 = indépendants **et loyers** ; capital 99,8), mêmes facteurs de passage au revenu après cotisations (1,082 ; 1,09 ; 1,06 ; 1,055), mêmes paramètres du droit 2025 (barème 11 600…, décote 897/1 483, plafond 1 807, seuils de CSG des pensions), même PER (10,82 Md€), mêmes 13,05 M de couples et 18 M d'enfants, même point de départ du barème (`M0` = notre barème du 16/12 : 1,4 / 15,4 / 22,4 / 28,7 / 36,3 / 48). Ce n'est donc pas une source indépendante : c'est **une autre façon de fabriquer des foyers à partir des mêmes masses**. Ce qui diffère :

| | ChatGPT | Nous (17/12) | Effet |
|---|---|---|---|
| Structure | 1 440 structures (pente des couples, partage du revenu, dispersion dans la tranche, couples mixtes, enfants selon le revenu, retraités en couple), filtrées sur l'IR, la CSG, QF/QC (CPO), pensions (DSS, IPP) | une seule : foyers « purs », enfants répartis uniformément | l'essentiel de l'écart |
| Revalorisation 2024→2025 | salaires et gérants +1,6 % ; chômage 0 ; indépendants-loyers ramenés de 113,9 à 112 (−1,7 %) : **aucun de ces trois chiffres n'est sourcé ni mentionné dans le PDF** | activité +2,3 %, remplacement +3,3 % (croissance de la CSG, CCSS) | assiette brute 1 520,6 contre 1 533,2 : −12,6 |
| Salaires étrangers imposables au barème | absents | 13,3 dans l'assiette | −13,6 d'assiette |
| Écart inexpliqué | pas d'écart : modèle calé sur 101,7 | 10,1 retirés de la recette à tenir | voir § 4 |
| Frais réels, heures sup exonérées, demi-parts | **absents du droit actuel simulé** | simulés (2,5 + 2,2 + 2,0) | voir § 3 |
| PER, franchise au parent le mieux payé, forfait 500 € | gardés | gardés (identique) | nul : l'hypothèse (b) est écartée |
| Loyers | dans « ind », comme chez nous | idem | nul : l'hypothèse (e) est écartée |

Assiette du nouvel impôt chez ChatGPT après franchise, forfait et PER (`newBase`) : 1 410 Md€. La nôtre n'est pas publiée dans les sorties ; avant déductions : 1 546,8 (1 533,2 + 13,6) contre 1 520,6.

## 3. Erreurs et raccourcis du code (relu en fiscaliste)

Les paramètres légaux sont justes (ce sont les nôtres). Les problèmes sont ailleurs.

**3.1 Le calage sur l'IR compare deux grandeurs différentes (erreur avérée, la plus importante).** Le filtre retient les populations dont l'impôt simulé vaut 101,7 ± 3, c'est-à-dire l'« impôt au barème avant réductions et crédits » de la DGFiP. Or le droit simulé (`oldtax`, `fee`, lignes 37-44 et 123-141) :
- taxe les heures supplémentaires exonérées (la colonne `sal` les contient ; coût 2,2, Voies et moyens) ;
- ignore les frais réels (2,5 d'impôt selon notre modèle ; le PDF le dit en note, sans en tirer la conséquence) ;
- ignore les demi-parts spéciales (1,4 selon VM27 ; 2,0 chez nous) ;
- ne contient aucun salaire de source étrangère, alors que les 101,7 de la DGFiP en contiennent l'impôt (environ 2,4 pour les 13,3 Md€ imposables au barème, recalculé ; et vraisemblablement les 3,8 du crédit pour revenus étrangers, qui correspondent bien à 19 % des 19,7 Md€ de salaires à crédit d'impôt — supposé).

Les trois premiers oublis poussent à choisir des populations trop « légères » (il manque 6,1 d'impôt à simuler), le quatrième joue en sens inverse. Le modèle de ChatGPT n'est donc juste sur son propre périmètre que par compensation. Dès qu'on ajoute les 13,3 Md€ de salaires étrangers à l'assiette, comme décidé le 17/12, la compensation disparaît.

Expériences (grilles complètes relancées, mêmes filtres, cible 229,9 ; taux au premier euro, filtre le plus strict) :

| Variante | Populations | Premier taux | Notre barème du 17/12 y rapporte |
|---|---|---|---|
| 0. ChatGPT tel quel | 22 | 1,71 | 215,7 (213,3–217,2) |
| 1. + salaires étrangers 13,3 | 52 | 1,63 | 216,6 (214,3–219,6) |
| 7. + étrangers, + allègements 6,1, IR des 19,7 Md€ à crédit compté dans les 101,7 | 37 | **1,39** | 219,8 (216,7–224,6) |
| 4. + étrangers, + heures sup et demi-parts seules (3,6) | 41 | 1,27 | 221,4 (217,7–224,9) |
| 2. + étrangers, + allègements 6,1 | 51 | **1,11** | 223,5 (220,1–226,4) |
| 3. idem avec notre revalorisation (+2,3 / +3,3 %) | 48 | 0,98 | 225,1 (223,0–228,5) |

Avec la cible à 230,8 (la nôtre), ajouter 0,07 point. La ligne 7 est la comparaison la plus défendable si le crédit pour revenus étrangers (3,8) est bien de l'impôt compris dans les 101,7 ; la ligne 2 si ce n'est pas le cas. Les allègements sont retirés au prorata de l'impôt (approximation : seule leur somme compte pour le filtre, ils n'entrent pas dans le nouvel impôt).

**3.2 Revalorisation non documentée.** `1.016`, chômage sans hausse et `112/113.905` (lignes 20-23) ne figurent ni dans le PDF ni dans `AUDIT-v4.md`. Ils réduisent l'assiette de 12,6 Md€ par rapport à la note (soit 3,6 Md€ de recette au barème, 0,28 point : recalculé, expérience B de `harness.py`). Indice qu'ils sont trop bas : la CSG simulée (134,8) est sous la cible de 2,3, et remonte à 136,0 avec notre revalorisation. Le PDF attribue ce manque à « l'assiette activité non entièrement réconciliée » ; c'est plus simplement la revalorisation.

**3.3 Les « 22 populations » ne mesurent pas l'incertitude.** Les 22 ont toutes la même pente de couples (0,45), toutes la variante « retraités en couple », 20 sur 22 le même partage des revenus. La fourchette 227,5–231,3 décrit la dispersion à l'intérieur d'une famille de structures, pas l'incertitude sur le rendement. Le PDF le dit (« ce n'est pas un intervalle de confiance »), l'audit aussi. La vraie plage est celle des 438 : 224,9–238,7, soit ± 0,5 point de barème.

**3.4 Contrôles qui n'en sont pas.** L'« IR net du champ » (82,2 contre 82,1) est l'IR brut moins 19,609 de réductions et crédits imposés : il ne teste rien de plus que l'IR brut. La « CRDS 7,7 » est calée par construction. Le filtre par tranche tolère 15 Md€ d'écarts absolus cumulés sur 82.

**3.5 Deux assiettes de pensions.** La CSG des pensions est calculée sur 400 Md€ (calés sur la CCSS et la DSS), le nouvel impôt sur 419,8 (notre assiette). Ce n'est pas faux (toutes les pensions déclarées ne paient pas la CSG), mais le PDF ne le dit pas, et 19,8 Md€ de pensions passent ainsi de 0 à 9,7 points de prélèvement sans apparaître dans « l'alignement ».

**3.6 Dans la cible, 1,9 Md€ discutable, hérité de nous.** Les « crédits conservés » (4,8) comprennent 1,9 de « neutralisation de la double imposition », moitié du crédit pour revenus étrangers. Or les revenus correspondants (19,7 Md€) ne sont dans aucune des deux assiettes, et les 82,1 d'IR net à remplacer sont déjà nets de ce crédit : le barème n'a rien à financer à ce titre. Notre recette à tenir contient le même 1,9 (dans les 3,706). Si c'est bien un double compte, les deux cibles baissent de 1,9 et les taux de 0,15 point. Supposé, non tranché : notre choix « la moitié » est une hypothèse [H] sans source.

**3.7 Sans effet sur le barème** : nœuds arrondis à 19 200… au lieu de 19 176… (+0,15 Md€, recalculé) ; abattement des personnes âgées donné à tout pensionné ; chômage à 1,45 % de CSG effective (calé sur la CCSS, comme nous) ; pas de CEHR ni de CDHR dans `oldtax` (hors champ, cohérent).

## 4. Pourquoi 1,7 % chez eux et 0,66 % chez nous, à cible presque égale

Rapprochement des cibles (recalculé à partir des deux fichiers) :

| | ChatGPT | Nous |
|---|---|---|
| Recettes remplacées, CEHR comprise | 227,44 | 227,44 (226,844 + 0,597) |
| Avantages gardés ou non supprimables | +4,83 | +4,73 (1,027 + 3,706) |
| Recettes hors modèle | −3,32 | −3,28 |
| Girardin en extinction | +0,77 | +1,045 (Girardin 0,894 + abattement âgé surestimé 0,151) |
| Minimum vieillesse | +0,2 | +0,172 |
| Fuite sur l'emploi à domicile [H] | — | +0,703 |
| Écart inexpliqué | — | 0 (10,14 retirés) |
| **Cible** | **229,9** | **230,81** |

L'écart de 0,9 tient à la fuite (0,7) et aux millésimes (VM27 contre VM26). Le « Girardin 0,8 » de ChatGPT et notre « ajustement 1,045 » sont la même correction.

L'écart de barème, lui, se lit dans les expériences : notre barème du 17/12 appliqué aux populations de ChatGPT rapporte 215,7 Md€ (213–217), soit **14 Md€ de moins que la cible**. Décomposition (recalculée dans leur modèle, 13,1 Md€ par point) :

| De 0,66 à 1,71 | Md€ | Points |
|---|---|---|
| Écart inexpliqué retiré le 17/12, net de la fuite (237,67 → 230,81) | 6,9 | 0,52 |
| Salaires étrangers dans notre assiette | 3,6 | 0,27 |
| Revalorisation plus faible chez ChatGPT | 3,6 | 0,28 |
| Reste (structure des foyers, arrondis, 0,9 de cible) | ≈ 0 | ≈ 0 |

Autrement dit : **avant les décisions du 17/12, les deux modèles étaient d'accord à 0,3 point près** (1,42 chez nous, 1,71 chez eux, l'écart étant leur revalorisation plus faible). Notre barème du 16/12, corrigé des seuls salaires étrangers et de la fuite, donnerait 1,42 − 0,24 + 0,05 ≈ 1,2 %.

**Que dit leur reconstruction de notre écart inexpliqué ?** Trois choses.

1. Dans leur modèle, l'impôt actuel simulé et le rendement du nouvel impôt bougent ensemble : sur les 1 440 populations, rendement au barème M0 = 117,3 + 0,94 × IR brut + 1,06 × quotient conjugal (R² = 0,98, recalculé). Une population qui surestime l'IR actuel de 1 Md€ surestime donc le nouvel impôt de 0,94 Md€. C'est exactement l'hypothèse « l'écart est une erreur du modèle qui touche autant le nouvel impôt que l'ancien », celle du 16/12.
2. Avec les mêmes masses par tranche que nous, notre revalorisation et les salaires étrangers, leurs populations retenues simulent 106,8 d'IR sans allègement (expérience C) ; notre modèle, sur la même définition, 115,7 (108,9 + 6,7). Neuf milliards d'écart entre deux modèles nourris des mêmes données : l'ordre de grandeur de notre écart inexpliqué est celui d'un choix de structure de foyers, pas celui d'avantages fiscaux non recensés.
3. Notre propre rapprochement (`ircsg6_rapprochement.md`) va dans le même sens : l'écart est « entièrement dans le dixième le plus aisé », et le modèle surestime aussi l'abattement des pensions (6,05 contre 5,3) et la CSG des retraités (31,0 contre 27,3 à 28,5). ChatGPT a rencontré le même défaut sur les pensions et l'a corrigé en mettant davantage de retraités en couple ; c'est une piste précise pour notre modèle (10,3 M de retraités seuls pour 3,7 M de couples).

Ce que cela ne prouve pas : leurs populations sont choisies pour reproduire l'IR, donc elles ne peuvent pas montrer d'écart. Les données par tranche ne fixent l'IR actuel qu'à ± 8 Md€ selon la structure retenue (95 à 115 sur leurs 1 440 populations). Sans microdonnées, on ne peut pas démontrer que l'écart est une erreur ; mais rien, ni chez eux ni chez nous, n'indique qu'il s'agit d'avantages réels, et le retirer en totalité est l'hypothèse la plus favorable aux taux bas.

## 5. Autres constats sur les pages 1 à 3

- **« Ce n'est pas la CSG déductible »** (p. 1) : juste. Les 32,8 d'écart sont l'IR hors barème (8,4), la CDHR (0,6), l'écart Insee-DGFiP (1,7), la CEHR sur les revenus hors champ (0,8), la CSG du capital et des jeux (18,3), d'autres postes de CSG (1,2) et la CRDS hors champ (1,6). Le passage 136,7 + foncier 2,4 − hors champ 2,0 = 137,1 est un habillage de notre chiffre (137,07), pas un calcul : l'audit le reconnaît.
- **Notre tableau 1** affiche 226,8 de « remplacés » alors que le barème absorbe aussi 0,6 de CEHR ; ChatGPT écrit 227,4, ce qui est plus cohérent. Incohérence mineure chez nous.
- **Alignement de la CSG des pensions** : 11,3 brut selon la DSS (Sénat, rapport n° 901, non vérifié par moi), 11,2 dans leur modèle ; notre décomposition donne 7,5. Comme notre modèle surestime la CSG actuelle des retraités d'environ 3 Md€, il sous-estime d'autant ce que la réforme leur prend. Le « +9,0 Md€ pour les retraités » de la note est probablement trop bas de 2 à 3 Md€. À vérifier.
- **Quotient familial** : leurs populations retenues concentrent les enfants dans les foyers aisés pour retrouver les 17,1 du CPO ; la franchise coûte alors 19,7 contre 16,1 chez nous (enfants répartis uniformément). Si le chiffre du CPO est bon, notre franchise est sous-estimée d'environ 3 Md€ (0,2 point). Non vérifié : je n'ai pas lu le rapport du CPO.
- **Quotient conjugal** : 12,5 page 2, 10,6–13,5 page 3, 11,4 simulé. Incohérence de présentation.
- Les coûts « VM27 » de la page 2 ne sont pas vérifiables d'ici (budget.gouv.fr inaccessible) ; ils sont proches des nôtres (VM26) à 0,1–0,2 près, sauf l'épargne salariale (3,08 contre 2,89) et les impatriés (0,51 contre 0,76).
- Les profils d'IR par décile (`GROSS_DEC`, `RICI_DEC`) sont dits tirés du DGFiP n° 53 : non vérifiés.

## 6. Synthèse

**(i) Erreurs avérées de ChatGPT**
1. Calage de l'IR simulé sur 101,7 sans heures sup exonérées, frais réels ni demi-parts, et sans salaires étrangers : barème trop haut de 0,3 à 0,6 point une fois l'assiette alignée sur la nôtre.
2. Revalorisation 2025 non sourcée et trop faible (−12,6 Md€ d'assiette, CSG sous-simulée de 2,3).
3. Fourchette 227,5–231,3 présentée à côté du barème alors qu'elle ne couvre qu'une famille de structures ; la plage pertinente est 224,9–238,7.
4. Salaires étrangers imposables au barème absents de l'assiette (contraire à la décision du 17/12).
5. Contrôles « IR net » et « CRDS » tautologiques.
6. (Hérité de nous, incertain) 1,9 Md€ de crédit pour revenus étrangers dans la cible.

**(ii) Points où ChatGPT a raison contre nous**
1. Un modèle calé sur l'IR observé ne peut pas rendre 10 Md€ d'« écart » aux contribuables : notre barème du 17/12 rapporte 216 à 225 Md€ sur toutes les variantes de leurs populations, pour une cible de 230,8. Manque probable : 6 à 11 Md€.
2. Pensions : CSG actuelle et abattement mieux reproduits ; l'alignement vaut 11,3 brut (DSS) et non 7,5.
3. Enfants concentrés en haut de la distribution pour retrouver le coût du quotient familial ; franchise plus chère que chez nous.
4. Variété des structures de couples et dispersion des revenus dans chaque tranche, absentes de notre modèle.
5. Tableau des recettes remplacées à 227,4 (CEHR comprise).

**(iii) Meilleure estimation**

Premier taux entre **1,0 et 1,5 %, centre vers 1,3 %** : barème d'environ 1,3 / 15,3 / 22,3 / 28,6 / 36,3 / 48 pour une cible de 230,8, salaires étrangers compris. Trois chemins y mènent : notre barème du 16/12 corrigé des salaires étrangers et de la fuite (≈ 1,2) ; le modèle de ChatGPT recalé à définitions comparables (1,1 à 1,5 selon le traitement du crédit étranger) ; la même chose avec notre revalorisation (1,0 à 1,4). Au Smic, cela fait un taux moyen d'environ 7,9 % au lieu de 7,3 %.

Indécidable sans microdonnées (échantillon POTE ou ERFS) :
- la part de notre écart de 10,1 qui serait de vrais avantages : 0 donne ≈ 1,4 %, la totalité 0,66 % ;
- le partage des revenus dans les couples (le quotient conjugal fait varier le rendement de 1,06 Md€ par Md€) ;
- la répartition des enfants selon le revenu ;
- l'impôt compris dans les 101,7 au titre des revenus étrangers ;
- la croissance réelle des revenus déclarés en 2025 (+1,6 % ou +2,3 %).

Non vérifié par moi : les chiffres VM27, CPO, DSS, IPP et DGFiP n° 53 cités par ChatGPT ; le montant de 2,5 Md€ des frais réels vient de notre modèle, pas d'une source.
