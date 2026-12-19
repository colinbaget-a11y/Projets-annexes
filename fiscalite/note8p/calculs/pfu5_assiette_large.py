"""PFU à assiette large (orientations du 18/12/2026, soir ; scénario central du 19/12/2026 : 30 %, livrets hors de
l'assiette, variante à 28 % avec les livrets) : taux atteignable à recettes constantes.

Principe. Chaque revenu financier qui entre dans le prélèvement forfaitaire unique (PFU) paie le même taux. Les
avantages supprimés rapportent ΔR au taux actuel ; on rend ΔR en baissant la part « impôt sur le revenu » du PFU
(12,8 %) sur toute l'assiette élargie B. La baisse vaut Δi = ΔR / B et le PFU passe de 31,4 % à 31,4 % − Δi.
Les prélèvements sociaux gardent leur taux de 2026 (18,6 % ; 17,2 % sur l'assurance-vie, l'épargne logement et le PEP,
exclus de la hausse de 2026) : la baisse porte sur l'impôt, pas sur la CSG (choix de présentation, discuté en sortie).

Ce qui n'est PAS compté comme recette nouvelle : les revenus déjà imposés au PFU (assurance-vie de moins de huit ans,
PEL et CEL ouverts depuis 2018, gains des PER), les prélèvements sociaux déjà payés (assurance-vie, épargne logement,
épargne salariale, PEP), l'entrée de l'intéressement et de la participation (comptée dans la réforme de l'impôt sur le
revenu, dépense 120108), la déduction des versements sur un PER (report d'impôt, gardée dans la réforme de l'IR).

Étiquettes : [D] donnée publiée, [H] hypothèse des auteurs, [R] résultat du calcul.
Sorties : sorties/pfu5.json et sorties/pfu5.md. Montants en Md€ de 2025.
"""
import csv
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
VM = {r["code"]: r for r in csv.DictReader(open(ICI / "ir_simple/donnees/vm_plf2027_tome2.csv", encoding="utf-8"))}


def vm(code, col="p2027"):
    v = VM[code][col]
    if v in ("nc", "-", "ε", ""):
        v = VM[code]["p2026"] if col == "p2027" else "0"
    return 0.0 if v in ("nc", "-", "ε", "") else float(v) / 1000


fr = lambda x, d=2: f"{x:,.{d}f}".replace(",", " ").replace(".", ",")
G = 1.03                     # [H] croissance nominale, revenus 2024 portés en 2025 (convention de la note)
IR, PS, PS_EXCLUS = 0.128, 0.186, 0.172      # [D] CGI art. 200 A ; LFSS 2026 (CSG 9,2 → 10,6 %, hors assurance-vie, PEL/CEL, PEP)
PFU0 = IR + PS

# ------------------------------------------------------------------ 1. Données
D = {}
# Revenus déjà au PFU : 79,6 Md€ déclarés pour 2024 (dividendes 50, plus-values 19, intérêts 10) [D], +3 % [H]
D["base_pfu_actuelle"] = 79.6 * G
# Livrets : encours fin 2025 [D] (Banque de France, rapport sur l'épargne réglementée 2025 ; CDC, déc. 2025)
D["encours_livret_a_bleu"], D["encours_ldds"], D["encours_lep"] = 440.0, 165.0, 83.8
D["taux_livret_a"], D["taux_lep"] = 0.017, 0.025        # [D] taux au 1er août 2026 (arrêté du 28/07/2026) ; gardés constants [H]
# Assurance-vie : produits déclarés en 2025 sur les revenus de 2024 (DGFiP, totaux des cases 2042) [D]
AV_PLUS8 = {"2CH": 1.9465, "2DH": 4.2660, "2UU": 0.5145}      # contrats de huit ans et plus (2UU = 2VV + 2WW)
AV_MOINS8 = {"2ZZ": 0.9099, "2XX": 0.0992, "2YY": 0.0420}    # moins de huit ans : déjà au PFU ou au prélèvement libératoire
D["av_produits_plus8"] = sum(AV_PLUS8.values()) * G
D["av_produits_moins8"] = sum(AV_MOINS8.values()) * G
# Coûts des Voies et moyens, PLF 2027, tome II (prévision 2027, sinon 2026) [D] ; coûts mesurés contre le barème de l'IR
DF = {"140119": "Assurance-vie (taux de 7,5 % et abattement après huit ans)",
      "140109": "Épargne salariale : revenus des plans",
      "150701": "Épargne salariale : gains de cession des titres",
      "140123": "Plans d'épargne populaire (PEP)",
      "140122": "FCPR et sociétés de capital-risque (revenus)",
      "140120": "Contrats d'assurance investis en actions d'avant 2014",
      "140126": "Impatriés : 50 % des revenus de capitaux étrangers",
      "150712": "Impatriés : 50 % des plus-values étrangères",
      "150515": "Abattement de 500 000 € des dirigeants de PME partant à la retraite",
      "150518": "Abattement majoré des titres de PME (régime d'avant 2018)",
      "140101": "Épargne logement d'avant 2018",
      "140102": "Livret A", "140103": "Livret bleu", "140104": "LDDS", "140106": "Livret jeune", "140105": "LEP",
      "140117": "PEA : dividendes capitalisés", "150708": "PEA : plus-values"}
