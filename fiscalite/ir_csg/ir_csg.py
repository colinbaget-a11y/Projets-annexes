"""
Fusion de l'IR et de la CSG : état des lieux 2000-2024 et barèmes à rendement constant.

Deux volets, un seul programme :
1. Séries : IR, CSG et CRDS en milliards et en points de PIB (comptabilité nationale,
   donnees/ntl_france.csv ; PIB : donnees/pib_france.json), élasticités apparentes au PIB
   année par année, résumées sur les périodes où les taux légaux n'ont pas changé.
2. Barèmes : distribution des foyers par tranche de revenu fiscal de référence (IRCOM, revenus
   2024, donnees/ircom_national_revenus2024.csv), assiette de type CSG reconstituée par tranche,
   charge actuelle IR + CSG par tranche, puis barèmes fusionnés calibrés pour rapporter autant.
   Effet mécanique, puis correction comportementale simple par l'élasticité du revenu imposable.

    python ir_csg/ir_csg.py        (depuis fiscalite/)

Sorties : ir_csg/sorties/*.csv et figures/ircsg_*.png.
"""
import json
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
RACINE = HERE.parent
sys.path.insert(0, str(RACINE))
from graphiques import (BLEU, OCRE, VERT, GRIS, INK, MUTED, OUT, fin, grille, plt,  # noqa: E402
                        titre)

SORTIES = HERE / ("sorties_prorata" if os.environ.get("SPLIT") == "prorata" else "sorties")
SORTIES.mkdir(exist_ok=True)

# ------------------------------------------------------------------ 1. séries
# Taux légaux de CSG (revenus d'activité ; pensions de retraite, taux plein ; patrimoine) et part
# de l'assiette retenue sur les revenus d'activité (abattement pour frais professionnels).
# Seules servent ici les dates de changement, pour isoler les périodes à taux constant.
REGIMES_CSG = [
    (1998, 2004, "7,5 % sur 95 % du salaire ; 6,2 % pensions ; 7,5 % patrimoine"),
    (2005, 2011, "7,5 % sur 97 % ; 6,6 % pensions ; 8,2 % patrimoine"),
    (2012, 2017, "7,5 % sur 98,25 % ; 6,6 % pensions ; 8,2 % patrimoine"),
    (2018, 2024, "9,2 % sur 98,25 % ; 8,3 % pensions (taux réduits) ; 9,9 % puis 9,2 % patrimoine"),
]
# Années où le barème ou l'assiette de l'IR a changé au point de fausser l'élasticité apparente.
REFORMES_IR = {
    2006: "réforme du barème (abattement de 20 % intégré, 5 tranches)",
    2007: "première année pleine du barème 2006",
    2012: "gel du barème, tranche à 45 %, contribution sur les hauts revenus",
    2013: "dividendes et intérêts au barème, plafond du quotient abaissé",
    2014: "gel partiel, plafond du quotient abaissé",
    2015: "suppression de la première tranche",
    2017: "réduction d'impôt pour les revenus modestes",
    2018: "prélèvement forfaitaire unique (PFU)",
    2019: "prélèvement à la source",
    2020: "baisse du taux de la première tranche (14 % à 11 %)",
    2023: "fin de la taxe d'habitation sans effet direct ; retour d'une inflation forte",
}


def series():
    d = pd.read_csv(RACINE / "donnees/ntl_france.csv")
    ans = [str(a) for a in range(1999, 2025)]
    lig = d[(d.sto == "D51M") & d.details.isin(["C03", "C04", "C07"])].set_index("details")
    s = lig[ans].T.astype(float) / 1000
    s = s.rename(columns={"C03": "crds", "C04": "csg", "C07": "ir"})
    s.index = s.index.astype(int)
    p = json.load(open(RACINE / "donnees/pib_france.json"))
    idx = p["dimension"]["time"]["category"]["index"]
    pib = {int(a): p["value"][str(i)] / 1000 for a, i in idx.items() if str(i) in p["value"]}
    s["pib"] = [pib[a] for a in s.index]
    for c in ("ir", "csg", "crds"):
        s[f"{c}_pct_pib"] = 100 * s[c] / s.pib
    # élasticité apparente : croissance des recettes / croissance du PIB nominal
    g = np.log(s).diff()
    s["elast_ir"] = g.ir / g.pib
    s["elast_csg"] = g.csg / g.pib
    s["croiss_pib"] = 100 * g.pib
    s = s.loc[2000:]
    s.round(4).to_csv(SORTIES / "series_ir_csg.csv")

    # élasticité moyenne sur les périodes calmes : pente de log(recette) sur log(PIB)
    def pente(y, ans_):
        x = np.log(s.loc[ans_, "pib"]); z = np.log(s.loc[ans_, y])
        return np.polyfit(x, z, 1)[0]
    res = []
    calme_csg = [list(range(2006, 2012)), list(range(2012, 2018)), list(range(2019, 2025))]
    for per in calme_csg:
        res.append(("CSG", f"{per[0]}-{per[-1]}", pente("csg", per), len(per)))
    calme_ir = [a for a in range(2000, 2025) if a not in REFORMES_IR]
    # l'IR suit le revenu de l'année précédente jusqu'en 2018 : on garde des paires d'années
    # consécutives sans réforme
    paires = [a for a in calme_ir if a - 1 in s.index and (a - 1) not in REFORMES_IR and a != 2020]
    e = s.loc[paires, "elast_ir"]
    res.append(("IR (années sans réforme, hors 2020)", ", ".join(map(str, paires)), e.median(), len(paires)))
    res.append(("IR (pente 2000-2024, réformes comprises)", "2000-2024", pente("ir", list(range(2000, 2025))), 25))
    res.append(("CSG (pente 2000-2024, hausses de taux comprises)", "2000-2024", pente("csg", list(range(2000, 2025))), 25))
    el = pd.DataFrame(res, columns=["recette", "periode", "elasticite", "n"])
    el.round(3).to_csv(SORTIES / "elasticites_pib.csv", index=False)
    return s, el


