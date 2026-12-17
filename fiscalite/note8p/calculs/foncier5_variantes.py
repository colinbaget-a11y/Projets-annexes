"""Foncier, variantes demandées par l'auteur le 16/12/2026 (note8p/LISTE_A_CHIFFRER.md, lignes 2 à 5).

Lancer depuis fiscalite/ : python3 note8p/calculs/foncier5_variantes.py  -> sorties/foncier5.json + foncier5.md

Même modèle que foncier3_calculs.py (architecture B : taxe communale à double taux + taxe nationale sur le seul sol),
mêmes données et mêmes hypothèses de trajectoire, avec trois changements demandés :
  1. baisse des droits de mutation de 50 % à 100 % (et non plus 50 % seulement) ;
  2. pour chaque baisse, montant de taxe sur le sol qui la finance exactement à terme ;
  3. scénario central sans déductibilité de la taxe sur le sol (IS, revenus fonciers) ; déductibilité en variante.
Départ en 2028 (convention de l'auteur), trois paliers égaux : 2028, 2029, 2030. Md€ de 2025, années de caisse.
Les hausses par logement des propriétaires occupants et des bailleurs (report de paiement, déductibilité des bailleurs)
sont interpolées linéairement entre les scénarios B de foncier3.json (relation quasi linéaire, vérifiée : écart < 0,01).
"""
import contextlib
import io
import json
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent
N8 = ICI.parent
OUT = N8 / "sorties"
sys.path[:0] = [str(ICI), str(N8.parent / "foncier")]
_GARDE = {f: f.read_bytes() for f in OUT.glob("foncier.*") if f.is_file()}
with contextlib.redirect_stdout(io.StringIO()):
    import foncier_calculs as fc  # noqa: E402
for _f, _b in _GARDE.items():   # l'import réécrit foncier.json (bruit d'arrondi) : on rétablit
    _f.write_bytes(_b)

F3 = json.loads((OUT / "foncier3.json").read_text(encoding="utf-8"))
PARTS = F3["parts_recette_nationale"]
import dmto_cycle  # noqa: E402
D_FR, T, K, R = fc.D_FR * dmto_cycle.coefficient(fc.RAP_PERM)[0], fc.T, fc.K, 0.03   # moyenne de cycle (17/12/2026)
SOL, BATI, REC_COMM, NLOG, CHAMP = fc.SOL_TOT, fc.BATI_TOT, fc.REC_COMM, fc.NLOG, fc.PART_CHAMP
PHI, I_REP, H_REP, ELIG, RECOURS, DED_IS, DED_BAIL = (fc.PHI, fc.I_REP, fc.H_REP, fc.ELIG, fc.RECOURS,
                                                       fc.DED_IS, fc.DED_BAIL)
ANS = list(range(2027, 2041))
# Montants en Md€ de 2025 (divisés par 1,03 par an) : une créance qui porte un intérêt nominal de 3 % reste constante
# dans cette unité ; le facteur d'intérêt du report est donc (1 + intérêt nominal) / (1 + croissance nominale) = 1.
FAC_REP = (1 + I_REP) / (1 + json.loads((N8 / "parametres.json").read_text(encoding="utf-8"))["croissance_nominale"])
DEBUT, N = json.loads((N8 / "parametres.json").read_text(encoding="utf-8")).get("annee_depart_reformes", 2028), 3

# hausses (Md€) des propriétaires occupants et des bailleurs en fonction de E, architecture B (foncier3.json)
_sc = [v for k, v in F3["scenarios"].items() if k.startswith("B_")]
_E = np.array([v["E"] for v in _sc])
PO = np.polyfit(_E, [v["logements"]["hausse_po_fr"] for v in _sc], 1)
BAIL = np.polyfit(_E, [v["logements"]["hausse_bailleurs_fr"] for v in _sc], 1)
ECART = max(abs(np.polyval(PO, v["E"]) - v["logements"]["hausse_po_fr"]) for v in _sc)


def trajectoire(E, x, deduc):
    """x = part des droits supprimée (0,5 à 1). Reprend foncier3_calculs.trajectoire avec x au lieu de 1/2."""
    pas = {a: min(max(a - DEBUT + 1, 0), N) / N for a in ANS}
    tx = {a: T * (1 - x * pas[a]) for a in ANS}
    tx[ANS[0] - 1] = T
    po, bail = max(np.polyval(PO, E), 0), max(np.polyval(BAIL, E), 0)
    out, stock = {}, 0.0
    for a in ANS:
        f = pas[a]
        tf, dm = E * f, -x * D_FR * f
        d_suiv = 100 * (tx[a] - tx[a + 1]) if a + 1 in tx else 0.0
        d_pts = 100 * (tx[a - 1] - tx[a])
        cal = -PHI * d_suiv * D_FR * tx[a] / T + PHI * d_pts * D_FR * tx[a] / T
        nouveau = ELIG * RECOURS * po * f
        remb = H_REP * stock * FAC_REP
        stock = stock * FAC_REP + nouveau - remb
        rep = -(nouveau - remb)
        ded = -pas.get(a - 1, 0.0) * (DED_IS * E * PARTS["B"]["entr_is"] + DED_BAIL * bail) if deduc else 0.0
        out[a] = dict(taxe_sol=tf, dmto=dm, calendrier_ventes=cal, report_paiement=rep, deductibilite=ded,
                      net=tf + dm + cal + rep + ded)
    return out


