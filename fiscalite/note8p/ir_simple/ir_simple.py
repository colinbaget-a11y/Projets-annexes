"""Chiffrage simplifié de la fusion IR + CSG + CRDS + CEHR (fiche de deux pages, décembre 2026).

Lancer depuis fiscalite/ :  python3 note8p/ir_simple/ir_simple.py
Sorties : note8p/ir_simple/sorties/ (JSON, tableaux CSV et Markdown).

Principe. On ne cherche pas à reproduire l'impôt foyer par foyer. On construit, tranche de RFR par tranche de RFR
(IRCOM 2024, 25 tranches), quelques foyers types ; on calcule sur eux l'impôt d'aujourd'hui (S0) et le nouvel impôt
(N) ; on corrige l'écart entre S0 et la recette observée par un facteur proportionnel kappa, le même pour S0 et N
(l'erreur du modèle se compense dans la comparaison) ; les changements que le modèle ne voit pas (niches supprimées
estimées par l'administration) entrent en euros, après une décote d.

Code couleur repris dans la fiche : [D] donnée externe, [H] hypothèse ou convention, [C] calcul.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[1]                      # fiscalite/
SORTIES = ICI / "sorties"

# ============================================================== 1. paramètres
# --- droit actuel, revenus 2025 [D] (OpenFisca-France 176.1, repris de note8p/calculs/ircsg3_droit.py)
OLD_S = np.array([0.0, 11600.0, 29579.0, 84577.0, 181917.0])
OLD_T = np.array([0.0, 0.11, 0.30, 0.41, 0.45])
PLAF_DP = 1807.0                             # plafond par demi-part
PLAF_T = 4262.0                              # plafond de la part du premier enfant, parent isolé (case T)
DEC_S, DEC_C, DEC_K = 897.0, 1483.0, 0.4525  # décote
DED_MIN, DED_MAX = 509.0, 14555.0            # déduction de 10 % sur salaires, par personne
ABP_MIN, ABP_MAX = 454.0, 4439.0             # abattement de 10 % sur pensions (min par pensionné, max par foyer)
CSG_RET = [(12817, 3422, 0.0, 0.0), (16755, 4474, 0.038, 0.038), (26004, 6941, 0.066, 0.042), (np.inf, 0, 0.083, 0.059)]
# --- conversions [D]/[H] : salaire brut W ; net imposable = 0,820 W ; revenu après cotisations z = 0,887 W ;
#     CSG 9,2 % + CRDS 0,5 % sur 98,25 % du brut (dont 6,8 points déductibles)
NI_W, Z_W, AB_CSG = 0.820, 0.887, 0.9825
SMIC_W = 21622.0                             # Smic annuel brut 2025 [D]
SMIC_Z = Z_W * SMIC_W                        # 19 179 € (19 176 dans la note, arrondi)
# --- composition nationale de la rubrique « salaires » de l'IRCOM (2042, revenus 2024) [D], répartie comme les
#     salaires dans chaque tranche [H] : salaires et gérants 854,6 ; chômage et préretraites 37,0 ; source étrangère 33,0
TOT_SAL = 925.4
P_CHO, P_ETR = 37.0 / TOT_SAL, 33.0 / TOT_SAL
P_HS = 21.8 / TOT_SAL      # heures supplémentaires exonérées d'IR (1GH), comprises dans les salaires de l'IRCOM [D]
# --- revenus de 2024 portés en 2025 [H] (hypothèses déjà retenues par le modèle de la note)
ACT_25, PEN_25 = 1.023, 1.033
# --- revenus au PFU compris dans le RFR (2042, revenus 2024) [D] : RCM 70,50 + PV mobilières 26,72 + PV pro LT 0,95
#     + PV immobilières 1,67 ; leur répartition entre tranches n'est pas publiée [H]
CAP_TOT = 70.50 + 26.72 + 0.95 + 1.67
PART_FONCIER = 28.259 / 113.9                # loyers dans les « autres revenus au barème » (DGFiP n° 53) [D]
IND_PUBLIE = 113.9                           # bénéfices et loyers nets publiés (DGFiP n° 53, tableau 1) [D]
# --- frais réels (2042, revenus 2024, 1AK + 1BK) [D] : 35,18 Md€ pour 5,82 M de déclarants ; sans eux, ces
#     déclarants auraient eu 10 % de leur salaire, supposé égal au salaire moyen par déclarant (1AJ + 1BJ) [H]
FR_MONTANT, FR_N = 26.540 + 8.642, (4274102 + 1543451) / 1e6
SAL_MOY_DECL = (616.008 + 175.144) / (22.920099 + 6.401545)
FR_EXCES = FR_MONTANT - FR_N * 0.10 * SAL_MOY_DECL          # Md€ de déduction au-delà des 10 %
# --- foyers (2042, revenus 2024) [D]
COUPLES = (11214135 + 1840777) / 1e6         # 0AM + 0AO
CASE_T = 1965339 / 1e6                       # parents isolés
ENFANTS = (15153706 + 1685538 / 2 + 2014392) / 1e6          # 0CF + 0CH / 2 + 0DJ = 18,0 M
DIST_ENF = {1: 0.45, 2: 0.39, 3: 0.12, 4: 0.04}             # familles selon le nombre d'enfants [H]
# --- recettes observées du périmètre, 2025 (Md€) [D]
IR_BRUT = 101.704          # IR au barème avant réductions et crédits (DGFiP Statistiques n° 53, tableau 2)
RICI = 19.609              # réductions et crédits d'impôt (même source, tableau 3)
IR_NET = IR_BRUT - RICI    # 82,1
CI_ETR = 3.79              # crédit d'impôt sur les revenus de source étrangère : retiré des deux côtés [H]
CSG_CCSS = dict(activite=110.670, retraites=25.439, chomage=0.560, invalidite_ij=2.043, autres_rempl=0.218)
CSG_MODELE = 137.07        # CSG du même périmètre dans le modèle de la note (ircsg_modele.R25)
CRDS = 7.68                # CRDS des revenus d'activité et de remplacement (modèle de la note ; non vérifié)
CEHR_BAR = 0.60            # CEHR payée sur les revenus du barème (modèle de la note, sur 1,39 au total)
CPO_QC = dict(bas=10.6, central=12.5, haut=13.5)            # coût du quotient conjugal, CPO 2024 (revenus 2023)
CPO_QF = 17.1              # gain du quotient familial pour les foyers avec enfants, CPO 2024, rapport particulier n° 2,
                           # tableau 16 (revenus 2023, microsimulation DG Trésor)
INSEE_QF = 16.6            # même grandeur, André et Sireyjol (Insee G2019/10, tableau 2 : 82,6 - 66,0 ; droit 2017)
DSS_CSG_RET = 11.3         # alignement de la CSG des retraités sur 9,2 %, DSS cité par Sénat n° 901 (2025)
# --- nouveau droit [H] (choix de l'auteur)
FORFAIT = 500.0            # forfait de frais professionnels par salarié
DONS_TAUX = (0.66, 0.50)   # réduction pour dons : 66 % aujourd'hui (75 % pour une petite partie), 50 % demain
NOEUDS = np.array([0.0, 20000.0, 40000.0, 60000.0, 160000.0])   # taux marginal linéaire entre nœuds, constant après
SMICS = (1.0, 2.0, 3.0)    # le taux moyen d'un salarié seul baisse de `gain` à 1, 2 et 3 Smic
R0_FIXE = 0.02             # taux marginal au premier euro (choisi rond ; à 4 % le taux marginal ne croît plus)


# ============================================================== 2. dépenses fiscales (VM PLF 2027, tome II)
VM = pd.read_csv(ICI / "donnees/vm_plf2027_tome2.csv", dtype=str).set_index("code")


def vm(code, col="r2025"):
    v = VM.loc[code, col]
    try:
        return float(v) / 1000
    except ValueError:
        return 0.0


# Traitement : E = exonération d'un revenu supprimée (entre en euros, avec décote) ; R = réduction ou crédit supprimé ;
# D = demi-part supprimée ; M = modifiée ; S = simulée dans le modèle ; K = maintenue ; X = extinction (engagements
# respectés, gain non compté) ; A = non tranchée, maintenue dans le chiffrage ; P = prestation, reste exonérée ;
# C = bloc capital (hors barème), à part.
NICHES = [
    ("120146", "Heures supplémentaires (IR)", "S"), ("120108", "Participation, intéressement, abondement", "E"),
    ("120109", "Apprentis et stagiaires", "E"), ("120132", "Salaires des étudiants", "E"),
    ("120131", "Impatriés", "E"), ("120124", "Salariés détachés à l'étranger", "E"),
    ("120204", "Indemnités journalières ALD", "E"), ("190212", "IJ ALD des indépendants", "E"),
    ("120138", "Indemnités de rupture (lissage par le quotient)", "E"),
    ("120111", "Titres-restaurant", "E"), ("120113", "Transport domicile-travail", "E"),
    ("120112", "Chèques-vacances", "E"), ("120148", "Pourboires", "E"),
    ("110246", "Emploi à domicile", "R"),
    ("110102", "Demi-part des personnes vivant seules", "D"), ("110103", "Demi-part des anciens combattants", "D"),
    ("110107", "Quotient conjugal des veufs avec enfants", "D"),
    ("110201", "Dons (66 % ramené à 50 %)", "M"),
    ("120401", "Abattement de 10 % sur les pensions", "S"), ("110110", "Demi-part des parents isolés", "S"),
    ("110203", "Garde des jeunes enfants", "K"), ("110213", "Dépendance, hébergement", "K"),
    ("110104", "Demi-part des invalides", "K"), ("110109", "Part des enfants invalides", "K"),
    ("100201", "Abattement âgés ou invalides modestes", "K"), ("120117", "Rentes AT-MP", "K"),
    ("120126", "Pensions militaires d'invalidité", "K"), ("110223", "Prestation compensatoire", "K"),
    ("130201", "Travaux des bailleurs (frais réels)", "K"),
    ("110261", "Pinel, Duflot", "X"), ("110252", "Scellier", "X"), ("110224", "Girardin productif", "X"),
    ("110211", "Frais de comptabilité (CGA)", "X"), ("130302", "Déficits fonciers (Malraux, MH)", "X"),
    ("130215", "Cosse", "X"),
    ("110302", "Réduction outre-mer (30 à 40 %)", "A"), ("120501", "Assistants maternels", "A"),
    ("120508", "Retraite en capital (7,5 %)", "A"), ("110215", "Scolarité, secondaire", "A"),
    ("110242", "Scolarité, supérieur", "A"), ("110202", "Cotisations syndicales", "A"),
    ("120127", "Réservistes", "A"), ("120123", "Sapeurs-pompiers volontaires", "A"),
    ("120134", "Aide de l'employeur aux services à la personne", "A"),
    ("120202", "Prestations familiales, AAH", "P"), ("120203", "Minima, prime d'activité", "P"),
    ("120205", "APA", "P"), ("120206", "PCH", "P"), ("120201", "Aides au logement", "P"),
    ("140102", "Livret A", "C"), ("140103", "Livret bleu", "C"), ("140104", "LDDS", "C"),
    ("140106", "Livret jeune", "C"), ("140101", "Épargne logement", "C"), ("140119", "Assurance-vie", "C"),
    ("140105", "LEP (maintenu)", "C"), ("140117", "PEA (maintenu)", "C"), ("140123", "PEP", "C"),
    ("140109", "Épargne salariale (revenus)", "C"),
]
TAB_NICHES = pd.DataFrame(NICHES, columns=["code", "libelle", "traitement"])
TAB_NICHES["r2025"] = TAB_NICHES.code.map(vm)
TAB_NICHES["p2027"] = TAB_NICHES.code.map(lambda c: vm(c, "p2027"))
TAB_NICHES["fiabilite"] = TAB_NICHES.code.map(lambda c: VM.loc[c, "fiabilite"])


def somme(t):
    return float(TAB_NICHES.loc[TAB_NICHES.traitement == t, "r2025"].sum())


E_EXT = somme("E")                        # revenus exonérés réintégrés (coût au taux actuel)
R_SUPP = somme("R")                       # réductions et crédits supprimés
DP_SUPP = somme("D")                      # demi-parts supprimées
DP_KEPT = sum(vm(c) for c in ("110104", "110109", "100201"))      # avantages d'invalidité non simulés, maintenus
DONS_OLD = vm("110201")
DONS_NEW = DONS_OLD * DONS_TAUX[1] / DONS_TAUX[0]                 # mêmes dons [H]
G_R = R_SUPP + (DONS_OLD - DONS_NEW)      # gain sur les réductions et crédits
RICI_ADJ = RICI - CI_ETR                  # réductions et crédits hors crédit sur revenus étrangers
RICI_KEPT_NEW = RICI_ADJ - G_R            # réductions et crédits qui restent
LIVRETS = sum(vm(c, "p2027") for c in ("140102", "140103", "140104", "140106", "140101"))
ASSVIE = vm("140119", "p2027")


# ============================================================== 3. distribution synthétique (IRCOM 2024)
def bornes(t):
    t = t.replace("\u202f", "").replace("\xa0", "").replace(" ", "")
    if t.startswith("Plusde"):
        return float(t[6:]), np.inf
    a, b = t.split("à")
    return float(a), float(b)


X0 = pd.read_csv(RACINE / "donnees/ircom_national_revenus2024.csv")
X0["a"], X0["b"] = zip(*X0.tranche.map(bornes))

CENTRAL = dict(capital="mixte", types="purs", disp=0.30, qc="central", pente=1.0, ind_cale=False, csg="ccss",
               decote=0.15, tmax=0.48, r0=R0_FIXE, famille="abattement", kids=DIST_ENF)


def base(p):
    """Masses par tranche (Md€, revenus 2025) et foyers types."""
    x = X0.copy()
    x["rfr"] = x.rfr_keur / 1e6
    sal, pen = x.salaires_keur.fillna(0) / 1e6, x.pensions_keur.fillna(0) / 1e6
    aut = (x.rfr - 0.9 * (sal + pen)).clip(lower=0)
    prorata = CAP_TOT * aut / aut.sum()
    haut, reste = np.zeros(len(x)), CAP_TOT
    for i in reversed(range(len(x))):
        haut[i] = min(0.9 * aut.iloc[i], reste)
        reste -= haut[i]
    cap = {"prorata": prorata.values, "haut": haut, "mixte": 0.5 * (prorata.values + haut)}[p["capital"]]
    ind = (aut - cap).clip(lower=0)
    if p["ind_cale"]:
        ind = ind * IND_PUBLIE / ind.sum()
    x["sal"], x["pen"], x["ind"], x["cap"] = sal * ACT_25, pen * PEN_25, ind * ACT_25, cap
    return x


def logistique(r, pente, r50):
    return 1 / (1 + np.exp(-pente * (np.log(r) - np.log(r50))))


def foyers(p):
    """Cellules : tranche x point de dispersion x groupe (actifs / retraités) x couple x enfants."""
    x = base(p)
    N = x.foyers.values.astype(float)
    rmoy = x.rfr.values * 1e9 / N
    # part de couples : logistique du RFR moyen, calée sur 13,05 M de couples [D] ; pente [H]
    lo, hi = 1e3, 1e7
    for _ in range(80):
        r50 = np.sqrt(lo * hi)
        n = (N * logistique(rmoy, p["pente"], r50)).sum() / 1e6
        lo, hi = (lo, r50) if n < COUPLES else (r50, hi)
    c = logistique(rmoy, p["pente"], r50)
    S, P_, I_, K_ = [x[k].values * 1e9 / N for k in ("sal", "pen", "ind", "cap")]
    a = np.where(S + P_ > 0, S / np.maximum(S + P_, 1e-9), 1.0)            # part des actifs dans la tranche [H]
    # enfants : parents isolés = case T, répartis comme les actifs seuls ; le reste chez les couples d'actifs [H]
    kids = p["kids"]
    moy = sum(k * w for k, w in kids.items())
    fam = ENFANTS / moy
    nA_s = (N * a * (1 - c)).sum() / 1e6
    phi_s = CASE_T / nA_s
    # part des couples d'actifs qui ont des enfants : proportionnelle à (revenu moyen)^beta, beta calé dans
    # simule() pour retrouver le coût du quotient familial publié (CPO) ; beta = 0 : même part partout [H]
    tilt = (rmoy / np.median(rmoy)) ** p.get("beta", 0.0)
    lo_s, hi_s = 0.0, 1e3
    for _ in range(60):
        sc = (lo_s + hi_s) / 2
        n = (N * a * c * np.minimum(1.0, sc * tilt)).sum() / 1e6
        lo_s, hi_s = (sc, hi_s) if n < fam - CASE_T else (lo_s, sc)
    phi_c_k = np.minimum(1.0, sc * tilt)
    phi_c = float((N * a * c * phi_c_k).sum() / (N * a * c).sum())
    disp = [(1.0, 1.0)] if p["disp"] == 0 else [(1 - p["disp"], 1 / 3), (1.0, 1 / 3), (1 + p["disp"], 1 / 3)]
    rows = []
    for k in range(len(x)):
        for m, wm in disp:
            for g in ("A", "R"):
                ng = N[k] * (a[k] if g == "A" else 1 - a[k]) * wm
                if ng <= 0:
                    continue
                if p["types"] == "purs":
                    s_, p__ = (S[k] + P_[k], 0.0) if g == "A" else (0.0, S[k] + P_[k])
                else:
                    s_, p__ = S[k], P_[k]
                inc = dict(sal=s_ * m, pen=p__ * m, ind=I_[k] * m, cap=K_[k] * m)
                for cp in (0, 1):
                    nc = ng * (c[k] if cp else 1 - c[k])
                    phi = (phi_c_k[k] if cp else phi_s) if g == "A" else 0.0
                    rows.append(dict(tr=k, g=g, couple=cp, k=0, T=0, w=nc * (1 - phi), **inc))
                    for nk, wk in kids.items():
                        rows.append(dict(tr=k, g=g, couple=cp, k=nk, T=1 - cp, w=nc * phi * wk, **inc))
    f = pd.DataFrame(rows)
    f = f[f.w > 0].reset_index(drop=True)
    f.attrs.update(r50=r50, phi_s=phi_s, phi_c=phi_c, couples=(f.w * f.couple).sum() / 1e6,
                   enfants=(f.w * f.k).sum() / 1e6, x=x)
    return f


def partage(f, theta):
    """Revenus de chaque conjoint : le moins payé reçoit la part theta de chaque revenu [H]."""
    out = {}
    for comp in ("sal", "pen", "ind"):
        v = f[comp].values
        out[comp + "1"] = np.where(f.couple, (1 - theta) * v, v)
        out[comp + "2"] = np.where(f.couple, theta * v, 0.0)
    return out


# ============================================================== 4. droit actuel
def bareme_old(r):
    r = np.maximum(r, 0)
    out = np.zeros_like(r)
    for i in range(1, len(OLD_S)):
        hi = OLD_S[i + 1] if i + 1 < len(OLD_S) else np.inf
        out += OLD_T[i] * np.clip(np.minimum(r, hi) - OLD_S[i], 0, None)
    return out


def ir_old(R, base_parts, hp, T, couple, decote=True):
    """IR au barème avec quotient plafonné. hp = demi-parts d'enfants ; T = case T."""
    parts = base_parts + hp / 2 + 0.5 * T
    plein = parts * bareme_old(R / parts)
    ref = base_parts * bareme_old(R / base_parts)
    plaf = PLAF_DP * hp + (PLAF_T - PLAF_DP) * T
    ir = np.maximum(plein, ref - plaf)
    if decote:
        d0 = np.where(couple, DEC_C, DEC_S)
        ir = np.maximum(ir - np.maximum(d0 - DEC_K * ir, 0), 0)
    return ir


