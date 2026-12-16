# Dossier de relecture des chiffrages (16/12/2026)

Note « Taxer mieux plutôt que davantage » : quatre réformes fiscales françaises chiffrées par l'auteur
(nouvel impôt sur le revenu, fiscalité foncière, impôt sur les sociétés, prélèvement forfaitaire unique).
Montants en Md€ de 2025 sauf mention contraire.

## Par où commencer

1. `1_documents/audit_chiffrages.pdf` : le document à relire. Pour chaque réforme, point de départ, assiette,
   calcul ligne par ligne, hypothèses, problèmes repérés, questions ouvertes.
2. `1_documents/note.pdf` et `annexe_technique.pdf` : la note elle-même et son annexe, telles qu'elles sont
   aujourd'hui (non corrigées des problèmes listés dans l'audit).
3. Le reste sert à vérifier un chiffre à la source.

## Contenu

| Dossier | Fichier | Ce qu'on y trouve |
|---|---|---|
| 1_documents | AUDIT_CHIFFRAGES.md | Audit complet, petits écarts compris |
| 1_documents | CADRE.md | Règles que l'auteur s'est fixées (prudence, neutralité annuelle) |
| 2_notes_de_calcul | ircsg6_rapprochement.md | Passage de 260,2 à 224,3 Md€ ; assiette du nouvel impôt face aux sources |
| 2_notes_de_calcul | ircsg4.md, exceptions5.md | Niches supprimées, barème, cas particuliers |
| 2_notes_de_calcul | foncier3.md, foncier4.md | Taxe sur le sol, droits de mutation, déductibilité |
| 2_notes_de_calcul | is3.md, is4.md | Taux réduit, déduction immédiate, niches |
| 2_notes_de_calcul | verification_bilan_*.md | Contre-vérifications antérieures |
| 3_resultats | bouclage4.json / .txt | Solde année par année, 2027-2040 |
| 3_resultats | ircsg4.json, is4.json, foncier4.json, pfu_options.json | Sorties chiffrées des programmes |
| 3_resultats | parametres.json | Paramètres du scénario central |
| 4_programmes | *.py | Programmes Python qui produisent les chiffres |
| 5_donnees | terrains_secteurs_2025.csv | Valeur du sol par secteur (Insee, tableau 8.200) |

## Pièges connus dans ces fichiers (ne pas les signaler comme des découvertes)

- Les notes de calcul sont des documents de travail de dates différentes. En cas de désaccord, font foi :
  `audit_chiffrages.pdf`, puis `bouclage4.json`, puis les programmes.
- Franchise par enfant : 4 700 € (parametres.json). L'annexe technique écrit encore 6 000 €.
- Foncier : le scénario retenu est `B_E15` (15 Md€). Certaines notes parlent de E10 (10 Md€).
- Impôt sur les sociétés : `is3.md` et `is4.md` chiffrent aussi la suppression du crédit d'impôt recherche et
  d'autres niches. Elles ne sont PAS dans le solde : `bouclage4.py` les retire (lignes 24-35). Seuls comptent
  la fin du taux réduit, les crédits culture, la déduction immédiate et les déficits revalorisés.
- Les séries de `is4.json` sont en euros courants ; `bouclage4.py` les ramène en euros de 2025 (÷ 1,03 par an).
- `bouclage4.json` contient deux lignes hors solde : `reserve_plus_values` et `variante_cir_tiers_restant`.
- Le champ `notes` de `bouclage4.json` et le texte de l'annexe sur le bouclage sont périmés.
- Prélèvement forfaitaire : l'option retenue est 30 % (−1,2 Md€) ; 25 % est une variante.
- Les données individuelles de la DGFiP ne sont pas accessibles : le modèle d'impôt sur le revenu repose sur
  25 tranches de revenu publiées, représentées par des foyers types.

## Consigne à donner au relecteur

> Tu es un économiste spécialiste de la fiscalité française. Relis le chiffrage de ces quatre réformes en
> cherchant les erreurs qui comptent : assiette fiscale qui n'est pas la bonne, année qui n'est pas la bonne,
> double compte, effet oublié de plus de 0,5 Md€, règle de droit mal décrite, calcul qui ne se refait pas à
> partir des chiffres donnés. Commence par `audit_chiffrages.pdf`, refais à la main chaque calcul marqué [C],
> puis vérifie dans les programmes et les sorties les chiffres marqués [M]. Lis `LISEZMOI.md` pour les pièges
> déjà connus. Ignore les écarts d'arrondi et les problèmes de rédaction. Pour chaque erreur : où elle est,
> pourquoi c'est une erreur, combien elle déplace, et la correction la plus simple. Dis explicitement ce que
> tu n'as pas pu vérifier. Ne confirme pas un chiffre que tu n'as pas refait.
