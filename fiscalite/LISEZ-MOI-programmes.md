# Programmes de chiffrage — rapport Sorbon, partie III

État au 19 décembre 2026. Ce dossier contient tout ce qu'il faut pour refaire les chiffrages de Colin
(impôt sur le revenu et CSG, impôt sur les sociétés, épargne, fiscalité immobilière) et le Word de la partie III.
Les chiffrages de Corentin (TVA, cotisations, impôts de production, transmissions, carbone) n'y sont pas.

## Par où commencer

- `note8p/partie3/Partie-III-Sorbon.docx` : la partie III. Texte de Colin, encadrés « Plan de Corentin » dans les
  sections à rédiger, dix graphiques, comptes provisoires au 1.8, vérification des chiffres en fin de document.
- `note8p/vdef/fiches/fiches_chiffrage_vdef.pdf` : onze pages, une fiche par réforme (ce qui change, calcul, limites).
- `note8p/annexe_az/annexe_chiffrages_A_Z.pdf` : dix-sept pages, chaque chiffre avec sa source et son statut
  (donnée publiée, calcul, hypothèse). C'est le document à donner à une IA pour qu'elle retrouve tout.
- `CLAUDE.md` : règles de travail du dossier (vérifier sur les textes, distinguer le démontré du supposé).

## Paramètres

Tous les choix sont dans `note8p/parametres.json`. Les quatre qui comptent :

| Choix | Valeur | Clé |
|---|---|---|
| Contribution sur la valeur du sol | 0,25 % | `foncier.taux_sol_national` |
| Part des droits de mutation supprimée | la moitié | `foncier.part_dmto_supprimee` |
| Prélèvement forfaitaire | 30 %, livrets réglementés hors assiette (variante : 28 % avec livrets) | `pfu` |
| Déduction immédiate des investissements | 50 % dès l'exercice 2028 | `deduction_taux_final` |

L'impôt sur les sociétés revient à 25 % pour toutes les entreprises (fin de la contribution exceptionnelle et de la
contribution sociale de 3,3 %).

## Refaire les calculs

Python 3 avec `numpy`, `pandas`, `matplotlib` et `python-docx`. Depuis le dossier `fiscalite/`, dans cet ordre :

    python3 note8p/calculs/foncier3_calculs.py        # contribution sur le sol, droits de mutation, par année
    python3 note8p/calculs/foncier4_calculs.py        # variantes foncières (IFI, successions)
    python3 note8p/calculs/foncier6_calendriers.py    # calendriers en trois, dix ou vingt ans ; sensibilités
    python3 note8p/calculs/is8_deduction_brevets.py   # déduction immédiate, brevets
    python3 note8p/calculs/pfu5_assiette_large.py     # prélèvement forfaitaire à recettes constantes
    python3 note8p/calculs/bouclage5.py               # comptes de l'ensemble, par année
    python3 note8p/ir_simple/ir_lisse_final.py        # barème continu de l'impôt sur le revenu fusionné
    python3 note8p/fiches/verif_fiches.py             # 395 contrôles : chaque nombre des fiches contre les sorties
    python3 note8p/annexe_az/build_annexe.py          # annexe A-Z (puis controle.py : 80 contrôles)
    python3 note8p/annexe_az/controle.py
    python3 note8p/partie3/figures_partie3.py         # les dix graphiques de la partie III
    python3 note8p/partie3/monte_partie3.py           # le Word, à partir du texte source sans le modifier

Les résultats sont écrits dans `note8p/sorties/` (un `.json` par bloc, lu par les étapes suivantes). Changer un
paramètre puis relancer la chaîne suffit à tout mettre à jour, fiches comprises si l'on recompile
`note8p/vdef/fiches/fiches_chiffrage_vdef.tex` ; `verif_fiches.py` signale tout nombre des fiches devenu faux.

## Résultat actuel (Md€ de 2025, par année d'encaissement, sans effet de comportement favorable)

| | 2028 | 2029 | 2030 | 2031 | 2032 | 2035 | 2040 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Heures supplémentaires (IR) | +1,9 | +1,9 | +1,9 | +1,9 | +1,9 | +1,9 | +1,9 |
| Impôt sur les sociétés | −6,6 | −12,7 | −8,4 | −6,5 | −3,8 | −2,1 | −1,9 |
| Épargne | +0,1 | +0,1 | +0,2 | +0,2 | +0,3 | +0,3 | +0,3 |
| Fiscalité immobilière | +1,8 | +3,1 | +4,8 | +4,1 | +4,2 | +4,3 | +4,4 |
| Solde | −2,8 | −7,5 | −1,5 | −0,3 | +2,5 | +4,3 | +4,7 |

## Ce qui n'est plus à jour dans ce dossier

Les documents suivants datent d'avant le 19 décembre (contribution de 0,5 %, suppression complète des droits de
mutation, prélèvement à 27 %) et ne doivent pas être cités : `note8p/vdef/note/` (ancienne note « Propositions »),
`note8p/note.*`, `note8p/annexe_technique.*`, `note8p/document_travail.*`, `note8p/fiches/*.tex` (anciennes fiches),
`note8p/figures/`, `note8p/tableaux/`. Les dossiers `foncier/`, `is/`, `ir_csg/`, `pfu/`, `donnees/` et `lvt/donnees/`
ne sont là que parce que les programmes y lisent des données.