def hp_old(k):
    return np.where(k <= 2, k, 2 + 2 * (k - 2))           # 1/2 part pour les deux premiers, 1 part ensuite


def personne_old(sal, pen, ind, fr_e, forfait=None, hs_exo=True):
    """Revenus imposables d'une personne au droit actuel (hors abattement des pensions, calculé au foyer).
    Les heures supplémentaires sont soumises à la CSG mais pas à l'IR (jusqu'à 7 500 €, plafond ignoré)."""
    s_sal, s_cho = sal * (1 - P_CHO - P_ETR), sal * P_CHO           # revenus étrangers retirés [H]
    tot = s_sal * (1 - P_HS / (1 - P_CHO - P_ETR) * hs_exo) + s_cho
    if forfait is None:
        ded = np.minimum(np.clip(0.10 * tot, DED_MIN, DED_MAX), tot) + fr_e * s_sal
    else:
        ded = np.minimum(forfait * (tot > 0), tot)
    return tot - ded, s_sal, s_cho


def droit_actuel(f, sp, fr_e, abat_pens=True, forfait=None, qc=True, enfants=True, csg_ret=None, hs_exo=True):
    """Renvoie IR, CSG, CRDS (€ par foyer) au droit actuel. qc=False : chaque conjoint imposé seul."""
    cp, k = f.couple.values.astype(bool), f.k.values * enfants
    T = f["T"].values * enfants
    r1, ss1, sc1 = personne_old(sp["sal1"], sp["pen1"], sp["ind1"], fr_e, forfait, hs_exo)
    r2, ss2, sc2 = personne_old(sp["sal2"], sp["pen2"], sp["ind2"], fr_e, forfait, hs_exo)
    pen = sp["pen1"] + sp["pen2"]

    def abat(pens, npens):
        if not abat_pens:
            return 0.0
        return np.minimum(np.minimum(np.maximum(0.10 * pens, ABP_MIN * npens), ABP_MAX), pens)
    if qc:
        npens = (sp["pen1"] > 0).astype(float) + (sp["pen2"] > 0)
        R = r1 + r2 + pen - abat(pen, npens) + sp["ind1"] + sp["ind2"]
        ir = ir_old(R, 1 + cp, hp_old(k), T, cp)
    else:
        ir = 0.0
        for r, pp, ii in ((r1, sp["pen1"], sp["ind1"]), (r2, sp["pen2"], sp["ind2"])):
            R = r + pp - abat(pp, (pp > 0).astype(float)) + ii
            ir = ir + np.where(R > 0, ir_old(R, 1.0, 0 * k, 0 * T, np.zeros_like(cp)), 0.0)
        R = r1 + r2 + pen - abat(pen, (sp["pen1"] > 0).astype(float) + (sp["pen2"] > 0)) + sp["ind1"] + sp["ind2"]
    # CSG et CRDS
    parts = 1 + cp + hp_old(k) / 2 + 0.5 * T
    rfr = R + f.cap.values
    t = np.full(len(f), CSG_RET[-1][2])
    dd = np.full(len(f), CSG_RET[-1][3])
    for seuil, maj, taux, ded in reversed(CSG_RET[:-1]):
        lim = seuil + maj * 2 * (parts - 1)
        t = np.where(rfr <= lim, taux, t)
        dd = np.where(rfr <= lim, ded, dd)
    if csg_ret is not None:
        t, dd = np.full(len(f), csg_ret), np.full(len(f), 0.068)
    P = pen / (1 - dd)
    W = (ss1 + ss2) / NI_W
    A = (sc1 + sc2) / (1 - 0.038 * AB_CSG)
    zi = (sp["ind1"] + sp["ind2"]) * (1 - PART_FONCIER) / (1 - 0.068)
    csg = 0.092 * AB_CSG * W + 0.062 * AB_CSG * A + t * P + 0.092 * zi
    crds = 0.005 * (AB_CSG * W + AB_CSG * A + P * (t > 0) + zi)
    return dict(ir=ir, csg=csg, crds=crds, R=R, P=P, t=t, W=W, A=A, zi=zi)


