"""IR-CSG, variantes demandées par l'auteur le 16/12/2026 (note8p/LISTE_A_CHIFFRER.md, ligne 1).

Lancer depuis fiscalite/ : python3 note8p/calculs/ircsg8_variantes.py  -> sorties/ircsg8.json + ircsg8.md
(après ircsg4_modele.py ; le script le réimporte, sans rien écrire de ses sorties).

Trois interrupteurs, huit combinaisons, chacune à recettes constantes (même recette à tenir que le barème final) :
  - franchise par enfant (montant de parametres.json) : avec / sans ;
  - forfait de 500 € (remplace la CSG déductible et l'abattement de 10 % des actifs) : avec / sans (rien n'est déduit) ;
  - quotient familial pour les enfants, appliqué à l'impôt individuel, sur l'assiette élargie du nouvel impôt : avec /
    sans. Règles du droit actuel (synthese/modele_purs.py) : une demi-part par enfant pour le parent au revenu le plus
    élevé (une part entière pour le premier enfant d'un parent isolé), avantage plafonné à 1 807 € par demi-part
    (4 262 € pour la part du parent isolé). Pas de quotient conjugal : l'impôt reste individuel, comme dans la note.
Pour chaque combinaison : coût statique de l'écart avec le scénario central (barème central inchangé), puis barème
recalé (même déplacement que l'arbitrage final « bas et milieu », poids 1/1/1/1/0,5/0, le plafond de 48 % ne bouge pas).
"""
import contextlib
import io
import json
import sys
from itertools import product
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
_GARDE = {f: f.read_bytes() for f in (ICI.parent / "sorties").glob("ircsg4*") if f.is_file()}
with contextlib.redirect_stdout(io.StringIO()):
    import ircsg4_modele as V  # noqa: E402  (scénario central : barème V.S, options V.O)
for _f, _b in _GARDE.items():   # l'import réécrit ircsg4.json sans les cas-types (ircsg4_cas.py) : on rétablit
    _f.write_bytes(_b)

N, R, M = V.N, V.R, V.M
PM = R.M                        # synthese/modele_purs (paramètres du droit actuel)
PLAF, PLAF_ISOL = PM.P.PLAF, PM.P.PLAF_ISOL
FE = N.FE_DEFAUT
_IND = R.impot_adultes          # règle individuelle de la note (franchise)


def impot_qf(tm, T, o, zs, ls, ps_, kids):
    """Impôt individuel ; si o['qf'] et des enfants : quotient familial plafonné chez le parent au revenu le plus élevé."""
    imp, mg, tax = _IND(tm, T, o, zs, ls, ps_, kids)
    if not (o.get("qf") and kids):
        return imp, mg, tax
    haut = np.argmax(np.vstack(zs), axis=0) if len(zs) == 2 else np.zeros(len(np.atleast_1d(zs[0])), int)
    seul = len(zs) == 1
    parts = 1.0 + (1.0 + 0.5 * (kids - 1) if seul else 0.5 * kids)
    cap = (PLAF_ISOL + 2 * PLAF * 0.5 * (kids - 1)) if seul else 2 * PLAF * 0.5 * kids
    th = sum(np.where(haut == k, t, 0.0) for k, t in enumerate(tax))
    i1, i0 = parts * T(th / parts), T(th)
    gain = np.minimum(i0 - i1, cap)
    return imp - gain, mg, tax


M.impot_adultes = impot_qf      # M.recette passe désormais par cette règle (sans effet si o['qf'] est faux)
DED_FORFAIT = M.DED_PER.copy()  # assiette centrale (épargne retraite + forfait de 500 €)
DED_SANS = N.DED_PER0.copy()    # sans forfait : seule l'épargne retraite reste déductible
W = V.W_BM
TT = np.array(V.TT)
CIBLE = float(N.recette(V.S, V.O))   # recette du scénario central = recette à tenir


def regle(franchise, forfait, qf):
    o = N.options(fe=FE if franchise else 0.0)
    o["qf"] = qf
    M.DED_PER = DED_FORFAIT if forfait else DED_SANS
    return o


def bm(e):
    return N.continu(V.P_FIN, list(TT - e * W))


res, md = {}, []
for fr, fo, qf in product((True, False), (True, False), (False, True)):
    o = regle(fr, fo, qf)
    rec = float(N.recette(V.S, o))
    lo, hi = -0.10, 0.10
    for _ in range(45):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if N.recette(bm(m), o) > CIBLE else (lo, m)
    e = (lo + hi) / 2
    taux = [round(100 * x, 2) for x in (TT - e * W)]
    nom = f"franchise_{'oui' if fr else 'non'}__forfait_{'oui' if fo else 'non'}__qf_{'oui' if qf else 'non'}"
    res[nom] = dict(franchise=fr, forfait=fo, quotient_familial=qf, recette_bareme_central=rec,
                    cout_statique=CIBLE - rec, deplacement_points=-100 * e, taux=taux)
    md.append(f"| {'oui' if fr else 'non'} | {'oui' if fo else 'non'} | {'oui' if qf else 'non'} | {CIBLE - rec:+.1f}"
              f" | {-100*e:+.2f} | {' / '.join(f'{t:.1f}' for t in taux[:5])} |")
regle(True, True, False)

entete = ["# IR-CSG : variantes du 16/12/2026 (Md€ de 2025, recettes constantes)", "",
          f"Scénario central : franchise de {FE:.0f} € par enfant, forfait de 500 €, pas de quotient familial ; recette"
          f" tenue {CIBLE:.1f} Md€ (champ du modèle). Points du barème : {' / '.join(f'{x:.0f}' for x in V.P_FIN[:5])}"
          f" € de revenu ; taux centraux {' / '.join(f'{100*t:.1f}' for t in TT[:5])} %, plafond 48 %.", "",
          "Coût : ce que la variante coûte (+) ou rapporte (−) au barème central. Déplacement : points de taux à ajouter"
          " (+) ou retirer (−) aux quatre premiers points du barème (moitié au cinquième) pour garder la recette.", "",
          "| Franchise | Forfait 500 € | Quotient familial | Coût (Md€) | Déplacement du barème (points) | Taux aux cinq"
          " premiers points (%) |", "|---|---|---|---|---|---|"]
(V.OUT / "ircsg8.json").write_text(json.dumps(dict(cible=CIBLE, franchise=FE, points=V.P_FIN, variantes=res),
                                              ensure_ascii=False, indent=1, default=float), encoding="utf-8")
(V.OUT / "ircsg8.md").write_text("\n".join(entete + md) + "\n", encoding="utf-8")
print("\n".join(entete + md))
