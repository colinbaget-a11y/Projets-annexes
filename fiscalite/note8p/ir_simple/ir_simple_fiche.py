"""Écrit les chiffres et tableaux de la fiche (fiche/valeurs.tex, fiche/tab_*.tex) à partir des sorties de
ir_simple.py : aucun chiffre de résultat n'est recopié à la main dans fiche/fiche_ir_simple.tex.

Lancer depuis fiscalite/ après ir_simple.py :  python3 note8p/ir_simple/ir_simple_fiche.py
"""
import json
from pathlib import Path

import pandas as pd

ICI = Path(__file__).resolve().parent
S = ICI / "sorties"
F = ICI / "fiche"
d = json.loads((S / "ir_simple.json").read_text())
R = d["resultats"]
c = R["central"]


def tn(r):
    """Taux du haut neutre (avant arrondi), sauf quand la neutralité casserait la progressivité."""
    return r["tmax_neutre"] if r["tmax_neutre"] >= r["taux"][3] else r["tmax"]
b = d["budget"]


def fr(v, n=1):
    s = f"{v:,.{n}f}".replace(",", "X").replace(".", ",").replace("X", "\\,")
    return s.replace("-", "−")


def pct(v, n=1):
    return fr(100 * v, n)


def euros(v):
    return fr(round(v / 10) * 10, 0)