# ============================================================== 5. nouveau droit
def tm_new(y, r):
    """Taux marginal : linéaire entre les nœuds, constant au-delà du dernier."""
    return np.interp(y, NOEUDS, r)


def impot_new(y, r):
    """Intégrale du taux marginal (forme fermée, trapèzes)."""
    y = np.maximum(np.asarray(y, float), 0)
    cum = np.r_[0.0, np.cumsum(np.diff(NOEUDS) * (r[:-1] + r[1:]) / 2)]
    i = np.clip(np.searchsorted(NOEUDS, y, side="right") - 1, 0, len(NOEUDS) - 1)
    yi = NOEUDS[i]
    ri = r[i]
    rr = np.where(i < len(NOEUDS) - 1, (r[np.minimum(i + 1, len(r) - 1)] - ri) /
                  np.where(i < len(NOEUDS) - 1, NOEUDS[np.minimum(i + 1, len(r) - 1)] - yi, 1), 0.0)
    d = y - yi
    return cum[i] + ri * d + rr * d * d / 2


def hp_new(k):
    return np.where(k <= 3, 2 * k, 6 + (k - 3))               # 1 part par enfant jusqu'au 3e, 1/2 ensuite


def quotient_new(y, r, hp, T):
    parts = 1 + hp / 2 + 0.5 * T
    plein = parts * impot_new(y / parts, r)
    ref = impot_new(y, r)
    plaf = PLAF_DP * hp + (PLAF_T - PLAF_DP) * T
    return np.maximum(plein, ref - plaf)


