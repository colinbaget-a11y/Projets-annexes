# Audit des chiffrages de la note « Taxer mieux plutôt que davantage » (16/12/2026)

Périmètre confirmé par l'auteur le 16/12/2026 : fusion IR-CSG, PFU ramené à 30 %, fiscalité foncière, IS (déduction
immédiate, fin du taux réduit et des crédits culture, déficits revalorisés). Rien d'autre (ni assiette ou progressivité
de l'IS, ni impôts de production, ni interactions avec les mesures de Corentin).

Trois audits en lecture seule, un par bloc, puis passage du PFU à 30 % dans le scénario central (fait). [V] vérifié
dans les fichiers ou sur une source officielle ; [S] supposé ou non vérifiable.

## 1. Le chiffrage de chaque réforme en une ou deux phrases

**Nouvel impôt sur le revenu (neutre).** Il remplace les 224 Md€ que l'IR au barème (82,1), la CSG (134,7) et la CRDS
(7,6) prélèvent en 2025 sur les salaires, pensions, allocations chômage, bénéfices des indépendants et loyers ; les
quelque 35 Md€ restants (IR et prélèvements sociaux des revenus au PFU, CSG hors déclaration) ne bougent pas. La fin des
niches, des abattements et des quotients élargit l'assiette de 110 Md€, rendus par la baisse des taux (94) et la
franchise de 4 700 € par enfant (15). [V]

**PFU ramené à 30 % (−1,2 Md€).** On annule la hausse de 1,4 point de CSG sur les revenus du capital de 2026 :
1,4 % × 82 Md€ de dividendes, intérêts et plus-values imposés au PFU = 1,15 Md€, confirmé par le rendement constaté de la
hausse (1,2 à 1,3 Md€, Sénat). La hausse épargnait déjà revenus fonciers, plus-values immobilières, assurance-vie, PEL
et CEL (service-public F2329). [V]

**Fiscalité foncière (+5,2 Md€ en 2032, +5,4 à terme).** 0,24 % × 6 156 Md€ de valeur du sol privé (terrains des
ménages, sociétés et associations, hors administrations et terres agricoles, après la baisse de 7,5 % que la taxe
provoque) = 15 Md€ ; diviser par deux les droits de mutation (16,1 Md€ au taux permanent, 2,8 Md€ par point) coûte 8,1 ;
la déductibilité de la taxe (IS, revenus fonciers) coûte 1,3 et le report de paiement 0,25 à 0,5. [V]

**IS (−5,7 Md€ en 2032, −0,1 à terme).** Fin du taux réduit : 10 points × 30,6 Md€ de bénéfices à 15 % = 3,1 Md€
mécaniques, 2,0 retenus (coût officiel ramené à 10 points). Déduction immédiate : 25 % × 75 % (part imposable) × 84 Md€
d'équipements × 8 % (gain de trésorerie) ≈ 1,5 Md€ par an en régime établi, mais bien davantage pendant la transition.
Déficits : 25 % × 32 Md€ imputés par an × 14 % de revalorisation = 1,1 Md€. [V pour l'arithmétique ; 32 Md€ et 75 %
sont des hypothèses]

## 2. Problèmes trouvés, par gravité

### Graves (changent un chiffre affiché ou induisent en erreur)