# ------------------------------------------------------------------ 2. distribution IRCOM
def bornes(t):
    t = t.replace(" ", " ").replace(" ", "")
    if t.startswith("Plusde"):
        return float(t[6:]), np.inf
    a, b = t.split("à")
    return float(a), float(b)


# ------------------------------------------------------------------ hypothèses calées (v2)
# Composition nationale de la rubrique « salaires » de l'IRCOM, d'après les totaux par case des
# déclarations 2042 (DGFiP, revenus 2024 ; données data.economie.gouv.fr « ir-declarations-2042-nat ») :
# salaires 1xJ 795,0 + heures sup. exonérées 21,8 + particuliers employeurs 7,1 = 823,9 Md€ de salaires
# soumis à la CSG ; gérants (1GB, 1HB) 30,7 ; salaires de source étrangère (1xF, 1xG) 33,0, sans CSG
# française ; « autres revenus imposables » (1xP : chômage, préretraites) 37,0. Total 925,4 Md€
# (IRCOM : 930,5). Faute de ventilation par tranche, chaque composante est répartie comme les salaires.
TOT_SAL = 925.4
PART_SAL, PART_GER, PART_ETR, PART_CHO = 823.9 / TOT_SAL, 30.7 / TOT_SAL, 33.0 / TOT_SAL, 37.0 / TOT_SAL
# Pensions : 1xS 374,4 + invalidité 9,5 = 383,9 Md€ soumis à la CSG, sur 391,5 (le reste : pensions
# de source étrangère).
PART_PENS = 383.9 / 391.5
# Salaires de source étrangère imposables au barème en France (cases 1AG à 1DG, 13,3 Md€ en 2024 ; frontaliers
# notamment) : réintégrés dans l'assiette du nouvel impôt (décision de l'auteur du 17/12/2026 ; ils étaient retirés à
# tort avec les 19,7 Md€ des cases 1AF à 1DF, qui restent exclus). Ils paient l'impôt au barème mais ni CSG ni CRDS
# (case 8TR : 0,16 Md€) : aucune CSG ne leur est imputée dans la charge actuelle. Montant lu dans
# note8p/parametres.json (ir_decisions_1712), ou IRCSG_ETR (Md€) pour les tests ; répartis comme les salaires [H].
# Pas de cotisations françaises : brut = revenu après cotisations = revenu imposable (F_ETR = F_ETR_N = 1) [H].
try:
    ETR_BAREME_MD = float(json.loads((RACINE / "note8p" / "parametres.json").read_text(encoding="utf-8"))
                          ["ir_decisions_1712"]["salaires_etrangers_imposables_bareme_Md"])
except (OSError, KeyError):
    ETR_BAREME_MD = 0.0