def revenu_new(sal, pen, ind):
    s_sal, s_cho = sal * (1 - P_CHO - P_ETR), sal * P_CHO
    W = s_sal / NI_W
    A = s_cho / (1 - 0.038 * AB_CSG)
    return Z_W * W + A - np.minimum(FORFAIT * ((W + A) > 0), Z_W * W + A), W + A


def revenus_individuels(sp, old):
    """Revenu de chaque adulte dans le nouvel impôt (salaire après cotisations moins 500 €, pension brute, bénéfice)."""
    pen_tot = old["P"]
    psh = np.where(sp["pen1"] + sp["pen2"] > 0, sp["pen1"] / np.maximum(sp["pen1"] + sp["pen2"], 1e-9), 0)
    y = []
    for j, s in ((1, psh), (2, 1 - psh)):
        z, _ = revenu_new(sp[f"sal{j}"], sp[f"pen{j}"], sp[f"ind{j}"])
        ind = sp[f"ind{j}"] * ((1 - PART_FONCIER) / (1 - 0.068) + PART_FONCIER)
        y.append(z + s * pen_tot + ind)
    return y[0], y[1]


def droit_nouveau(f, sp, old, r, enfants=True, fam="abattement", montant=0.0):
    """Nouvel impôt (€ par foyer), individuel. Pensions au brut (P de l'ancien droit, hors CSG). Enfants selon `fam` :
    "abattement" : `montant` € par enfant déduits du revenu du conjoint qui gagne le plus (le reste sur l'autre) ;
    "credit" : `montant` € par enfant, remboursable ; "quotient1" : 1 part par enfant jusqu'au 3e, ½ ensuite, plus ½
    part de parent isolé, au conjoint qui gagne le plus ; "quotient_actuel" : parts d'aujourd'hui (½, ½, puis 1)."""
    y1, y2 = revenus_individuels(sp, old)
    k = f.k.values * enfants
    T = f["T"].values * enfants
    cp = f.couple.values > 0
    return impot_famille(np.maximum(y1, y2), np.minimum(y1, y2), k, T, cp, r, fam, montant), y1 + y2