D["vm"] = {c: dict(libelle=l, cout=round(vm(c), 3), fiabilite=VM[c]["fiabilite"]) for c, l in DF.items()}

# ------------------------------------------------------------------ 2. Assiettes nouvelles et recettes au taux actuel
lignes = []    # (clé, libellé, assiette nouvelle B [Md€], recette au taux actuel ΔR [Md€], statut, commentaire)

int_livrets = (D["encours_livret_a_bleu"] + D["encours_ldds"]) * D["taux_livret_a"]
# livret jeune : intérêts proportionnels à son coût fiscal (9 M€ contre 872 M€ pour A, bleu et LDDS) [H]
part_jeune = vm("140106") / (vm("140102") + vm("140103") + vm("140104"))
int_livrets *= 1 + part_jeune
lignes.append(("livrets", "Livrets A, bleu, LDDS et jeune : intérêts au PFU (impôt et prélèvements sociaux)",
               int_livrets, int_livrets * PFU0, "D×H",
               f"(440 + 165) Md€ × 1,7 % = {fr(605 * 0.017)}, livret jeune ajouté (+{fr(100 * part_jeune, 1)} %) ; taxés à 31,4 %"))
int_lep = D["encours_lep"] * D["taux_lep"]
LEP = ("lep", "Livret d'épargne populaire (si supprimé)", int_lep, int_lep * PFU0, "D×H", "83,8 Md€ × 2,5 %")

# Assurance-vie : impôt supplémentaire = coût Voies et moyens ; borné par un calcul direct
av_new_ir = IR * D["av_produits_plus8"]
av_bornes = (av_new_ir - 0.075 * D["av_produits_plus8"], av_new_ir)   # abattement nul / abattement couvrant tout
av_dr = vm("140119")
lignes.append(("assurance_vie", "Assurance-vie : fin du taux de 7,5 % et de l'abattement après huit ans",
               D["av_produits_plus8"] + D["av_produits_moins8"], av_dr, "D",
               f"coût VM {fr(av_dr)} ; calcul direct entre {fr(av_bornes[0])} et {fr(av_bornes[1])} ; "
               "les contrats de moins de huit ans (déjà au PFU) entrent dans l'assiette, sans recette nouvelle"))


def depuis_cout(cle, lib, codes, comm):
    dr = sum(vm(c) for c in codes)
    lignes.append((cle, lib, dr / IR, dr, "D/H", comm + f" ; assiette = coût / 12,8 % [H]"))


depuis_cout("epargne_salariale", "Épargne salariale : revenus et gains des plans (PEE, PERCO)", ("140109", "150701"),
            "PS déjà payés ; l'entrée (intéressement, participation) est comptée dans la réforme de l'IR")
depuis_cout("pep", "Plans d'épargne populaire", ("140123",), "fermés depuis 2003 ; PS déjà payés")
depuis_cout("autres", "Autres régimes : FCPR, contrats d'avant 2014, impatriés, abattements sur plus-values de titres",
            ("140122", "140120", "140126", "150712", "150515", "150518"), "coûts de l'ordre de la dizaine de M€")