ETR_BAREME_MD = float(os.environ.get("IRCSG_ETR", ETR_BAREME_MD))
PART_ETR_BAR = ETR_BAREME_MD / TOT_SAL
F_ETR = F_ETR_N = 1.0
# Passage du net imposable à l'assiette de la CSG (98,25 % du brut pour les salaires) :
# - salaires : OpenFisca-France (cas-types 21 à 250 k€ bruts) donne brut/imposable = 1,21-1,22 et une
#   CSG de 9,04 % du brut, soit 11,0 % de l'imposable = 9,2 % × 1,20 : facteur 1,20 ;
# - pensions : OpenFisca donne brut/imposable = 1,04 (taux réduit) à 1,063 (taux plein) : 1,055 ;
# - gérants : rémunération nette de cotisations sociales des indépendants ; facteur 1,35 (hypothèse) ;
# - chômage : 1,04 ; taux effectif de CSG calé sur la CSG chômage de la CCSS (0,56 Md€ en 2024).
F_SAL, F_PENS, F_GER, F_CHO = 1.20, 1.055, 1.35, 1.04
T_CSG_ACT = 0.092
CSG_CHO_CCSS = 0.561
# « Autres revenus » de l'IRCOM (RFR − 0,9 × (salaires + pensions)) : deux blocs, d'après les totaux 2042.
# - Revenus au PFU, qui restent hors du barème fusionné : dividendes 2DC 50,1, intérêts 2TR 10,4,
#   assurance-vie 2CH, 2DH, 2ZZ, 2UU 8,6, autres 2EE, 2TS 1,9, plus-values 3VG 18,8 et immobilières
#   3VZ 1,7 : environ 90 Md€. L'IR qu'ils paient est connu : 12,8 % (prélèvement forfaitaire).
# - Revenus imposés au barème, qui entrent dans le barème fusionné : bénéfices des indépendants (BIC,
#   BNC, BA professionnels, environ 80 Md€), revenus fonciers (4BA 35,0 + micro-foncier, environ 38),
#   meublés et pensions alimentaires : le reste des « autres revenus ». Ils paient déjà la CSG à 9,2 %
#   (revenus d'activité ou du patrimoine). Passage à l'assiette brute : 1,15 en moyenne (1,3 pour les
#   indépendants, dont la CSG porte sur le revenu avant cotisations ; 1,0 pour le foncier).
# La répartition entre tranches des revenus au PFU n'est pas publiée : CAPITAL=prorata (même part des
# autres revenus dans chaque tranche), CAPITAL=haut (revenus au PFU logés d'abord dans les tranches
# les plus hautes, jusqu'à 90 % de leurs autres revenus), CAPITAL=mixte (moyenne, scénario central).
CAP_PFU_TOT, F_AUT = 90.0, 1.15
# Décomposition de l'impôt sur les revenus de 2024 (Md€), DGFiP Statistiques n° 53 (novembre 2026), tableau 2 (niveaux
# de 2025 : barème 101,704 ; hors barème 8,43 ; CEHR 1,39 ; CDHR 0,623) et graphique 1 (variations 2025 : barème +2,827 ;
# hors barème −1,822 ; CEHR −0,548 ; réductions et crédits +0,144, de 19,465 à 19,609 d'après le tableau 3) :
# 2024 = barème 98,877 ; hors barème 10,25 ; CEHR 1,94 ; réductions et crédits 19,465 ; « autres » par solde (0,12) ;
# total net 91,719 = « impôt net » de l'IRCOM. Impôt au barème net des réductions et crédits : 79,41.
HORS_BAREME_2024 = dict(hors_bareme=10.25, cehr=1.94, autres=0.12, bareme=98.877, rici=19.465)
BASE_V8 = os.environ.get("IRCSG_BASE", "v8") != "v7"
# Revenus hors barème compris dans le RFR (revenus 2024), d'après le tableau « répartition des revenus catégoriels
# déclarés » de la DGFiP (impots.gouv.fr, revenus 2024 ; donnees/dgfip_revenus_categoriels_2024.csv) : revenus de
# capitaux mobiliers 70,50 + plus-values de valeurs mobilières 26,72 + plus-values professionnelles à long terme 0,95,
# plus les plus-values immobilières (case 3VZ, 1,67) : 99,8 Md€. L'ancienne valeur (90) oubliait notamment les
# plus-values avant abattement (3UA, 4,7 Md€) : ces revenus étaient alors comptés dans le barème, tout en haut de la
# distribution. Rapporté à ces 99,8 Md€, l'impôt hors barème mesuré (10,25 Md€) fait 10,3 %.
if BASE_V8:
    CAP_PFU_TOT = 70.50 + 26.72 + 0.95 + 1.67
# CSG sur les pensions de retraite et d'invalidité, cible CCSS 2024 : retraites 24,81 Md€, plus
# environ un tiers des 1,84 Md€ « invalidité et IJ » (les IJ sont dans les salaires) : 25,4 Md€.
CSG_PENS_CCSS = 25.4
SEUILS_1P = [(12817, 0.0), (16755, 0.038), (26004, 0.066), (np.inf, 0.083)]


def taux_pension(rfr_moyen, parts=1.5):
    for s_, t in SEUILS_1P:
        if rfr_moyen <= s_ * parts:
            return t