def impot_famille(hi, lo, k, T, cp, r, fam, montant):
    """Impôt d'un foyer : hi, lo = revenus du conjoint qui gagne le plus et de l'autre (lo ignoré si cp est faux)."""
    hi, lo, k, T, cp = (np.atleast_1d(np.asarray(v, float)) for v in (hi, lo, k, T, cp))
    if fam == "abattement":
        ab = montant * k
        reste = np.maximum(ab - hi, 0)
        return impot_new(np.maximum(hi - ab, 0), r) + impot_new(np.maximum(lo - reste, 0), r) * cp
    if fam == "credit":
        return impot_new(hi, r) + impot_new(lo, r) * cp - montant * k
    hp = hp_new(k) if fam == "quotient1" else hp_old(k)
    return quotient_new(hi, r, hp, T) + impot_new(lo, r) * cp


# ============================================================== 6. cas types (salarié seul)
def cas_old(brut, kids=0, T=0, couple=False):
    ni = NI_W * brut
    R = ni - np.minimum(np.clip(0.10 * ni, DED_MIN, DED_MAX), ni)
    ir = ir_old(np.atleast_1d(R), 1 + couple, hp_old(np.atleast_1d(kids)), np.atleast_1d(T), np.atleast_1d(couple))
    s1 = 250000.0 * (1 + couple)                       # CEHR : 3 % puis 4 % (RFR approché par R)
    cehr = 0.03 * np.clip(np.minimum(R, 2 * s1) - s1, 0, None) + 0.04 * np.clip(R - 2 * s1, 0, None)
    return ir + cehr + 0.097 * AB_CSG * brut


