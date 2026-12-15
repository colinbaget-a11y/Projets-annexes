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
cotisations », représentent 7 % du coût employeur en 2019 (332 € par mois), deux fois l'impôt sur le revenu (166 €).
L'impôt sur le revenu n'est pas recalculé : sa part dans le net est reprise du graphique de S. Catherine.