def taux_sol(E):
    """Taux national sur le sol après capitalisation (κ = 0, r = 3 %), comme foncier3."""
    return 100 * E / (SOL - E / R)


def e_neutre(x, deduc):
    """Taxe sur le sol qui annule le solde net en 2040 (régime permanent)."""
    lo, hi = 0.0, 40.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if trajectoire(m, x, deduc)[2040]["net"] < 0 else (lo, m)
    return (lo + hi) / 2


def moyenne_logement(E):
    return E * 1e9 * PARTS["B"]["men_log"] * CHAMP / NLOG


res = {"conventions": "Md€ de 2025, années de caisse ; départ 2028, trois paliers (2028, 2029, 2030) ; "
                      "architecture B ; capitalisation κ = 0, r = 3 % ; + = recette publique en plus",
       "dmto_modele": D_FR, "ecart_interpolation": ECART, "variantes": {}, "communal": {}}
L = ["# Foncier : variantes du 16/12/2026", "",
     f"Droits de mutation pris en compte : {D_FR:.2f} Md€ (part départementale et communale, taux de"
     f" {100*T:.2f} %, moyenne de cycle, parametres.json foncier.dmto_cycle). Départ en 2028, trois paliers égaux. Md€ de 2025.", "",
     "## Baisse des droits et taxe sur le sol qui la finance (scénario central : sans déductibilité)", "",
     "| Baisse des droits | Coût | Taxe sur le sol qui finance | Taux sur le sol | Hausse moyenne par logement"
     " | Solde 2032 | Solde à terme | Avec déductibilité : taxe nécessaire (taux) |",
     "|---|---|---|---|---|---|---|---|"]
for x in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
    E = e_neutre(x, False)
    Ed = e_neutre(x, True)
    tr = trajectoire(E, x, False)
    res["variantes"][f"{int(100*x)}"] = dict(
        cout_dmto=x * D_FR, E=E, taux_sol=taux_sol(E), moyenne_logement=moyenne_logement(E),
        E_avec_deductibilite=Ed, taux_avec_deductibilite=taux_sol(Ed),
        annuel={a: {k: round(v, 3) for k, v in d.items()} for a, d in tr.items()})
    L.append(f"| −{100*x:.0f} % | −{x*D_FR:.1f} | {E:.1f} | {taux_sol(E):.3f} % | +{moyenne_logement(E):.0f} €"
             f" | {tr[2032]['net']:+.1f} | {tr[2040]['net']:+.1f} | {Ed:.1f} ({taux_sol(Ed):.3f} %) |")

# référence : la note du 18/11 (−50 %, 15 Md€)
ref, refd = trajectoire(15.0, 0.5, False), trajectoire(15.0, 0.5, True)
res["reference_15"] = dict(sans_deduc={a: round(v["net"], 3) for a, v in ref.items()},
                           avec_deduc={a: round(v["net"], 3) for a, v in refd.items()}, taux_sol=taux_sol(15.0))
L += ["", f"Repère, note du 18/11 (−50 %, taxe de 15 Md€, taux {taux_sol(15):.3f} %) : solde à terme"
          f" {ref[2040]['net']:+.1f} sans déductibilité, {refd[2040]['net']:+.1f} avec ; en 2032"
          f" {ref[2032]['net']:+.1f} et {refd[2032]['net']:+.1f}.", "",
      "Détail de la ligne −50 % (solde net, Md€) :", ""]
d50 = res["variantes"]["50"]["annuel"]
L.append("| Année | " + " | ".join(str(a) for a in (2028, 2029, 2030, 2031, 2032, 2035, 2040)) + " |")
L.append("|---" * 8 + "|")
for k in ("taxe_sol", "dmto", "calendrier_ventes", "report_paiement", "net"):
    L.append(f"| {k} | " + " | ".join(f"{d50[a][k]:+.2f}" for a in (2028, 2029, 2030, 2031, 2032, 2035, 2040)) + " |")

# taxe communale : options de rendement (en plus de la taxe nationale de la variante −50 %)
E50 = res["variantes"]["50"]["E"]
s1 = SOL - E50 / R
L += ["", "## Taxe communale sur la valeur de marché : options de rendement", "",
      f"Taxe nationale de la variante −50 % ({E50:.1f} Md€) en place. Recette communale actuelle sur le champ :"
      f" {REC_COMM:.1f} Md€. Taux moyens, sol taxé quatre fois plus que le bâti, sans capitalisation de la hausse"
      " communale.", "",
      "| Rendement communal en plus | Taux moyen sur le sol | Taux moyen sur le bâti | Hausse moyenne par logement |",
      "|---|---|---|---|"]
pa = (fc.SOL_BATI["S14"] + fc.BATI["S14"] / K) / sum(fc.SOL[s] + fc.BATI[s] / K for s in fc.PRIV)
for dlt in (0.0, 2.5, 5.0, 10.0):
    tc = (REC_COMM + dlt) / (s1 + BATI / K)
    moy = dlt * 1e9 * pa * CHAMP / NLOG
    res["communal"][f"{dlt:g}"] = dict(taux_sol=100 * tc, taux_bati=100 * tc / K, moyenne_logement=moy)
    L.append(f"| +{dlt:g} Md€ | {100*tc:.3f} % | {100*tc/K:.3f} % | +{moy:.0f} € |")

(OUT / "foncier5.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
(OUT / "foncier5.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
print(f"\n[contrôle] écart maximal d'interpolation des hausses PO : {ECART:.4f} Md€")