V = {
    "IRbrut": fr(b["IR_brut"]), "RICI": fr(b["RICI"]), "IRnet": fr(b["IR_net"]),
    "CSGccss": fr(b["CSG_ccss_total"]), "CSGact": fr(b["CSG_ccss"]["activite"]),
    "CSGret": fr(b["CSG_ccss"]["retraites"]), "CSGcho": fr(b["CSG_ccss"]["chomage"]),
    "CSGinv": fr(b["CSG_ccss"]["invalidite_ij"] + b["CSG_ccss"]["autres_rempl"]),
    "CSGmod": fr(b["CSG_modele"]), "CRDS": fr(b["CRDS"]), "CEHR": fr(b["CEHR_bar"]),
    "Rzero": fr(c["R0"]), "RzeroC": fr(c["R0"] + b["CEHR_bar"]),
    "RzeroMod": fr(b["IR_net"] + b["CSG_modele"] + b["CRDS"] + b["CEHR_bar"]),
    "CIetr": fr(b["CI_etr"]), "Eext": fr(b["E_ext"]), "Rsupp": fr(b["R_supp"]), "DPsupp": fr(b["DP_supp"]),
    "DPkept": fr(b["DP_kept"]), "DonsGain": fr(b["dons_old"] - b["dons_new"]), "GR": fr(b["G_R"]),
    "RICIkept": fr(b["RICI_kept_new"]), "Livrets": fr(b["livrets"]), "AV": fr(b["assurance_vie"]),
    "FRexces": fr(b["FR_exces"]),
    "Kappa": fr(c["kappa"], 3), "Szero": fr(c["s0"]), "SzeroIR": fr(c["S0"]["ir"]),
    "SzeroCSG": fr(c["S0"]["csg"] + c["S0"]["crds"]), "ObsEq": fr(c["obs_equiv"]),
    "ObsIR": fr(b["IR_brut"] - b["CI_etr"] + b["DP_supp"] + b["DP_kept"]),
    "ObsCSG": fr(b["CSG_ccss_total"] + b["CRDS"]),
    "Cible": fr(c["cible"]), "Theta": fr(c["theta"], 2),
    "Rzr": pct(c["taux"][0]), "Rvingt": pct(c["taux"][1]), "Rquarante": pct(c["taux"][2]),
    "Rsoixante": pct(c["taux"][3]), "Tmax": pct(c["taux"][4]),
    "QC": fr(c["mesures"]["quotient_conjugal"]), "QFenf": fr(c["mesures"]["quotient_familial_enfants"]),
    "AbPens": fr(c["mesures"]["abattement_pensions"]), "Forfait": fr(c["mesures"]["forfait_500"]),
    "CSGretAl": fr(c["mesures"]["csg_retraites_92"]), "HS": fr(c["mesures"]["heures_sup"]),
    "QCbas": fr(tn(R["quotient conjugal 10,6"]) * 100), "QChaut": fr(tn(R["quotient conjugal 13,5"]) * 100), "FamCout": fr(c["fam_cout"]), "Abat": euros(c["montant_enfant"]),
    "AbatMod": euros(R["abattement calé sur le modèle"]["montant_enfant"]),
    "CoutMod": fr(R["abattement calé sur le modèle"]["fam_cout"]),
    "TmaxMod": pct(tn(R["abattement calé sur le modèle"])),
    "AbatInsee": euros(R["abattement calé sur l'Insee"]["montant_enfant"]),
    "TmaxInsee": pct(tn(R["abattement calé sur l'Insee"])),
    "TmaxNeutre": fr(100 * c["tmax_neutre"], 1), "Marge": fr(c["marge"], 1), "QFmod": fr(c["qf_actuel"]),
    "Credit": euros(R["crédit d'impôt par enfant (Insee 2019)"]["montant_enfant"]),
    "TmaxQFun": pct(tn(R["1 part par enfant jusqu'au 3e"])),
    "TmaxQFact": pct(tn(R["quotient familial actuel"])),
    "CoutQFun": fr(R["1 part par enfant jusqu'au 3e"]["fam_cout"]),
    "CoutQFact": fr(R["quotient familial actuel"]["fam_cout"]),

    "GainMin": fr(100 * c["gain_min_pts"], 1),
    "MargeGdeux": fr(R["gain 2 points"]["marge"]), "TmaxGdeux": pct(tn(R["gain 2 points"])),
    "TmaxGdeuxcinq": pct(tn(R["gain 2,5 points"])), "TmaxGtroiscinq": pct(tn(R["gain 3,5 points"])),
    "TmaxDcinq": pct(tn(R["décote 5 %"])), "TmaxDvingtcinq": pct(tn(R["décote 25 %"])),
    "TmaxRzero": pct(tn(R["taux au premier euro 0 %"])),
    "TMIsim": fr(c["tmi_foyers"][2]), "TMIhautsim": fr(sum(c["tmi_foyers"][3:]), 2),
    "TMIobs": fr(d["tmi_obs"]["foyers"][2]), "TMIhautobs": fr(sum(d["tmi_obs"]["foyers"][3:]), 2),
    "BaseOld": fr(c["base_old"], 0), "BaseNew": fr(c["base_new"], 0), "PensBrut": fr(c["pens_brut"], 0),
    "SmicZ": euros(d["smic_z"]),
}
V["AbatBas"] = euros(c["montant_enfant"] * c["taux"][0])
V["AbatHaut"] = euros(c["montant_enfant"] * c["taux"][-1])
pot = (c["mesures"]["quotient_conjugal"] + c["mesures"]["forfait_500"] + c["mesures"]["abattement_pensions"]
       + c["mesures"]["quotient_familial_enfants"]
       + c["mesures"]["heures_sup"]
       + c["mesures"]["csg_retraites_92"] + b["E_ext"] + b["G_R"] + b["DP_supp"])
V["PotBrut"] = fr(pot)
V["PotExt"] = fr(b["E_ext"] + b["G_R"] + b["DP_supp"])
V["PotExtDec"] = fr(0.85 * (b["E_ext"] + b["G_R"] + b["DP_supp"]))
cle = ["central", "capital au prorata", "capital en haut", "foyers mixtes", "sans dispersion", "dispersion ±50 %",
       "quotient conjugal 10,6", "quotient conjugal 13,5", "couples : pente 0,8", "couples : pente 1,5",
       "indépendants calés (113,9)", "CSG du modèle (227,4)", "recalage additif", "familles : moins de 3e enfant"]
vals = [R[k]["tmax"] for k in cle]
V["TmaxMin"], V["TmaxMax"] = pct(min(vals)), pct(max(vals))
V["TmaxPenteTrois"] = pct(tn(R["couples : pente 3"]))
V["TMIhautPenteTrois"] = fr(sum(R["couples : pente 3"]["tmi_foyers"][3:]), 2)
(F / "valeurs.tex").write_text("".join(f"\\newcommand{{\\v{k}}}{{{v}}}\n" for k, v in V.items()))

