# Graphique 1 de S. Catherine refait pour l'Allemagne (décembre 2026)

Coût employeur mensuel d'un salarié allemand à temps plein, en euros de 2026, de 1951 à 2025, décomposé en salaire net
après impôt / impôt sur le revenu (Lohnsteuer et Soli) / cotisations retraite (salarié et employeur) / autres
cotisations (maladie, chômage, dépendance). Deux niveaux : salaire moyen à temps plein, et 40 % de ce salaire (le
Mindestlohn à temps plein, depuis 2015, en vaut 36 à 41 %). Figure : `../sorties/cout_employeur_france_allemagne.png`.

Depuis `fiscalite/` :

    python3 catherine/allemagne/reconstitution_de.py   # sorties/reconstitution_de.csv, sorties/controle_bmf.csv
    python3 catherine/figure_fr_de.py                  # figure France-Allemagne
    python3 catherine/allemagne/impot_de.py            # tableau de validation de l'impôt

## Données

- Salaire : Destatis, salaire brut mensuel moyen des salariés à temps plein, ancienne Allemagne de l'Ouest, série longue
  1913-2025 hors primes (`donnees/destatis_vollzeit.csv`, tiré de `lange-reihe-frueheres-bundesgebiet-1913.html`).
  Annuel = 12 × mensuel × 1,09 pour les primes [H] : le salaire moyen OCDE (temps plein, primes comprises) vaut en
  moyenne 1,095 fois douze mois de la série Destatis Allemagne entière sur 2000-2021 (`donnees/ocde_taxing_wages_*`).
  Bris de série Destatis entre 2021 et 2022 (nouvelle enquête). L'Ouest est environ 3 % au-dessus de l'Allemagne entière.
- Cotisations : `parametres_de.py`, chaque valeur sourcée. Taux annuels depuis 1990 et points quinquennaux 1957-1985 :
  Deutsche Rentenversicherung, *Rentenversicherung in Zeitreihen 2026* (extraits dans `donnees/drv_*.txt`) ; tables
  annuelles de Wikipédia (de) recoupées aux points DRV. Taux maladie moyen y compris cotisation spéciale de 0,9 point
  (2005-2014, salarié seul) et Zusatzbeitrag moyen effectif (salarié seul 2015-2018, partagé depuis 2019) ; supplément
  dépendance des sans-enfant (salarié). Plafonds Ouest. Hors accidents du travail et prélèvements U1-U3 (le graphique
  français exclut aussi les accidents du travail).
- Impôt : `impot_de.py` (barèmes § 32a EStG 1958-2025 d'après la *Tarifhistorie* du calculateur BMF, barèmes 1951-1957
  d'après le Bundestag et Wikipédia ; forfaits et déductions de cotisations de chaque époque ; Soli). Sans impôt
  d'Église, Notopfer Berlin (années 1950), Ergänzungsabgabe et Stabilitätszuschlag (années 1960-1970).
- Prix : Destatis, indice des prix ouest-allemand 1948-1991, IPC Allemagne 1991-2022, puis +5,9 % (2023), +2,2 %
  (2024), +2,2 % (2025), +2,0 % (2026, [H]).

## Contrôles

- Cas-type du BMF (*Datensammlung zur Steuerpolitik*, via bpb.de : célibataire au salaire moyen de comptabilité
  nationale) recalculé avec nos paramètres (`sorties/controle_bmf.csv`) : cotisations salariales à 0,1-0,2 point du
  brut près de 1960 à 2022, sauf 2007 (21,0 % contre 20,3 %) et 2008 (20,6 % contre 20,2 %), écart non expliqué ; impôt
  à 0,1 point près de 1990 à 2021, 0,3 à 0,5 point de moins en 1970, 1980 et 2022.
- OCDE *Taxing Wages*, célibataire au salaire moyen : coin fiscal (en % du coût du travail) 52,9 % en 2000 et 49,3 % en
  2019, contre 53,0 % et 49,7 % ici (salaire de l'Ouest, un peu plus élevé).

## Hypothèses et points faibles

- [M] (de mémoire, encadrés par les points DRV quinquennaux mais non vérifiés sur un texte) : taux de chômage annuels
  1950-1956, 1962-1963, 1972-1974, 1976-1984, 1986-1989 ; plafond maladie 1950-1957. [H] : plafond maladie 1966-1969
  (900 DM), plafond chômage 1958-1969 hors années DRV, taux maladie 1950 (6 %, lu en extrait) et 1966-1969 (maintenu au
  niveau de 1965). Effets : quelques dizaines d'euros par mois au plus.
- Le salaire moyen à temps plein dépasse le plafond maladie dans la seconde moitié des années 1960 : la cotisation
  maladie y est plafonnée.
- La baisse du taux maladie en 1970 vient du transfert au patron du maintien du salaire des ouvriers malades
  (Lohnfortzahlung) : ce coût sort des cotisations sans disparaître du coût du travail.
- 40 % du salaire moyen : en 2023, ce salaire tombe juste sous la borne haute de l'Übergangsbereich (2 000 € par mois),
  où les cotisations salariales sont réduites ; non modélisé (effet de l'ordre de 10 € par mois).

## Travaux existants (recherche de décembre 2026)

Personne n'a publié ce graphique pour l'Allemagne sur longue période. Les plus proches : BMF, *Datensammlung zur
Steuerpolitik* (célibataire au salaire moyen, 1960-2022, impôt et cotisations salariales seulement) ; Sachverständigenrat,
*Frühjahrsgutachten 2026*, chap. 2, Abb. 37 (bandes empilées impôt / cotisations salarié / employeur, 2000-2024, données
OCDE) ; DIW Wochenbericht 33/2009 (agrégats de comptabilité nationale 1970-2008) ; IW Köln (impôt seul, quelques
années depuis 1965). Comparaisons France-Allemagne : Cour des comptes 2011, DG Trésor 2012 (une année), Fipeco (OCDE).