1. **Tableau 1, ligne IR-CSG.** Elle affiche 260,2 Md€ « fusionnés » (tout l'IR, toute la CSG, toute la CRDS), en dur dans
   `tableaux_v7.py`. Environ 35 Md€ restent hors du nouvel impôt (CSG et CRDS sur le capital et hors déclaration 23,6 ;
   IR et contributions hors barème 10,8, dont 8,4 au PFU). À scinder en « fusionné 224,3 » et « inchangé ».
2. **Revenus du capital dans la base du nouvel impôt : 46 Md€ de loyers.** Revenus fonciers 28,3, location meublée
   (BIC non professionnels) 12,1, BNC non professionnels 5,8. Leur CSG et CRDS sont fusionnées, seul le prélèvement de
   solidarité de 7,5 % reste. C'est cohérent avec la règle « tout ce qui est au barème, rien de ce qui est au PFU », pas
   avec « aucun revenu du capital ». **Décision de l'auteur.**
3. **Calendrier de la déduction immédiate contradictoire.** Tableau 4 et JSON : 100 % dès 2032. Texte de 3.3 : 50 %
   « dans un premier temps ». Annexe D, `is4.md` et annexe F : 75 % en 2033, 100 % en 2036. La colonne « 2032 » compte
   les encaissements (exercice 2031) : le pic arrive en 2033 (−14,1 Md€ pour la seule déduction).
4. **Annexe B (IR-CSG) en partie périmée.** Franchise de 6 000 € (au lieu de 4 700), décomposition v7 (barème −100,6,
   franchise −18,4), « financement externe » de 5,9 Md€ et paliers jusqu'en 2040, alors que la refonte est neutre.
5. **Deux chiffres faux dans le texte de 3.1.**
   - Pensions : « 9,9 Md€, 690 € par foyer retraité » est la hausse nette payée par les retraités, niches comprises.
     L'alignement lui-même rapporte 15,6 (tableau 2).
   - Forfait de 500 € : « plus de 11 Md€ par rapport au maintien des frais réels » est mesuré contre un forfait de 10 %
     supprimé où les frais réels déclarés doubleraient. Par rapport aux frais réels actuels, c'est environ 6 Md€.
6. **Baisse du taux d'IS à 22,5 % : trois valeurs.** Note 6,3, annexe D 7,5, figure 6,5. Juste : 2,5 × 256,8 = 6,4 Md€
   (le 6,3 vient d'une double déflation dans `is4_figure_g7.py`).
7. **Droits de mutation.** Le 16,1 vient de l'OFGL (16,7 × 0,9655), alors que le tableau 1 affiche 17,7 (Insee) et
   impute l'écart de 1,6 à la majoration temporaire, qui ne pèse que 0,6. Il reste 0,95 Md€ d'écart Insee/OFGL inexpliqué.
   Statut « OBS » à corriger en « DED ».

### Moyens

8. **HLM.** Les bailleurs sociaux paient environ 1,4 Md€ de taxe sur le sol sans que la note le dise. Les exonérer
   relèverait le taux d'environ 0,02 point.
9. **Effets de second tour non comptés (−0,2 à −0,8 Md€).** La baisse des valeurs réduit l'assiette des droits de
   mutation restants, des droits de succession et de l'IFI. La règle de prudence demande de les mettre au central.
10. **CRDS.** Son extinction en droit actuel (fin 2033 [S], date à vérifier sur la loi organique) n'est pas traitée. Si
    elle tient, la colonne « à terme » n'est plus neutre (7,6 Md€ de CRDS sur le périmètre).
11. **Option pour le barème des revenus mobiliers (case 2OP, 2,5 millions de foyers).** Ces revenus sont exclus de
    l'assiette, mais leur impôt est compté dans les 82,1 du barème. Montant non connu.
12. **Taux réduit d'IS.** Décote implicite d'un tiers, alors que la note du tableau 4 dit 10 à 25 % ; statut CAL et non
    DED.
13. **PFU à 25 %.** Le statique (5,2) est surestimé : il oublie les foyers qui optent pour le barème et la contribution
    différentielle sur les hauts revenus, qui reprend 0,7 à 1,1 Md€. Par ailleurs, l'annexe E (PFU) est restée sur une
    assiette de 67 Md€.
14. **Report de paiement de la taxe sur le sol.** En comptabilité nationale, c'est probablement un prêt : il touche le
    solde mais pas les prélèvements obligatoires.

### Mineurs

- **Libellés.** « Taxe foncière communale 44,2 » désigne la TFPB et la TFNB de tout le bloc communal, hors TEOM et CFE.
  Le tableau 3 est en B_E15, l'en-tête de `note.tex` et `foncier4.md` en B_E10.
- **Chiffres arrondis.**
  - Baisse du patrimoine : « environ 2 % », contre 2,4 % au central.
  - « 0,05 point ≈ 3 Md€ » : c'est 2,9 en brut et 2,6 en net.
  - Crédits culture : +0,5 dès 2032.
- **Valeurs v5/v7 restées dans l'annexe B.** Julie (1 111 au lieu de 1 108), conjoint (3,8 au lieu de 4,0 %),
  progressivité (28,4 au lieu de 28,3), Girardin compté en recette dans le tableau de travail.
- **Annexe F (bouclage).** Prose périmée : euros de 2026, « solde d'au moins 0,58 chaque année ».

## 3. Changement fait le 16/12/2026 : PFU à 30 %

`pfu_options.py` (30 % = 1,2 Md€, fourchette 1,1 à 1,3), ligne `pfu_30` dans `bouclage4.py`, tableaux 1 et 5, figure
du bilan, annexe F, texte de la note (essentiel, sections 1, 2 et 3.4).

| | Avant | Après |
|---|---:|---:|
| Solde 2032 | −0,6 | −1,8 |
| Solde à terme | +5,3 | +4,1 |
| Pire année (2033) | −7,7 | −8,9 |
| Creux du solde cumulé depuis 2028 | −2,8 | −12,4 (2035) |
| Solde cumulé redevient positif | 2037 | 2040 |
| Prélèvements obligatoires à terme | +0,2 pt | +0,1 pt |

Taux cumulé IS + PFU : 47,5 %.