# tableau des taux tous les 10 000 €
g = pd.read_csv(S / "grille_10000.csv")
g = g[g.z.isin(list(range(10000, 160001, 10000)) + [200000, 300000, 500000])].reset_index(drop=True)
half = (len(g) + 1) // 2
lignes = []
for i in range(half):
    cells = []
    for j in (i, i + half):
        if j < len(g):
            r = g.iloc[j]
            cells += [fr(r.z / 1000, 0), pct(r.tm_old, 0), pct(r.tm_new, 0), pct(r.tmoy_old), pct(r.tmoy_new),
                      euros(r.gain)]
        else:
            cells += [""] * 6
    lignes.append(" & ".join(cells) + r" \\")
(F / "tab_grille.tex").write_text("\n".join(lignes) + "\n")

# cas types
ct = pd.read_csv(S / "cas_types.csv")
garde = ["1 Smic, seul", "1 Smic, parent isolé, 1 enfant", "2 Smic, seul", "3 Smic, seul",
         "3 Smic, parent isolé, 1 enfant", "couple 2 + 1 Smic, 0 enf.", "couple 2 + 1 Smic, 2 enf.", "couple 3 + 1.5 Smic, 0 enf.", "couple 3 + 1.5 Smic, 3 enf.",
         "retraité seul, pension brute 15 000 €", "retraité seul, pension brute 30 000 €",
         "retraité seul, pension brute 45 000 €"]
ct = ct.set_index("cas").loc[garde].reset_index()
ct["cas"] = ct.cas.str.replace("1.5", "1,5").str.replace("enf.", "enfants").str.replace(" €", "~€")
(F / "tab_cas.tex").write_text("\n".join(
    f"{r.cas} & {euros(r.z)} & {euros(r.avant)} & {euros(r.apres)} & {euros(r.gain)} \\\\" for r in ct.itertuples())
    + "\n")

# robustesse
noms = {"central": "Central", "capital au prorata": "Capital au PFU au prorata", "capital en haut":
        "Capital au PFU en haut", "foyers mixtes": "Foyers mixtes (salaires et pensions)", "sans dispersion":
        "Sans dispersion dans la tranche", "dispersion ±50 %": "Dispersion ±50 %", "quotient conjugal 10,6":
        "Coût du QC 10,6 (bas CPO)", "quotient conjugal 13,5": "Coût du QC 13,5 (haut CPO)", "couples : pente 0,8":
        "Couples : pente 0,8", "couples : pente 1,5": "Couples : pente 1,5", "couples : pente 3":
        "Couples : pente 3 (rejetée)", "indépendants calés (113,9)": "Indépendants calés sur 113,9",
        "CSG du modèle (227,4)": "CSG du modèle (R₀ = 227,4)", "recalage additif": "Recalage additif",
        "familles : moins de 3e enfant": "Moins de familles nombreuses",
        "abattement calé sur l'Insee": "Abattement calé sur l'Insee (16,6)",
        "abattement calé sur le modèle": "Abattement calé sur le modèle (11,2)",
        "crédit d'impôt par enfant (Insee 2019)": "Crédit d'impôt par enfant, même coût",
        "1 part par enfant jusqu'au 3e": "1 part par enfant jusqu'au 3e",
        "quotient familial actuel": "Quotient familial actuel", "décote 5 %": "Décote 5 %",
        "décote 25 %": "Décote 25 %", "gain 2 points": "Gain 2 points (taux plat, marge)",
        "gain 2,5 points": "Gain 2,5 points", "gain 3,5 points": "Gain 3,5 points",
        "taux au premier euro 0 %": "Taux au premier euro 0 %"}
lignes = []
for k, lab in noms.items():
    r = R[k]
    lignes.append(f"{lab.replace('%', chr(92) + '%').replace('₀', '$_0$')} & {pct(tn(r))} & "
                  f"{fr(sum(r['tmi_foyers'][3:]), 2)} & {euros(r['montant_enfant']) if r['montant_enfant'] else '--'} & {fr(r['fam_cout'])} \\\\")
(F / "tab_robu.tex").write_text("\n".join(lignes) + "\n")
print(f"{len(V)} valeurs ; tableaux écrits dans {F}")