def distribution(npts=60, split=None, parts=None, forme="puissance", indep=None):
    x = pd.read_csv(RACINE / "donnees/ircom_national_revenus2024.csv")
    for c in x.columns[1:]:
        x[c] = pd.to_numeric(x[c], errors="coerce")
    x["a"], x["b"] = zip(*x.tranche.map(bornes))
    x["rfr"] = x.rfr_keur / 1e6            # Md€
    x["ir"] = x.impot_net_keur / 1e6
    x["sal_ircom"] = x.salaires_keur / 1e6
    x["pens_ircom"] = x.pensions_keur / 1e6
    x["sal"], x["ger"], x["cho"] = PART_SAL * x.sal_ircom, PART_GER * x.sal_ircom, PART_CHO * x.sal_ircom
    x["pens"] = PART_PENS * x.pens_ircom
    x["etr"] = PART_ETR_BAR * x.sal_ircom     # salaires étrangers imposables au barème en France (sans CSG ni CRDS)
    x["autres"] = (x.rfr - 0.9 * (x.sal_ircom + x.pens_ircom)).clip(lower=0)
    mode = indep or os.environ.get("CAPITAL", "mixte")
    prorata = CAP_PFU_TOT * x.autres / x.autres.sum()
    haut, reste = np.zeros(len(x)), CAP_PFU_TOT
    for i in reversed(range(len(x))):
        haut[i] = min(0.9 * x.autres.iloc[i], reste)
        reste -= haut[i]
    x["capital"] = {"prorata": prorata, "haut": haut, "mixte": 0.5 * (prorata + haut)}[mode]
    x["ind"] = x.autres - x.capital          # revenus au barème hors salaires et pensions
    # Base calée (défaut depuis le 16/12/2026 ; IRCSG_IND=solde pour retrouver l'ancienne). Le solde ci-dessus vaut zéro sous 20 000 €
    # de RFR et il lui manque 22 Md€ : le modèle ne place alors ni indépendant ni loyer en bas de la distribution. Ici,
    # les bénéfices et loyers sont calés sur le total publié (113,9 Md€, DGFiP Statistiques n° 53, tableau 1). La part des
    # foyers non imposés (publiée par catégorie, dgfip_revenus_categoriels_2024.csv) est répartie entre tranches comme le
    # RFR des foyers non imposés de l'IRCOM [H] ; celle des foyers imposés garde la forme du solde. Même traitement pour
    # les revenus hors barème.
    if os.environ.get("IRCSG_IND", "cale") == "cale":
        c = pd.read_csv(RACINE / "donnees/dgfip_revenus_categoriels_2024.csv").fillna("")
        sg = np.where(c.sous_categorie.str.startswith("déficits"), -1.0, 1.0)

        def _ni(prefixe):
            k = c.categorie.str.startswith(prefixe)
            return float((sg * c.montant_non_imposes_Md)[k].sum() / (sg * c.montant_Md)[k].sum())
        nets = {"BÉNÉFICES AGRICOLES": 6.682, "BÉNÉFICES INDUSTRIELS": 26.361, "BENEFICES NON COMMERCIAUX": 52.603,
                "REVENUS FONCIERS": 28.259}
        ni_ind = sum(v * _ni(k) for k, v in nets.items())
        kc = c.categorie.str.startswith(("REVENUS DE CAPITAUX", "PLUS-VALUES"))
        ni_cap = CAP_PFU_TOT * float(c.montant_non_imposes_Md[kc].sum() / c.montant_Md[kc].sum())
        w = ((x.rfr_keur - x.rfr_imposes_keur.fillna(x.rfr_keur)) / 1e6).clip(lower=0)   # secret statistique : tout imposé
        w = w / w.sum()
        f_ind = x.ind.clip(lower=0) / x.ind.clip(lower=0).sum()
        f_cap = x.capital / x.capital.sum()
        x["ind"] = ni_ind * w + (sum(nets.values()) - ni_ind) * f_ind
        x["capital"] = ni_cap * w + (CAP_PFU_TOT - ni_cap) * f_cap
        x.attrs["ind_cale"] = dict(non_imposes_ind=ni_ind, non_imposes_capital=ni_cap)
    x["moy"] = x.rfr * 1e9 / x.foyers
    # taux de CSG des pensions par tranche : nombre moyen de parts calé sur la recette CCSS
    if parts is None:
        lo, hi = 0.8, 3.0
        for _ in range(50):
            m = (lo + hi) / 2
            r = sum(F_PENS * pe * taux_pension(mo, m) for pe, mo in zip(x.pens, x.moy))
            lo, hi = (m, hi) if r > CSG_PENS_CCSS else (lo, m)
        parts = (lo + hi) / 2
    x.attrs["parts"] = parts
    x["t_pens"] = x.moy.map(lambda v: taux_pension(v, parts))
    t_cho = CSG_CHO_CCSS / (F_CHO * x.cho.sum())
    x["assiette"] = F_SAL * x.sal + F_GER * x.ger + F_CHO * x.cho + F_PENS * x.pens + F_AUT * x.ind + F_ETR * x.etr
    x["csg"] = (T_CSG_ACT * (F_SAL * x.sal + F_GER * x.ger + F_AUT * x.ind)
                + t_cho * F_CHO * x.cho + x.t_pens * F_PENS * x.pens)
    # IR qui ne relève pas du barème, à retirer de l'« impôt net » de l'IRCOM (lequel est l'impôt total net de la DGFiP :
    # barème + hors barème + CEHR + autres − réductions et crédits).
    # Version corrigée (décembre 2026, IRCSG_BASE=v8, défaut) : montants mesurés par la DGFiP (HORS_BAREME_2024) ; l'impôt
    # hors barème est réparti comme les revenus au PFU (convention « mixte », dont la concentration reproduit celle que
    # publie la DGFiP : voir note8p/sorties/ircsg6_rapprochement.md), la CEHR selon son barème appliqué au RFR moyen de
    # chaque tranche (moyenne des seuils d'une personne seule et d'un couple [H], calée sur le total), les « autres »
    # impositions au prorata de l'impôt.
    # Ancienne convention (IRCSG_BASE=v7, ou split) : 12,8 % des revenus au PFU, ou prorata du RFR.
    if (split or os.environ.get("SPLIT")) == "prorata":
        x["ir_autres"] = x.ir.clip(lower=0) * x.capital / x.rfr
    elif split is None and BASE_V8:
        hb = HORS_BAREME_2024["hors_bareme"] * x.capital / x.capital.sum()

        def _c(r, seuil):
            return 0.03 * np.clip(np.minimum(r, 2 * seuil) - seuil, 0, None) + 0.04 * np.clip(r - 2 * seuil, 0, None)
        ce = x.foyers * 0.5 * (_c(x.moy, 250e3) + _c(x.moy, 500e3))
        ce = HORS_BAREME_2024["cehr"] * ce / ce.sum()
        irp = x.ir.clip(lower=0)
        brut = hb + ce + HORS_BAREME_2024["autres"] * irp / irp.sum()
        x["ir_autres"] = np.minimum(brut, irp)
        # Une tranche ne peut pas rendre plus d'impôt hors barème qu'elle ne paie d'impôt : ce qui dépasse (tranches
        # basses, depuis que la base calée y place des revenus financiers) est reporté sur les autres tranches, pour
        # que le total retiré reste celui que mesure la DGFiP.
        marge = irp - x.ir_autres
        x["ir_autres"] += (brut.sum() - x.ir_autres.sum()) * marge / marge.sum()
    else:
        x["ir_autres"] = np.minimum(0.128 * x.capital, x.ir.clip(lower=0))
    x["ir_trav"] = x.ir - x.ir_autres
    x["charge"] = x.ir_trav + x.csg
    x["k"] = x.assiette / x.rfr
    # part de l'assiette qui vient du travail (salaires, gérants, indépendants) : seule cette part
    # réagit au taux marginal ; les pensions et le chômage sont tenus pour fixes
    x["part_trav"] = (F_SAL * x.sal + F_GER * x.ger + 0.7 * F_AUT * x.ind + F_ETR * x.etr) / x.assiette                 # assiette brute (travail et pensions) par euro de RFR

    # foyers représentatifs : densité monotone sur [a, b] ajustée à la moyenne de la tranche
    rows = []
    q = (np.arange(npts) + 0.5) / npts
    for _, r in x.iterrows():
        if np.isinf(r.b):
            pts = np.array([r.moy])
        elif forme == "uniforme":
            pts = r.a + (r.b - r.a) * q
            pts *= r.moy / pts.mean()
        else:
            mu = np.clip((r.moy - r.a) / (r.b - r.a), 0.02, 0.98)
            if mu >= 0.5:
                p = (2 * mu - 1) / (1 - mu)
                u = q ** (1 / (p + 1))
            else:
                m2 = 1 - mu
                p = (2 * m2 - 1) / (1 - m2)
                u = 1 - q ** (1 / (p + 1))
            pts = r.a + (r.b - r.a) * u
            pts *= r.moy / pts.mean()
        w = r.foyers / len(pts)
        for v in pts:
            rows.append((r.tranche, w, v * r.k, r.ir_trav * 1e9 / r.foyers, r.csg * 1e9 / r.foyers, r.part_trav))
    f = pd.DataFrame(rows, columns=["tranche", "poids", "base", "ir_moy", "csg_moy", "part_trav"])
    return x, f


