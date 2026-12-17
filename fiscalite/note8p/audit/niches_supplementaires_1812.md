# Niches supplémentaires à supprimer (choix des auteurs du 18/12/2026) : coûts relevés

**Intégré dans la chaîne le 18/12/2026** (`parametres.json:niches_1812`, `bouclage4.py`, `ircsg4_donnees.py`), avec le
recalage du barème (écart inexpliqué réintégré) : premier taux 1,29 %, solde +9,1 Md€ en 2032 et +13,3 Md€ en 2040.

Sources :

- Voies et moyens, tome II, PLF 2027 : réalisé 2025, prévisions 2026 et 2027 ; norme de référence : barème de l'IR.
- CCSS, octobre 2026, tableau 4 du chapitre sur les recettes : exonérations de cotisations.

Montants en Md€.

| Niche | Code | 2025 | 2026 | 2027 | Bloc | Effet retenu |
|---|---|---|---|---|---|---|
| Apprentis et stagiaires | 120109 | 0,696 | 0,702 | 0,717 | IR (neutre) | baisse du barème |
| Titres-restaurant | 120111 | 0,496 | 0,528 | 0,528 | IR | idem |
| Prise en charge du transport | 120113 | 0,227 | 0,233 | 0,243 | IR | idem |
| Chèques-vacances | 120112 | 0,088 | 0,089 | 0,088 | IR | idem |
| **Sous-total, avantages salariaux** | | **1,507** | | **1,576** | | environ −0,12 point sur le barème (13,1 Md€ par point) |
| Heures sup., exonération des cotisations salariales | CCSS | 2,351 | 2,384 | 2,453 | solde | brut ; compensée par l'État depuis 2026 |
| Heures sup., déduction patronale (non retenue) | CCSS | 0,834 | 0,962 | 0,958 | | pour mémoire |
| Tiers restant du CIR | 200302 | 7,273 au total | | | solde | 2,6 × 0,8 = 2,1 à partir de 2032 : variante existante (`bouclage4.py:51`) |
| Crédit investissements productifs outre-mer | 210325 | 0,366 | 0,347 | 0,347 | solde (IS) | |
| Crédit logement social outre-mer | 320136 | 0,157 | 0,168 | 0,168 | solde (IS) | |
| Abattement bénéfices DOM | 210322 | 0,126 | 0,137 | 0,137 | solde (IS) | |
| **Sous-total, outre-mer IS** | | **0,649** | | **0,652** | | |
| Assurance-vie | 140119 | 0,584 | 0,584 | 0,574 | solde (épargne) | fiabilité « ordre de grandeur » |
| Livret A | 140102 | 1,045 | 0,785 | 0,584 | solde | |
| Livret bleu | 140103 | 0,085 | 0,062 | 0,045 | solde | |
| LDDS | 140104 | 0,427 | 0,324 | 0,243 | solde | |
| LEP | 140105 | 0,149 | 0,109 | 0,088 | solde | |
| Livret jeune | 140106 | 0,012 | 0,010 | 0,009 | solde | |
| Épargne logement | 140101 | 0,331 | 0,232 | 0,158 | solde | |
| **Sous-total, livrets et épargne logement** | | **2,049** | | **1,127** | | la baisse suit celle du taux du livret A |

## Non retenus faute de chiffre

**Micro-régimes.** Les abattements forfaitaires (micro-BIC, micro-BNC, micro-foncier) ne sont pas des dépenses
fiscales au sens des Voies et moyens. Aucun coût officiel n'a été trouvé.

**Amortissement en location meublée non professionnelle (LMNP).**

- Le chiffre de 353 M€ net est attribué par la presse spécialisée au rapport d'information AN n° 3056 du 08/07/2026.
- Il n'a pas été vérifié : le rapport n'a pas pu être ouvert.
- Le PLF 2027 proposerait un plafonnement, non vérifié.

**Assurance-vie, droits de succession.** Les avantages en droits de succession (art. 990 I et 757 B du CGI) ne sont
pas comptés comme dépenses fiscales par les Voies et moyens.

## Limites

- Les coûts des Voies et moyens sont mesurés contre le barème de l'IR et sont statiques.
- Ils ne comptent pas l'exonération de CSG et de prélèvements sociaux :
  - des livrets ;
  - en partie, des avantages salariaux (non vérifié par dispositif).
- Supprimer l'exonération des cotisations des heures sup. réduit l'assiette du nouvel impôt, qui frappe le revenu
  après cotisations. Hypothèse : taux marginal d'environ 20 %, soit un effet de −0,5 Md€. Gain net ≈ 1,9 Md€.

## Boîte à brevets

La boîte à brevets reste gardée, puisqu'elle n'a pas été choisie. `sorties/is3.json` porte pourtant la décision
« supprimer » alors qu'elle est hors du solde : il faut corriger l'étiquette.