# Épargne logement : rien en 2032 [H prudente] : les PEL d'avant 2018 atteignent tous douze ans en 2029 et sont alors
# imposés en droit actuel ; reste le CEL d'avant 2018, non isolé dans le coût publié.
lignes.append(("epargne_logement", "Épargne logement d'avant 2018", 0.0, 0.0, "H",
               f"coût 2027 : {fr(vm('140101'), 3)} ; s'éteint de lui-même (PEL de plus de douze ans imposés) ; CEL non compté"))


def taux(avec_lep, taux_livret=None, fuite_livrets=0.0):
    ls = list(lignes) + ([LEP] if avec_lep else [])
    B, dR = D["base_pfu_actuelle"], 0.0
    for cle, _, b, r, *_ in ls:
        if cle == "livrets" and (taux_livret is not None or fuite_livrets):
            k = (taux_livret / D["taux_livret_a"] if taux_livret else 1.0) * (1 - fuite_livrets)
            b, r = b * k, r * k
        B += b
        dR += r
    di = dR / B
    return dict(base=B, recette=dR, baisse_points=100 * di, pfu=100 * (PFU0 - di), part_ir=100 * (IR - di))


def taux_sans(cles_exclues):
    """Taux à recettes constantes quand certaines lignes restent hors de l'assiette (livrets non touchés)."""
    B, dR = D["base_pfu_actuelle"], 0.0
    for cle, _, b, r, *_ in lignes:
        if cle not in cles_exclues:
            B, dR = B + b, dR + r
    di = dR / B
    return dict(base=B, recette=dR, baisse_points=100 * di, pfu=100 * (PFU0 - di), part_ir=100 * (IR - di))


_PP = json.loads((ICI / "parametres.json").read_text(encoding="utf-8"))["pfu"]
R = {"lep_garde": taux(False), "lep_supprime": taux(True), "sans_livrets": taux_sans(("livrets",))}
SENS = {"livret_A_1,5 %": taux(False, 0.015), "livret_A_2,5 %": taux(False, 0.025),
        "livret_A_3 %": taux(False, 0.030),
        # Pas de scénario de fuite des livrets : aucun effet de comportement n'est chiffré (consigne) ; le sens de
        # l'effet (assiette plus étroite, taux à recettes constantes un peu plus haut) est dit dans le texte.
        "épargne salariale, PEP, autres : assiette = coût / 30 %": None}
# sensibilité de l'assiette des lignes tirées d'un coût : coût / 30 % au lieu de / 12,8 %
_b = D["base_pfu_actuelle"] + sum(b if c in ("livrets", "assurance_vie", "epargne_logement") else r / 0.30
                                   for c, _, b, r, *_ in lignes)
_dr = sum(r for *_, r, _, _ in [(l[0], l[1], l[2], l[3], l[4], l[5]) for l in lignes])
SENS["épargne salariale, PEP, autres : assiette = coût / 30 %"] = dict(base=_b, recette=_dr, baisse_points=100 * _dr / _b,
                                                                      pfu=100 * (PFU0 - _dr / _b), part_ir=100 * (IR - _dr / _b))

# Partage État / sécurité sociale (LEP gardé, taux exact)
c = R["lep_garde"]
gain_ps = int_livrets * PS
gain_ir_brut = c["recette"] - gain_ps
cout_ir = c["recette"]                         # la baisse rend tout ΔR, et elle porte sur l'impôt
etat, secu = gain_ir_brut - cout_ir, gain_ps   # partage au taux exact, livrets dans l'assiette (variante)

# Taux retenu et trajectoire (convention : avantages et taux par cinquièmes de 2028 à 2032)
# Décision du 19/12/2026 (parametres.json:pfu) : 30 %, livrets hors de l'assiette ; variante : 28 % avec les livrets.
T_RETENU = _PP["taux_retenu"]                    # [C]
c = R["lep_garde"] if _PP["livrets_dans_assiette"] else R["sans_livrets"]
marge = c["recette"] - (PFU0 - T_RETENU) * c["base"]
T_VAR = _PP["taux_variante_avec_livrets"]        # [C] variante : livrets dans l'assiette
marge_var = R["lep_garde"]["recette"] - (PFU0 - T_VAR) * R["lep_garde"]["base"]
marge_30_avec_livrets = R["lep_garde"]["recette"] - (PFU0 - T_RETENU) * R["lep_garde"]["base"]
traj = {str(a): round(min(1.0, max(0.0, (a - 2027) / 5)) * marge, 3) for a in range(2027, 2041)}
pfu_annee = {str(a): round(100 * (PFU0 - min(1.0, max(0.0, (a - 2027) / 5)) * (PFU0 - T_RETENU)), 2)
             for a in range(2027, 2041)}

