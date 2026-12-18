"""Inventaire des dépenses fiscales touchant l'impôt sur les sociétés (orientations du 18/12/2026, soir).

Source : Voies et moyens, PLF 2027, tome II, tel qu'extrait dans ir_simple/donnees/vm_plf2027_tome2.csv (420 fiches ;
l'exhaustivité de l'extraction n'a pas été recontrôlée sur le document imprimé). Champ : codes 20xxxx à 32xxxx (impôts
sur les bénéfices, IR et IS, et IS seul). Chaque dépense reçoit une seule catégorie :
  A  déjà supprimée dans notre bloc (note du 18/12)       P3 comptée dans la partie III (Corentin)
  N  nouvelle suppression (crédits sectoriels et niches dérogatoires restantes)
  X  arbitrage à rendre (montant important, logique propre)  L  politique du logement (prêts aidés, HLM)
  S  régime d'organisme ou de transparence (pas une niche au sens de la note)
  E  éteinte ou en extinction en droit actuel (rien à gagner en 2028)   I  dépense de l'IR des exploitants (hors IS)
Montant retenu : prévision 2027, à défaut 2026 (M€ courants, lus comme Md€ de 2025 à 3 % près).
Sorties : sorties/is7.json, sorties/is7.md.
"""
import csv
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
VM = {r["code"]: r for r in csv.DictReader(open(ICI / "ir_simple/donnees/vm_plf2027_tome2.csv", encoding="utf-8"))}


def m(code):
    for col in ("p2027", "p2026", "r2025"):
        v = VM[code][col]
        if v not in ("nc", "-", "ε", ""):
            return float(v) / 1000
    return 0.0


CAT = {
    # A : déjà dans notre bloc
    "200302": "A", "210325": "A", "320136": "A", "210322": "A",
    "320121": "A", "320129": "A", "320140": "A", "320135": "A", "320142": "A", "320128": "A", "320145": "A", "320148": "A",
    # P3 : partie III (CIR pour ses deux tiers, mécénat, zonages, crédit famille)
    "210309": "P3", "210308": "P3", "220104": "P3", "220109": "P3", "220102": "P3", "230602": "P3", "230606": "P3",
    "230608": "P3", "230605": "P3", "210305": "P3",
    # N : nouvelles suppressions
    "210316": "N", "210333": "N", "210318": "N", "250301": "N", "200311": "N", "210330": "N",
    "320113": "N", "320146": "N",          # outre-mer oubliées le 18/12 (Girardin IS, réduction en collectivités d'outre-mer)
    "320143": "N", "210203": "N", "320141": "N", "320147": "N", "230409": "N", "320122": "N", "230303": "N",
    "320118": "N", "230403": "N", "320138": "N", "230604": "N", "230609": "N", "220110": "N",
    # X : arbitrages
    "210326": "X", "320119": "X",
    # L : logement
    "210313": "L", "210321": "L", "210334": "L", "300102": "L",
    # S : organismes, transparence
    "300101": "S", "300110": "S", "300203": "S", "300204": "S", "300206": "S", "300208": "S", "300209": "S",
    "300210": "S", "300211": "S", "300303": "S", "320105": "S", "320115": "S", "320116": "S", "230607": "S",
    "230411": "S", "230101": "S", "210307": "S", "230601": "S",
    # E : éteintes ou en extinction (biens acquis avant, créances anciennes, échéance légale)
    "200310": "E", "200401": "E", "200402": "E", "200403": "E", "230102": "E", "230105": "E", "230106": "E",
    "310206": "E", "210324": "E", "210315": "E", "210328": "E", "210329": "E", "210332": "E", "320131": "E",
    "320149": "E", "230510": "E", "250201": "E",
}
NOTE = {
    "200310": "crédit innovation : prorogé jusqu'au 31/12/2027 seulement (LF 2025)",
    "200401": "suramortissement de 40 % des biens acquis en 2015-2017 : reste de l'amortissement d'achats passés",
    "210332": "amortissement du fonds commercial acquis en 2022-2025 : reste d'achats passés",
    "210324": "CICE supprimé en 2019 : créances anciennes",
    "210333": "industrie verte : prorogé jusqu'au 31/12/2028 (LF 2026, d'après Bercy)",
    "210316": "agriculture biologique : prorogé par la LF 2026, échéance non vérifiée",
    "210330": "haute valeur environnementale : certifications délivrées jusqu'en 2027",
    "220110": "zonage nouveau en 2027 : famille des zonages de la partie III, à lui signaler",
    "210326": "boîte à brevets (taux de 10 %) : gardée par décision du 18/12",
    "320119": "taxe au tonnage : régime européen, très volatil (1,44 Md€ en 2025, 0,32 prévu en 2027)",
    "300206": "SIIC : exonération contre obligation de distribuer (impôt payé par l'actionnaire)",
    "300210": "SPPICAV : même logique de transparence",
    "300102": "organismes HLM",
}
LIB = {"A": "Déjà supprimées dans notre bloc", "P3": "Comptées dans la partie III",
       "N": "Nouvelles suppressions", "X": "À arbitrer", "L": "Logement (hors champ)",
       "S": "Organismes et transparence (hors champ)", "E": "Éteintes ou en extinction", "I": "IR des exploitants"}

rows = []
for code, r in VM.items():
    if code[:2] not in ("20", "21", "22", "23", "25", "30", "31", "32"):
        continue
    cat = CAT.get(code, "I" if code[:2] in ("17", "19") else "?")
    rows.append(dict(code=code, titre=r["titre"], montant=round(m(code), 3), categorie=cat, note=NOTE.get(code, ""),
                     fiabilite=r["fiabilite"]))
non_classees = [x["code"] for x in rows if x["categorie"] == "?"]
assert not non_classees, non_classees

tot = {c: round(sum(x["montant"] for x in rows if x["categorie"] == c), 3) for c in LIB}
outre_mer_oubli = round(m("320113") + m("320146"), 3)
nouvelles_hors_om = round(tot["N"] - outre_mer_oubli, 3)
sous_echeance = round(m("210333") + m("210316") + m("210330"), 3)      # gain conditionnel à une reconduction
out = dict(note=__doc__, lignes=rows, totaux=tot, libelles=LIB, outre_mer_complement=outre_mer_oubli,
           nouvelles_hors_outre_mer=nouvelles_hors_om, dont_sous_echeance=sous_echeance,
           boite_brevets=dict(statique=m("210326"), realise_2025=float(VM["210326"]["r2025"]) / 1000),
           taxe_tonnage=dict(p2027=m("320119"), r2025=float(VM["320119"]["r2025"]) / 1000))
(ICI / "sorties/is7.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

f = lambda x: f"{x:.3f}".replace(".", ",")
md = ["# Niches touchant l'impôt sur les sociétés : inventaire (is7_niches.py)", ""]
for c, l in LIB.items():
    sel = [x for x in rows if x["categorie"] == c]
    if not sel:
        continue
    md += [f"## {l} : {f(tot[c])} Md€", "", "| Code | Dépense | Md€ | Note |", "|---|---|---:|---|"]
    md += [f"| {x['code']} | {x['titre'][:110]} | {f(x['montant'])} | {x['note']} |"
           for x in sorted(sel, key=lambda x: -x["montant"])]
    md.append("")
md += [f"Nouvelles suppressions : {f(tot['N'])} Md€, dont outre-mer oubliées le 18/12 {f(outre_mer_oubli)}, "
       f"dont crédits à échéance légale proche (industrie verte, bio, HVE) {f(sous_echeance)}."]
(ICI / "sorties/is7.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print("\n".join(md))