def calibre_bas(gain, r0=R0_FIXE):
    """Taux marginaux à 20 000, 40 000 et 60 000 € (celui à 0 € étant fixé) tels que le taux moyen (impôt / z) d'un
    salarié seul baisse d'au moins `gain` entre 1 et 3 Smic : égalité à 1 Smic, à 3 Smic et au point intermédiaire où
    le gain est le plus faible (cherché par itération ; l'impôt actuel a un coude vers 1,4 Smic). L'impôt est linéaire
    dans les taux : système 3 x 3."""
    zones = [(1.0, 1.45), (1.45, 2.45), (2.45, 3.0)]     # autour du coude de la décote, de l'entrée à 30 %, de 3 Smic
    pts = [1.0, 2.0, 3.0]
    e = np.eye(len(NOEUDS))

    def gains(r, ss):
        return np.array([(cas_old(s * SMIC_W)[0] - impot_new(Z_W * s * SMIC_W - FORFAIT, r)) / (Z_W * s * SMIC_W)
                         for s in ss])
    for _ in range(30):
        A, b = [], []
        for s in pts:
            W = s * SMIC_W
            z = Z_W * W
            y = z - FORFAIT
            A.append([impot_new(y, e[i]) for i in (1, 2, 3)])
            b.append(cas_old(W)[0] - gain * z - r0 * impot_new(y, e[0]))
        r = np.r_[r0, np.linalg.solve(np.array(A), np.array(b)), 0.0]
        nouv = []
        for lo, hi in zones:
            ss = np.linspace(lo, hi, 91)
            nouv.append(float(ss[int(np.argmin(gains(r, ss)))]))
        if max(abs(u - v) for u, v in zip(nouv, pts)) < 1e-9:
            break
        pts = nouv
    return r[:-1]


# ============================================================== 7. simulation complète
def simule(p, cache={}):
    key = json.dumps({k: (v if k != "kids" else sorted(v.items())) for k, v in p.items()}, sort_keys=True)
    if key in cache:
        return cache[key]
    f = foyers(p)
    w = f.w.values
    fr_e = FR_EXCES / (TOT_SAL * (1 - P_CHO - P_ETR))       # surcroît de déduction des frais réels, en % [H]

    def tot(v):
        return float((w * v).sum() / 1e9)

    # calage de theta sur le coût du quotient conjugal (CPO) [D]
    cible_qc = CPO_QC[p["qc"]]
    f0 = f.copy()
    f0["k"], f0["T"] = 0, 0

    def qc_cout(th):
        sp = partage(f0, th)
        return tot(droit_actuel(f0, sp, fr_e, qc=False)["ir"] - droit_actuel(f0, sp, fr_e)["ir"])
    lo, hi = 0.0, 0.5
    if qc_cout(0.0) < cible_qc:
        theta = 0.0
    else:
        for _ in range(40):
            th = (lo + hi) / 2
            lo, hi = (th, hi) if qc_cout(th) > cible_qc else (lo, th)
        theta = (lo + hi) / 2
    sp = partage(f, theta)
    old = droit_actuel(f, sp, fr_e)
    S0 = dict(ir=tot(old["ir"]), csg=tot(old["csg"]), crds=tot(old["crds"]))
    s0 = sum(S0.values())
    # contrôles et mesures isolées (au droit actuel)
    mes = {
        "quotient_conjugal": qc_cout(theta),
        "quotient_familial_enfants": tot(droit_actuel(f, sp, fr_e, enfants=False)["ir"] - old["ir"]),
        "abattement_pensions": tot(droit_actuel(f, sp, fr_e, abat_pens=False)["ir"] - old["ir"]),
        "forfait_500": tot(droit_actuel(f, sp, fr_e, forfait=FORFAIT)["ir"] - old["ir"]),
        "heures_sup": tot(droit_actuel(f, sp, fr_e, hs_exo=False)["ir"] - old["ir"]),
        "csg_retraites_92": tot(droit_actuel(f, sp, fr_e, csg_ret=0.092)["csg"] - old["csg"]),
    }
    csg_obs = sum(CSG_CCSS.values()) if p["csg"] == "ccss" else CSG_MODELE
    R0 = IR_NET + csg_obs + CRDS
    obs_equiv = (IR_BRUT - CI_ETR) + DP_SUPP + DP_KEPT + csg_obs + CRDS
    kappa = obs_equiv / s0
    d = p["decote"]
    cible = R0 + CEHR_BAR + DP_KEPT + RICI_KEPT_NEW + d * (G_R + DP_SUPP) - (1 - d) * E_EXT
    fam = p.get("famille", "abattement")
    tmax = p["tmax"]
    # recalage : kappa (le modèle surestime le nouvel impôt comme l'ancien) ou aucun (la base est juste) [H]
    k_rec = 1.0 if p.get("recalage") == "aucun" else kappa
    env = {"cpo": CPO_QF, "insee": INSEE_QF}[p.get("enveloppe", "cpo")]   # coût des enfants : celui du QF publié [D]
    cache_bas = {}

    def bas_de(g):
        if g not in cache_bas:
            cache_bas[g] = calibre_bas(g, p["r0"])
        return cache_bas[g]

    def recette(bas, montant, enfants=True, fam_=None):
        r = np.r_[bas, tmax]
        n, y = droit_nouveau(f, sp, old, r, enfants=enfants, fam=fam_ or fam, montant=montant)
        return k_rec * tot(n), n, y

    # Le taux du haut est fixé ; le gain du salarié seul entre 1 et 3 Smic est le résultat de la neutralité.
    # Abattement ou crédit : les adultes paient la cible plus l'enveloppe des enfants, puis le montant par enfant
    # est tel que l'enveloppe soit rendue. Quotients : ils sont simulés directement.
    enf_dans_N = fam not in ("abattement", "credit")
    besoin = cible + (0.0 if enf_dans_N else env)
    lo_g, hi_g = -0.05, 0.10
    for _ in range(24):
        g = (lo_g + hi_g) / 2
        lo_g, hi_g = (g, hi_g) if recette(bas_de(g), 0.0, enfants=enf_dans_N)[0] > besoin else (lo_g, g)
    gain = (lo_g + hi_g) / 2
    bas = bas_de(gain)
    montant = 0.0
    if not enf_dans_N:
        sans = recette(bas, 0.0, enfants=False)[0]
        lo_m, hi_m = 0.0, 30000.0 if fam == "abattement" else 5000.0
        for _ in range(30):
            montant = (lo_m + hi_m) / 2
            lo_m, hi_m = (montant, hi_m) if sans - recette(bas, montant)[0] < env else (lo_m, montant)
        montant = (lo_m + hi_m) / 2
    marge = recette(bas, montant)[0] - cible
    qf_actuel = kappa * mes["quotient_familial_enfants"]
    cible_fam = env

    def cout_enfants(_t, montant):
        return recette(bas, montant, enfants=False)[0] - recette(bas, montant)[0]
    r = np.r_[bas, tmax]
    N, n, y = recette(bas, montant)
    fam_cout = cout_enfants(tmax, montant)
    qf1_cout = recette(bas, 0, fam_="quotient_actuel")[0] - recette(bas, 0, fam_="quotient1")[0]
    res = dict(p={k: v for k, v in p.items() if k != "kids"}, beta=p.get("beta", 0.0), theta=theta, kappa=kappa, S0=S0, s0=s0, R0=R0,
               obs_equiv=obs_equiv, cible=cible, taux=r.tolist(), tmax=tmax, gain=gain, k_rec=k_rec, N_obs=N, mesures=mes, marge=marge,
               fam=fam, montant_enfant=montant, fam_cout=fam_cout, qf_actuel=qf_actuel, cible_fam=cible_fam,
               qf1_vs_actuel=qf1_cout, r50=f.attrs["r50"], phi_c=f.attrs["phi_c"], phi_s=f.attrs["phi_s"],
               couples=f.attrs["couples"], enfants=f.attrs["enfants"],
               base_old=tot(old["R"]), base_new=tot(y), pens_brut=tot(old["P"]),
               csg_pens=tot(old["t"] * old["P"]))
    parts = 1 + f.couple.values + hp_old(f.k.values) / 2 + 0.5 * f["T"].values
    tr = np.searchsorted(OLD_S, old["R"] / parts, side="right") - 1
    res["tmi_foyers"] = [float(w[tr == i].sum() / 1e6) for i in range(5)]
    res["tmi_ir"] = [float((w * old["ir"])[tr == i].sum() / 1e9) for i in range(5)]
    zz = np.linspace(SMIC_Z, 3 * SMIC_Z, 200)
    res["gain_min_pts"] = float(min((cas_old(z / Z_W)[0] - impot_new(z - FORFAIT, r)) / z for z in zz))
    zz = np.linspace(3 * SMIC_Z, 500000, 2000)
    gg = np.array([cas_old(z / Z_W)[0] - impot_new(z - FORFAIT, r) for z in zz])
    res["perdants_des_z"] = float(zz[np.argmax(gg < 0)]) if (gg < 0).any() else None
    res["perdants_jusqu_a"] = (float(zz[len(gg) - 1 - np.argmax((gg < 0)[::-1])]) if (gg < 0).any() else None)
    res["_f"], res["_old"], res["_n"], res["_y"], res["_sp"] = f, old, n, y, sp
    cache[key] = res
    return res