# ------------------------------------------------------------------ 3. barèmes
def impot(base, seuils, taux):
    """Barème par tranches marginales ; seuils[0] = 0."""
    base = np.asarray(base, float)
    t = np.zeros_like(base)
    for i, (s, r) in enumerate(zip(seuils, taux)):
        haut = seuils[i + 1] if i + 1 < len(seuils) else np.inf
        t += r * np.clip(np.minimum(base, haut) - s, 0, None)
    return t


def taux_marginal(base, seuils, taux):
    i = np.searchsorted(seuils, base, side="right") - 1
    return np.asarray(taux)[np.clip(i, 0, len(taux) - 1)]


def calibre(f, cible, fabrique, lo, hi):
    """Trouve le paramètre p tel que le barème fabrique(p) rapporte la cible (bissection)."""
    def rec(p):
        s, t = fabrique(p)
        return (f.poids * impot(f.base, s, t)).sum() / 1e9
    croissant = rec(hi) > rec(lo)
    for _ in range(80):
        m = (lo + hi) / 2
        if (rec(m) < cible) == croissant:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def baremes(x, f):
    cible = x.charge.sum()
    B = (f.poids * f.base).sum() / 1e9
    sc = {}
    # A. taux unique
    tA = cible / B
    sc["A_taux_unique"] = ([0.0], [tA])
    # B. largement proportionnel : 5 % sur les 10 000 premiers euros, taux principal jusqu'à
    # 100 000 €, puis 30 % et 40 % (assiette brute par foyer)
    def fB(m):
        return [0, 10e3, 100e3, 250e3], [0.05, m, 0.30, 0.40]
    mB = calibre(f, cible, fB, 0.05, 0.40)
    sc["B_proportionnel"] = fB(mB)
    # B'. même structure, haut de barème à 35 % et 45 %
    def fB2(m):
        return [0, 10e3, 100e3, 250e3], [0.05, m, 0.35, 0.45]
    sc["B2_proportionnel_haut_45"] = fB2(calibre(f, cible, fB2, 0.05, 0.40))
    # C. huit tranches de 5 % à 40 % (proposition de travail de Corentin), seuils proportionnels
    # à une grille de référence, facteur d'échelle calibré
    grille_ref = np.array([0, 10e3, 20e3, 30e3, 45e3, 70e3, 120e3, 250e3])
    def fC(lam):
        return list(grille_ref * lam), [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40]
    sc["C_huit_tranches"] = fC(calibre(f, cible, fC, 0.2, 10.0))
    # D. bas protégé et haut aligné sur le taux marginal supérieur actuel (≈ 49 % de l'assiette
    # brute : 45 % d'IR et 4 % de CEHR sur un net imposable ≈ 82 % du brut, plus 9,2 % de CSG)
    def fD(m):
        return [0, 12e3, 30e3, 120e3, 250e3], [0.04, 0.09, m, 0.40, 0.49]
    sc["D_bas_protege_haut_actuel"] = fD(calibre(f, cible, fD, 0.05, 0.40))
    # E. le plus proportionnel possible sans redistribuer moins : franchise de 14 000 €, un taux unique
    # jusqu'à 120 000 € (76 % des foyers), puis 40 % et 49 %. Choisi avec robustesse.py : parmi les
    # barèmes « franchise + taux unique + deux taux supérieurs » dont le revenu après impôt domine
    # l'actuel au sens de Lorenz et qui n'augmentent la charge d'aucune tranche de RFR de plus de
    # 2 points de revenu brut, l'un de ceux où le taux unique couvre le plus de foyers (76-78 %) ; parmi
    # eux, celui qui ne fait pas gagner les foyers de 100 000 à 250 000 € de RFR (la variante
    # 14 k€ / 150 k€ / 45 % leur rendrait environ 3 000 € par an).
    def fE(m):
        return [0, 14e3, 120e3, 250e3], [0.0, m, 0.40, 0.49]
    sc["E_franchise_taux_unique"] = fE(calibre(f, cible, fE, 0.05, 0.39))
    # E0. version 1 de la note (franchise 12 000 €, taux unique jusqu'à 90 000 €), pour comparaison
    def fE0(m):
        return [0, 12e3, 90e3, 250e3], [0.0, m, 0.40, 0.49]
    sc["E0_version_1"] = fE0(calibre(f, cible, fE0, 0.05, 0.39))
    return cible, B, sc


