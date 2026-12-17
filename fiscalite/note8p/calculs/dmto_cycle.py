"""Droits de mutation : passage des ventes de 2025 à une moyenne de cycle (décision de l'auteur du 17/12/2026).

Méthode : droits de mutation des collectivités en % du PIB, année par année (calculs/donnees_dmto_pib.csv : Insee,
tableau 3.217, et PIB en valeur) ; moyenne sur la période `foncier.dmto_cycle.periode` de parametres.json ; appliquée au
PIB de 2025. L'année 2025 est ramenée au taux permanent par le même rapport que le chiffrage aux ventes de 2025
(RAP_PERM de foncier_calculs.py : taux permanent / perçu avec la majoration temporaire). Les autres années de la
période doivent être à taux légal homogène (4,5 % départemental : 2016-2024) ; aucune correction de taux n'est faite ici.
Le coût aux ventes de 2025 (D_FR de foncier_calculs.py, 16,15 Md€) est multiplié par
    coefficient = moyenne(ratio de la période, 2025 au taux permanent) / (ratio de 2025 au taux permanent),
ce qui garde le périmètre du chiffrage (OFGL) : la série de l'Insee ne sert que d'indice.
Sans la clé `foncier.dmto_cycle`, coefficient = 1 (ventes de 2025).
"""
import csv
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent


def serie():
    """{année: (droits, PIB)} en Md€ courants."""
    rows = [r for r in csv.reader(open(ICI / "donnees_dmto_pib.csv", encoding="utf-8")) if r and not r[0].startswith("#")]
    return {int(r[0]): (float(r[1]), float(r[2])) for r in rows[1:]}


def moyenne(debut, fin, rap_perm):
    """Moyenne des droits en % du PIB sur debut-fin, 2025 ramené au taux permanent ; coefficient associé."""
    s = serie()
    ratio = {a: 100 * d / y * (rap_perm if a == 2025 else 1.0) for a, (d, y) in s.items()}
    m = sum(ratio[a] for a in range(debut, fin + 1)) / (fin - debut + 1)
    return dict(periode=[debut, fin], moyenne_pct_pib=m, ratio_2025_taux_permanent_pct=ratio[2025],
                coefficient=m / ratio[2025])


def coefficient(rap_perm):
    """Coefficient appliqué au coût « ventes de 2025 » ; 1 si parametres.json n'a pas de clé foncier.dmto_cycle."""
    par = json.loads((ICI.parent / "parametres.json").read_text(encoding="utf-8"))["foncier"].get("dmto_cycle")
    if not par:
        return 1.0, None
    r = moyenne(par["periode"][0], par["periode"][1], rap_perm)
    r["ratios_pct_pib"] = {a: 100 * d / y for a, (d, y) in serie().items()}
    r["variantes"] = {f"{a}-{b}": moyenne(a, b, rap_perm) for a, b in ((2016, 2025), (2015, 2025), (2021, 2025),
                                                                         (2000, 2025), (1995, 2025))}
    return r["coefficient"], r
