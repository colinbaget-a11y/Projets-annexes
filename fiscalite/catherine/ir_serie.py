"""Impôt sur le revenu (célibataire sans enfant) en euros de 2026 par mois, pour les figures.
2002-2020 : OpenFisca-France (sorties/ir_openfisca.csv). Avant 2002 (salaire moyen seulement) : part de l'impôt dans le
net lue sur le graphique de S. Catherine, multipliée par le rapport moyen OpenFisca / Catherine de 2002-2006 pour éviter
une marche au raccord ; au SMIC, non reconstitué (None)."""
import csv
from pathlib import Path

D = Path(__file__).resolve().parent / "sorties"
IRO = {int(r["annee"]): r for r in csv.DictReader(open(D / "ir_openfisca.csv", encoding="utf-8"))}


def serie_ir(R, cle):
    """R : lignes de reconstitution*.csv ; cle : "moy" ou "smic". Renvoie la liste des impôts mensuels (ou None)."""
    of = {}
    for r in R:
        y = int(r["annee"])
        if y in IRO:
            of[y] = float(IRO[y]["ir_" + cle]) / float(IRO[y][cle + "_brut"]) * float(r["brut"])
    if cle == "moy":
        cath = {int(r["annee"]): float(r["net"]) * (1 - float(r["cath_net_apres_ir"]) / float(r["cath_net"])) for r in R}
        k = sum(of[y] for y in range(2002, 2007)) / sum(cath[y] for y in range(2002, 2007))
    out = []
    for r in R:
        y = int(r["annee"])
        out.append(of[y] if y in of else (cath[y] * k if cle == "moy" else None))
    return out