def concentration(v, pop):
    """Indice de concentration de v, foyers classés par tranche de RFR (données groupées)."""
    p = np.r_[0, np.cumsum(pop) / pop.sum()]
    L = np.r_[0, np.cumsum(v) / v.sum()]
    return 1 - np.sum((p[1:] - p[:-1]) * (L[1:] + L[:-1]))


def kakwani(base, impot_, pop):
    """Kakwani = concentration de l'impôt − Gini de l'assiette (> 0 : impôt progressif)."""
    return concentration(impot_, pop) - concentration(base, pop)


# Élasticités du revenu imposable (Sicsic 2022, Fiscal Studies, tableau 6, déjà vérifiées dans
# donnees/elasticites_france.csv) : 0,22 pour la moitié du bas, 0,33 pour les 40 % du milieu,
# 0,51 pour les 10 % du haut.
def elasticite(rang):
    return np.where(rang < 0.5, 0.22, np.where(rang < 0.9, 0.33, 0.51))


def comportement(x, f, sc):
    """Effet du changement de taux marginal sur l'assiette : ΔB/B = e × Δln(1 − τ)."""
    # Taux marginal actuel IR + CSG des actifs, par tranche : cas-types OpenFisca-France (revenus 2024 ;
    # personne seule, couple à un ou deux actifs, couple avec deux enfants), interpolés au RFR moyen
    # de la tranche ; médiane des quatre profils. (La pente de la charge moyenne entre tranches, utilisée
    # dans la version 1, sous-estimait ce taux de 10 à 20 points au-dessus de 200 000 € de RFR.)
    of = pd.read_csv(HERE / "sorties/marges_openfisca.csv")
    of = of[~of.profil.str.startswith("retrait")]
    tau0_tr = {}
    for _, r in x.iterrows():
        v = [np.interp(r.moy, g.rfr, g.taux_marginal.clip(upper=0.6)) for _, g in of.groupby("profil")]
        tau0_tr[r.tranche] = float(np.median(v))
    f = f.sort_values("base").reset_index(drop=True)
    f["rang"] = f.poids.cumsum() / f.poids.sum()
    tau0 = f.tranche.map(tau0_tr).values
    e = elasticite(f.rang.values)
    out = {}
    for nom, (s, t) in sc.items():
        tau1 = taux_marginal(f.base, s, t)
        reaction = np.exp(e * (np.log(1 - tau1) - np.log(1 - tau0))) - 1
        b1 = f.base * (1 + f.part_trav.values * reaction)
        r0 = (f.poids * impot(f.base, s, t)).sum() / 1e9
        r1 = (f.poids * impot(b1, s, t)).sum() / 1e9
        # perte d'assiette pour les autres prélèvements (cotisations, TVA…) non comptée ici
        out[nom] = (r0, r1)
    return out, tau0_tr