VARIANTES = {
    "central": {},
    "capital au prorata": dict(capital="prorata"),
    "capital en haut": dict(capital="haut"),
    "foyers mixtes": dict(types="mixtes"),
    "sans dispersion": dict(disp=0.0),
    "dispersion ±50 %": dict(disp=0.50),
    "quotient conjugal 10,6": dict(qc="bas"),
    "quotient conjugal 13,5": dict(qc="haut"),
    "couples : pente 0,8": dict(pente=0.8),
    "couples : pente 1,5": dict(pente=1.5),
    "couples : pente 3": dict(pente=3.0),
    "indépendants calés (113,9)": dict(ind_cale=True),
    "CSG du modèle (227,4)": dict(csg="modele"),
    "familles : moins de 3e enfant": dict(kids={1: 0.50, 2: 0.40, 3: 0.08, 4: 0.02}),
}
SENSI = {"sans recalage (kappa = 1)": dict(recalage="aucun"),
         "enveloppe Insee 16,6": dict(enveloppe="insee"),
         "enfants plus en haut (beta 1)": dict(beta=1.0), "enfants plus en bas (beta -1)": dict(beta=-1.0),
         "crédit d'impôt par enfant (Insee 2019)": dict(famille="credit"),
         "1 part par enfant jusqu'au 3e": dict(famille="quotient1"),
         "quotient familial actuel": dict(famille="quotient_actuel"),
         "décote 5 %": dict(decote=0.05), "décote 25 %": dict(decote=0.25),
         "taux du haut 45 %": dict(tmax=0.45), "taux du haut 50 %": dict(tmax=0.50),
         "taux au premier euro 0 %": dict(r0=0.0)}


def grille(r, pas=10000, haut=200000):
    """Salarié seul, sans enfant : taux marginaux et moyens (impôt / z) avant et après, par pas de z."""
    lignes = []
    for z in list(range(pas, haut + 1, pas)) + [300000, 500000]:
        W = z / Z_W
        e = 1.0
        o0, o1 = cas_old(W)[0], cas_old(W + e / Z_W)[0]
        y = z - FORFAIT
        n0, n1 = impot_new(y, r), impot_new(y + e, r)
        lignes.append(dict(z=z, smic=z / SMIC_Z, tm_old=(o1 - o0) / e, tm_new=(n1 - n0) / e, tmoy_old=o0 / z,
                           tmoy_new=n0 / z, gain=o0 - n0))
    return pd.DataFrame(lignes)


