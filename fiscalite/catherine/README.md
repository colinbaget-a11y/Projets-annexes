# Graphique 1 de S. Catherine refait sur données Insee, CSG séparée

Graphique d'origine : « Évolution du salaire moyen et des cotisations sociales », site du livre de Sylvain Catherine
(sylvaincatherine.net/livre). Ses séries ont été relevées dans le SVG du site (`donnees/catherine_graphique1.json`).

Reconstitution (`reconstitution.py`, puis `figure.py`), depuis `fiscalite/` :

    python3 catherine/reconstitution.py catherine/donnees catherine/donnees/catherine_graphique1.json
    python3 catherine/figure.py

Données : Insee, *Séries longues sur les salaires dans le secteur privé* (insee.fr/fr/statistiques/8660332) : salaire net
moyen à temps complet (TC01) et en EQTP (EQTP01), taux de cotisations salariales et employeurs par cotisation et par
tranche (CS1, CS3, CP1, CP2), plafond (PLAFOND), prix (INFLATION).

Prix : indice Insee jusqu'en 2023, puis +2,0 % (2024), +0,9 % (2025) et +2,1 % (2026, moyenne des glissements connus) [H]
(`commun.py`). Coût employeur = brut × (1 + taux légaux CP2) ; CP2 ne comprend ni accidents du travail, ni versement
mobilité, ni prévoyance : c'est un plancher. Le CICE (4 à 7 % du brut, 2013-2018) est déduit du coût ; sans cela, la
bascule CICE → baisse de cotisation maladie de 2019 fait apparaître une baisse de coût fictive.

Résultat : l'écart avec le graphique de S. Catherine est inférieur à 2 % de 1968 à 2020 sur le salaire net, le coût
employeur et les cotisations retraite, sauf en 2013-2018 où il ne déduit pas le CICE (2018 : 4 948 € chez lui, 4 723 €
ici). Avant 1968, la cotisation d'assurances sociales couvrait maladie et vieillesse sans clé publiée : ici barème de 1968
(vieillesse = 46 % de la part salariale, 32 % de la part patronale) [H] ; S. Catherine semble retenir à peu près la
moitié, d'où ses cotisations retraite plus élevées avant 1968 (1966 : 183 € contre 156 €). La CSG et la CRDS, rangées par
S. Catherine dans les « autres cotisations » (qui comprennent aussi taxe d'apprentissage, formation, construction),
représentent 7 % du coût employeur en 2019 (336 € par mois), une fois et demie l'impôt sur le revenu d'un célibataire
(225 €, OpenFisca).

Impôt sur le revenu (`ir_serie.py`) : OpenFisca-France de 2002 à 2020 (impôt après décote et réductions, avant crédits ;
nul sous le seuil de recouvrement de 61 €). Avant 2002, part de l'impôt dans le net lue chez S. Catherine, recalée par le
rapport moyen OpenFisca / Catherine de 2002-2006 (ses montants valent 92 à 96 % de ceux d'OpenFisca de 2002 à 2018),
pour éviter une marche au raccord. En 2019, sa courbe donne 75 % du montant OpenFisca : creux isolé que rien
n'explique dans le barème (la réforme du prélèvement à la source n'a pas changé l'impôt dû sur les revenus 2019).

## Version SMIC et comparaison (décembre 2026)

    python3 catherine/reconstitution_smic.py
    <python avec openfisca-france> catherine/ir_openfisca.py     # impôt sur le revenu 2002-2020, célibataire
    python3 catherine/figure_deux.py                             # sorties/cout_employeur_moyen_smic.png

SMIC : brut, net et coût employeur après allègements généraux, Insee (SMIC39 jusqu'en 1999 ; à partir de 2000, taux
effectif employeur de SMIC35). De 2000 à 2005, le brut mensuel suit la garantie mensuelle de rémunération, interpolée de
169 h à 151,67 h [H] ; l'oublier crée une fausse chute de 300 € en 2000. CICE déduit en 2013-2018.

Imputation des allègements [H] : d'abord aux cotisations non contributives (famille ; maladie à partir de 1995 ; CSA et
FNAL à partir de 2015 ; chômage pour un quart en 2019, son entrée datant d'octobre, en entier ensuite), le reste à la
vieillesse de base (à partir de 1996), puis à la retraite complémentaire (à partir de 2019), dans la limite de chaque
cotisation. Au SMIC en 2019 : retraite 204 €, CSG-CRDS 172 €, autres 96 €, allègements imputés 518 € par mois. Ce
montant ne compte que ce qui est retiré du barème Insee CP2 : la baisse de 6 points de maladie, de 1,8 point de famille et
la part accidents du travail le portent vers 665 € (ordre de grandeur, non rapproché du PLFSS).

Lecture : le coût mensuel du SMIC (euros de 2026) baisse de 2 057 € en 1993 à 1 898 € en 2019, mais c'est l'effet du passage
de 169 h à 151,67 h par mois (35 heures) ; par heure, il passe de 12,17 € à 12,51 €. Impôt sur le revenu au SMIC : nul chaque année de 2002
à 2020, sauf 2011 (77 € dans l'année) et 2012 (114 €) ; non reconstitué avant 2002 (le SMIC devient sans doute imposable
à la fin des années 1960 ou au début des années 1970, non vérifié). Non représentés : prime pour l'emploi (environ 440 à
950 € par an au SMIC temps plein selon les années) et prime d'activité (environ 240 € par mois en 2019, DREES), qui
réduisent le prélèvement net au SMIC.

## Allemagne et comparaison France-Allemagne

Voir `allemagne/README.md` ; figure `sorties/cout_employeur_france_allemagne.png` (`figure_fr_de.py`).