# Valeur de l'exception PEA : avantage = la seule part impôt (les PS sont payés)
pea_avantage = {"aujourd'hui": 100 * IR, "réforme": 100 * (T_RETENU - PS)}
# Bénéfice distribué : IS 25 % puis PFU
distrib = {"aujourd'hui": 25 + 75 * PFU0, "réforme": 25 + 75 * T_RETENU}

out = dict(note=__doc__, donnees=D, lignes=[dict(cle=a, libelle=b, assiette=round(x, 3), recette_taux_actuel=round(y, 3),
                                                  statut=s, calcul=m) for a, b, x, y, s, m in lignes + [LEP]],
           resultats=R, sensibilites=SENS, partage=dict(etat=round(etat, 3), securite_sociale=round(secu, 3)),
           taux_retenu=T_RETENU, marge_taux_retenu=round(marge, 3), trajectoire_solde=traj, pfu_par_annee=pfu_annee,
           pea_avantage_points=pea_avantage, benefice_distribue=distrib,
           livrets_dans_assiette=_PP["livrets_dans_assiette"],
           variante_avec_livrets=dict(taux=T_VAR, marge=round(marge_var, 3), benefice_distribue=25 + 75 * T_VAR,
                                      marge_au_taux_retenu=round(marge_30_avec_livrets, 3)),
           av_calcul_direct=[round(x, 3) for x in av_bornes])
(ICI / "sorties/pfu5.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

f = lambda x, d=2: f"{x:,.{d}f}".replace(",", " ").replace(".", ",")
md = ["# PFU à assiette large : taux à recettes constantes (pfu5_assiette_large.py)", "",
      "| Ligne | Assiette nouvelle | Recette au taux actuel | Statut | Calcul |", "|---|---:|---:|---|---|",
      f"| Revenus déjà au PFU | {f(D['base_pfu_actuelle'])} | — | D/H | 79,6 × 1,03 |"]
md += [f"| {b} | {f(x)} | {f(y)} | {s} | {m} |" for a, b, x, y, s, m in lignes + [LEP]]
md += ["", "| Cas | Assiette | Recette rendue | Baisse (points) | PFU | dont impôt |", "|---|---:|---:|---:|---:|---:|"]
md += [f"| {k} | {f(v['base'])} | {f(v['recette'])} | {f(v['baisse_points'])} | {f(v['pfu'])} | {f(v['part_ir'])} |"
       for k, v in list(R.items()) + list(SENS.items())]
md += ["", f"Partage (LEP gardé) : État {f(etat)} Md€, sécurité sociale +{f(secu)} Md€.",
       f"Taux retenu {f(100 * T_RETENU, 1)} % ({'livrets dans' if _PP['livrets_dans_assiette'] else 'livrets hors de'} l'assiette) : marge {f(marge)} Md€ par an à partir de 2032.",
       f"Variante, livrets dans l'assiette (LEP gardé) : à {f(100 * T_VAR, 1)} %, marge {f(marge_var)} Md€ ; à {f(100 * T_RETENU, 1)} %, marge {f(marge_30_avec_livrets)} Md€.",
       f"PFU par année : " + " ; ".join(f"{a} {f(v, 1)}" for a, v in pfu_annee.items() if int(a) <= 2032),
       f"Avantage du PEA (points d'impôt évités) : {f(pea_avantage['aujourd\'hui'], 1)} → {f(pea_avantage['réforme'], 1)}.",
       f"Bénéfice distribué, total prélevé : {f(distrib['aujourd\'hui'], 1)} → {f(distrib['réforme'], 1)} %."]
(ICI / "sorties/pfu5.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print("\n".join(md))