def cas_types(r, fam="abattement", montant=0.0):
    """Cas types sur une même définition du revenu (z = revenu après cotisations, pension brute)."""
    out = []
    for s in (1, 2, 3):
        W = s * SMIC_W
        z = Z_W * W
        y = z - FORFAIT
        for lab, kids, T in (("seul", 0, 0), ("parent isolé, 1 enfant", 1, 1), ("parent isolé, 2 enfants", 2, 1)):
            o = cas_old(W, kids, T)[0]
            n = impot_famille(y, 0, kids, T, 0, r, fam, montant)[0]
            out.append(dict(cas=f"{s} Smic, {lab}", z=z, avant=o, apres=n, gain=o - n))
        # couple : deux salaires (s Smic et s/2 Smic), 0 et 2 enfants
        for kids in (0, 2, 3):
            W1, W2 = s * SMIC_W, 0.5 * s * SMIC_W
            ni = NI_W * np.array([W1, W2])
            R = (ni - np.minimum(np.clip(0.10 * ni, DED_MIN, DED_MAX), ni)).sum()
            o = ir_old(np.atleast_1d(R), 2, hp_old(np.atleast_1d(kids)), np.zeros(1), np.ones(1, bool))[0]
            o += 0.097 * AB_CSG * (W1 + W2)
            y1, y2 = Z_W * W1 - FORFAIT, Z_W * W2 - FORFAIT
            n = impot_famille(y1, y2, kids, 0, 1, r, fam, montant)[0]
            out.append(dict(cas=f"couple {s} + {s / 2:g} Smic, {kids} enf.", z=Z_W * (W1 + W2), avant=o, apres=n,
                            gain=o - n))
    # retraités seuls : pension brute P (CSG au taux du RFR)
    for P in (15000, 20000, 30000, 45000):
        t, dd = 0.083, 0.059
        for seuil, maj, tt, de in CSG_RET:
            if P * (1 - de) * 0.9 <= seuil:
                t, dd = tt, de
                break
        ni = P * (1 - dd)
        R = ni - np.minimum(np.minimum(np.maximum(0.10 * ni, ABP_MIN), ABP_MAX), ni)
        o = ir_old(np.atleast_1d(R), 1, np.zeros(1), np.zeros(1), np.zeros(1, bool))[0] + (t + 0.005 * (t > 0)) * P
        n = impot_new(P, r)
        out.append(dict(cas="retraité seul, pension brute " + f"{P:,.0f} €".replace(",", " "), z=P, avant=o, apres=n,
                        gain=o - n))
    return pd.DataFrame(out)


def main():
    SORTIES.mkdir(exist_ok=True)
    res = {}
    for nom, v in {**VARIANTES, **SENSI}.items():
        p = {**CENTRAL, **v}
        res[nom] = simule(p)
        print(f"{nom:32s} theta {res[nom]['theta']:.3f} kappa {res[nom]['kappa']:.3f} gain {100 * res[nom]['gain']:.2f} marge {res[nom]['marge']:.2f}"
              f" enfant {res[nom]['montant_enfant']:.0f} € coût {res[nom]['fam_cout']:.1f} taux {[round(100 * t, 1) for t in res[nom]['taux']]} gain min {100 * res[nom]['gain_min_pts']:.2f}"
              f" perdants dès {res[nom]['perdants_des_z']}")
    c = res["central"]
    g = grille(np.array(c["taux"]))
    ct = cas_types(np.array(c["taux"]), c["fam"], c["montant_enfant"])
    g.to_csv(SORTIES / "grille_10000.csv", index=False)
    ct.to_csv(SORTIES / "cas_types.csv", index=False)
    TAB_NICHES.to_csv(SORTIES / "niches.csv", index=False)
    x = foyers(CENTRAL).attrs["x"]
    x[["tranche", "foyers", "rfr", "sal", "pen", "ind", "cap", "impot_net_keur"]].to_csv(SORTIES / "ircom_base.csv",
                                                                                         index=False)
    clean = {k: {kk: vv for kk, vv in v.items() if not kk.startswith("_")} for k, v in res.items()}
    out = dict(
        resultats=clean,
        budget=dict(IR_brut=IR_BRUT, RICI=RICI, IR_net=IR_NET, CI_etr=CI_ETR, CSG_ccss=CSG_CCSS,
                    CSG_ccss_total=sum(CSG_CCSS.values()), CSG_modele=CSG_MODELE, CRDS=CRDS, CEHR_bar=CEHR_BAR,
                    E_ext=E_EXT, R_supp=R_SUPP, DP_supp=DP_SUPP, DP_kept=DP_KEPT, dons_old=DONS_OLD,
                    dons_new=DONS_NEW, G_R=G_R, RICI_kept_new=RICI_KEPT_NEW, livrets=LIVRETS, assurance_vie=ASSVIE,
                    FR_exces=FR_EXCES),
        smic_z=SMIC_Z,
        tmi_obs=dict(foyers=[13.132, 20.931, 6.868, 0.434, 0.061], impot_net=[-0.60, 12.66, 48.86, 17.79, 12.54]),
    )
    (SORTIES / "ir_simple.json").write_text(json.dumps(out, indent=1, ensure_ascii=False, default=float))
    print(json.dumps(out["budget"], indent=1, ensure_ascii=False, default=float))
    print("mesures", {k: round(v, 2) for k, v in c["mesures"].items()}, "montant/enfant", round(c["montant_enfant"]),
          "coût enfants", round(c["fam_cout"], 2), "QF actuel", round(c["qf_actuel"], 2))
    print("S0", c["S0"], "obs_equiv", c["obs_equiv"], "R0", c["R0"], "cible", c["cible"])
    print("couples", c["couples"], "enfants", c["enfants"], "phi", c["phi_c"], c["phi_s"])
    print(g.round(3).to_string())
    print(ct.round(0).to_string())


if __name__ == "__main__":
    main()
