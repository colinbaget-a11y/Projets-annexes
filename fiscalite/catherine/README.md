# Graphique 1 de S. Catherine refait sur données Insee, CSG séparée

Graphique d'origine : « Évolution du salaire moyen et des cotisations sociales », site du livre de Sylvain Catherine
(sylvaincatherine.net/livre). Ses séries ont été relevées dans le SVG du site (`donnees/catherine_graphique1.json`).

Reconstitution (`reconstitution.py`, puis `figure.py`), depuis `fiscalite/` :

    python3 catherine/reconstitution.py catherine/donnees catherine/donnees/catherine_graphique1.json
    python3 catherine/figure.py

Données : Insee, *Séries longues sur les salaires dans le secteur privé* (insee.fr/fr/statistiques/8660332) : salaire net
moyen à temps complet (TC01) et en EQTP (EQTP01), taux de cotisations salariales et employeurs par cotisation et par
tranche (CS1, CS3, CP1, CP2), plafond (PLAFOND), prix (INFLATION).

Résultat : l'écart avec le graphique de S. Catherine est inférieur à 2 % de 1951 à 2020 sur le salaire net, le coût
employeur et les cotisations retraite après 1968 (l'écart tient surtout au passage en euros de 2026). Avant 1968, ses
cotisations retraite sont plus élevées : la cotisation d'assurances sociales couvrait alors maladie et vieillesse, et la
clé de partage n'est pas publiée (ici : barème de 1968). La CSG et la CRDS, rangées par S. Catherine dans les « autres
cotisations », représentent 7 % du coût employeur en 2019 (332 € par mois), une fois et demie l'impôt sur le revenu d'un
célibataire (222 €, OpenFisca ; la courbe de S. Catherine creuse l'impôt en 2019, année de passage au prélèvement à la source).
L'impôt sur le revenu n'est pas recalculé : sa part dans le net est reprise du graphique de S. Catherine.

## Version SMIC et comparaison (décembre 2026)

    python3 catherine/reconstitution_smic.py
    <python avec openfisca-france> catherine/ir_openfisca.py     # impôt sur le revenu 2002-2020, célibataire
    python3 catherine/figure_deux.py                             # sorties/cout_employeur_moyen_smic.png

SMIC : brut, net et coût employeur après allègements généraux (Insee, SMIC39 jusqu'en 1999, SMIC35 ensuite ; hors CICE).
Les allègements sont imputés au prorata des cotisations qu'ils couvrent (famille en 1993-1994 ; Sécurité sociale de 1995
à 2014 ; plus CSA et FNAL à partir de 2015 ; plus retraite complémentaire et chômage à partir de 2019) [H]. Impôt sur
le revenu : OpenFisca-France 177.1.8 de 2002 à 2020 (nul ou presque au SMIC, 2 à 9 € par mois de 2006 à 2013) ; il
n'est pas reconstitué au SMIC avant 2002. Contrôle : au salaire moyen, l'impôt de S. Catherine vaut 94 à 96 % de celui
d'OpenFisca de 2002 à 2018.