def par_tranche(x, f, sc):
    g = x[["tranche", "foyers", "rfr", "assiette", "autres", "ir", "ir_trav", "csg", "charge"]].copy()
    g["taux_actuel_pct"] = 100 * g.charge / g.assiette
    for nom, (s, t) in sc.items():
        f[nom] = f.poids * impot(f.base, s, t) / 1e9
        r = f.groupby("tranche", sort=False)[nom].sum()
        g[nom] = g.tranche.map(r)
        g[nom + "_pct"] = 100 * g[nom] / g.assiette
        g[nom + "_gain_par_foyer"] = 1e9 * (g.charge - g[nom]) / g.foyers
    return g


# ------------------------------------------------------------------ figures
def figures(s, g, sc, haut=None):
    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    ax.plot(s.index, s.ir_pct_pib, color=BLEU, lw=2, label="Impôt sur le revenu")
    ax.plot(s.index, s.csg_pct_pib, color=VERT, lw=2, label="CSG")
    ax.plot(s.index, s.ir_pct_pib + s.csg_pct_pib, color=INK, lw=1.2, ls="--", label="IR + CSG")
    for a in (2005, 2012, 2018):
        ax.axvline(a - 0.5, color=GRIS, lw=0.6, ls=":")
    grille(ax)
    ax.set_ylim(0, None)
    ax.legend(loc="upper left")
    titre(ax, "Recettes de l'IR et de la CSG, en % du PIB, 2000-2024",
          "Pointillés verticaux : changements des taux légaux de CSG (2005, 2012, 2018)")
    fin(fig, "ircsg_series", "Insee, comptes nationaux (recettes par impôt) ; Eurostat (PIB).",
        "Note : CSG sur tous les revenus (activité, remplacement, patrimoine et placements), hors CRDS.")

    lab = [t.replace(" à ", "–").replace("Plus de ", "> ") for t in g.tranche]
    # tranches regroupées pour la lisibilité : on garde jusqu'à 1 M€ puis « > 1 M€ »
    keep = g.index[:16]
    fig, ax = plt.subplots(figsize=(8.2, 4.2))
    xs = np.arange(len(keep))
    ax.plot(xs, g.loc[keep, "taux_actuel_pct"], color=INK, lw=2, marker="o", ms=3, label="Actuel (IR + CSG)")
    if haut is not None:
        a, b = g.loc[keep, "taux_actuel_pct"].values, haut[keep]
        ax.fill_between(xs, np.minimum(a, b), np.maximum(a, b), color=GRIS, alpha=0.25, lw=0,
                        label="Actuel : autre partage de l'IR capital / travail")
    noms = {"A_taux_unique": "A : taux unique", "B_proportionnel": "B : largement proportionnel",
            "C_huit_tranches": "C : huit tranches de 5 % à 40 %", "D_bas_protege_haut_actuel": "D : bas protégé, haut à 49 %",
            "E_franchise_taux_unique": "E : franchise de 14 k€, taux unique, 40 % et 49 % en haut"}
    # B et D figurent dans le tableau de la note ; la figure se limite aux trois barèmes discutés
    for nom, c, ls, lw in (("A_taux_unique", GRIS, "-", 1.2), ("C_huit_tranches", OCRE, "-", 1.4),
                           ("E_franchise_taux_unique", BLEU, "-", 2.4)):
        ax.plot(xs, g.loc[keep, nom + "_pct"], color=c, lw=lw, ls=ls, marker="o", ms=3, label=noms[nom])
    ax.set_xticks(xs)
    ax.set_xticklabels([lab[i] for i in keep], rotation=60, ha="right", fontsize=7.5)
    grille(ax)
    ax.legend(loc="upper left", fontsize=8)
    ax.set_ylabel("% de l'assiette brute (travail et pensions)")
    ax.set_xlabel("Tranche de revenu fiscal de référence du foyer (euros)", labelpad=8)
    titre(ax, "Taux moyen IR + CSG par tranche de revenu fiscal de référence, 2024",
          "Actuel et barèmes fusionnés à rendement égal (effet mécanique)")
    fig.subplots_adjust(bottom=0.32)
    tA = 100 * sc["A_taux_unique"][1][0]
    tE = 100 * sc["E_franchise_taux_unique"][1][1]
    fr = lambda v: f"{v:.1f}".replace(".", ",")  # noqa: E731
    fin(fig, "ircsg_taux_moyens", "DGFiP, IRCOM revenus 2024 ; calculs des auteurs.",
        "Note : taux moyen = IR et CSG payés sur les revenus imposés au barème (activité, pensions, "
        "indépendants, foncier), rapportés à leur montant brut (assiette de type CSG), par foyer fiscal. "
        "La bande grise encadre le taux actuel selon le partage de l'IR entre ces revenus et ceux qui "
        f"restent au PFU (12,8 % de ces derniers, ou prorata). Barèmes : A, {fr(tA)} % dès le premier euro ; "
        f"C, huit tranches de 5 % à 40 % ; E, 0 % jusqu'à 14 000 €, {fr(tE)} % jusqu'à 120 000 €, "
        "40 % jusqu'à 250 000 €, 49 % au-delà.")


