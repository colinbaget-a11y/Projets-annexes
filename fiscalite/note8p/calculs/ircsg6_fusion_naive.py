"""Fusion naïve de l'IR et de la CSG (contre-exemple de la figure 2). Lancer depuis fiscalite/ :
    python3 note8p/calculs/ircsg6_fusion_naive.py
Sortie : note8p/sorties/fusion_naive.json, lue par ircsg4_figures.py.

Définition : on garde l'impôt sur le revenu tel qu'il est (foyer, quotients conjugal et familial, décote, abattements de
10 % sur les salaires et les pensions, abattement des personnes âgées), on supprime la CSG et la CRDS (et donc leur
déductibilité) et on reporte leur recette sur le barème de l'IR, à recette totale égale. Deux variantes :
- « points » : le même nombre de points ajouté à chaque tranche imposée (la tranche à 0 % reste à 0 %) ;
- « proportionnelle » : tous les taux multipliés par le même facteur.
Champ : foyers du modèle (synthese/modele_purs.py), droit des revenus 2025 simulé sans niche (ircsg3_droit.py). Les
niches, qui rétrécissent l'assiette de l'IR, rendraient la hausse des taux plus forte encore.
L'ancienne courbe « fusion naïve » (barème de l'IR + 4,3 points) appliquait ce barème à une assiette déjà élargie (sans
abattements ni niches, impôt individuel) : elle mêlait la fusion et l'élargissement de l'assiette, qui seul fait baisser
les taux.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ircsg3_modele as N  # noqa: E402
import ircsg3_droit as DR  # noqa: E402
import ircsg3_cascade as C  # noqa: E402

M = N.M
T0 = DR.TAUX_IR.copy()


def taux(param, mode):
    return np.where(T0 > 0, T0 + param, 0.0) if mode == "points" else T0 * param


def totaux(param=None, mode="points"):
    """IR et CSG-CRDS simulés (Md€) ; param None : droit actuel ; sinon CSG supprimée, barème modifié."""
    if param is not None:
        DR.TAUX_IR = taux(param, mode)
    ir = cs = 0.0
    for nom, g, fam, w, parts, kids in M.TYPES:
        ad, fr, per = C._foyer(g, parts, {})
        ch = DR.charge(ad, kids, nom.startswith("parent_isole"), {} if param is None else dict(csg_ded=False),
                       frais_reels=fr, deduc=per)
        ir += (w * ch["ir"]).sum() / 1e9
        cs += (w * ch["csg"]).sum() / 1e9
    DR.TAUX_IR = T0.copy()
    return ir, cs


IR0, CS0 = totaux()
CIBLE = IR0 + CS0
out = dict(ir_actuel_Md=IR0, csg_crds_actuelle_Md=CS0, cible_Md=CIBLE, taux_actuels=list(T0), seuils=list(DR.SEUILS_IR))
for mode, lo, hi in (("points", 0.0, 0.6), ("proportionnelle", 1.0, 4.0)):
    for _ in range(40):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if totaux(m, mode)[0] < CIBLE else (lo, m)
    p = (lo + hi) / 2
    out[mode] = dict(parametre=p, taux=list(taux(p, mode)))
    print(f"{mode}: paramètre {p:.4f} ; taux {[round(100 * t, 1) for t in taux(p, mode)]}")
print(f"cible : IR {IR0:.1f} + CSG-CRDS {CS0:.1f} = {CIBLE:.1f} Md€ (droit actuel simulé sans niche)")
(N.SORTIES / "fusion_naive.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