def main():
    s, el = series()
    x, f = distribution()
    cible, B, sc = baremes(x, f)
    beh, tau0 = comportement(x, f.copy(), sc)
    g = par_tranche(x, f, sc)
    g.round(4).to_csv(SORTIES / "par_tranche.csv", index=False)
    with open(SORTIES / "baremes.txt", "w") as fh:
        fh.write(f"Cible IR (IRCOM) + CSG (reconstituée) : {cible:.1f} Md€ ; assiette brute {B:.0f} Md€\n")
        fh.write(f"IR IRCOM {x.ir.sum():.1f} dont imputé aux autres revenus {x.ir_autres.sum():.1f} ; CSG reconstituée sur travail et pensions {x.csg.sum():.1f} (CSG totale, comptes nationaux 2024 : {s.loc[2024, 'csg']:.1f}) ; autres revenus hors barème {x.autres.sum():.0f} Md€\n\n")
        pop, ass = x.foyers.values, x.assiette.values
        fh.write(f"Kakwani actuel (IR + CSG sur travail et pensions) : {kakwani(ass, x.charge.values, pop):.3f}\n\n")
        for nom, (st, t) in sc.items():
            tm = taux_marginal(f.base, st, t)
            modal = pd.Series(f.poids.values).groupby(tm).sum()
            fh.write(f"Kakwani {kakwani(ass, g[nom].values, pop):.3f} ; taux marginal le plus fréquent "
                     f"{100*modal.idxmax():.1f} %, pour {100*modal.max()/modal.sum():.0f} % des foyers\n")
            seuils = " | ".join(f"{a/1000:,.0f} k€ : {100*r:.1f} %" for a, r in zip(st, t))
            r0, r1 = beh[nom]
            fh.write(f"{nom}\n  {seuils}\n  rendement mécanique {r0:.1f} Md€ ; après réaction (élasticités Sicsic) {r1:.1f} Md€ ; écart {r1-cible:+.1f}\n")
    xp, fp = distribution(split="prorata" if os.environ.get("SPLIT") != "prorata" else "pfu")
    haut = (100 * xp.charge / xp.assiette).values
    figures(s, g, sc, haut)
    print(open(SORTIES / "baremes.txt").read())
    print(el.to_string())
    cols = ["tranche", "foyers", "taux_actuel_pct", "A_taux_unique_pct", "B_proportionnel_pct", "C_huit_tranches_pct", "D_bas_protege_haut_actuel_pct", "E_franchise_taux_unique_pct", "E_franchise_taux_unique_gain_par_foyer"]
    print(g[cols].round(1).to_string())


if __name__ == "__main__":
    main()
