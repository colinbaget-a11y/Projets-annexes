"""Refait le barème du nouvel impôt sur le revenu sans le modèle, à partir de deux fichiers.

Lancer depuis le dossier qui contient `5_donnees/` :   python3 4_programmes/refaire_bareme.py
Seule dépendance : numpy.

Entrées
  5_donnees/distribution_revenus.csv   900 foyers types tirés des 25 tranches de l'IRCOM (revenus de 2024) :
      poids    nombre de foyers représentés
      couple   1 si deux adultes
      enfants  nombre d'enfants à charge
      y1, y2   revenu annuel de chaque adulte dans le nouvel impôt, en euros : salaire après cotisations sociales
               moins 500 € de forfait, pension brute, bénéfice ; y2 = 0 pour une personne seule
  5_donnees/taux_marginal_actuel.csv   taux marginal réel d'aujourd'hui (impôt sur le revenu, CSG, CRDS, contribution
      sur les hauts revenus) d'un salarié seul sans enfant, par niveau de revenu y

Trois nombres sont donnés, non calculés ici (ils viennent des comptes publiés, voir fiches.pdf page 2) :
  234,7 Md€  recette à tenir ; 17,1 Md€ coût du quotient familial, rendu en abattement par enfant.
Trois nombres sont choisis : taux au premier euro 8 %, taux limite 48 %, forme m(y) = m0 + (M - m0) / (1 + (y_demi / y)^2).
Deux nombres sont calculés : y_demi (pour la recette) puis l'abattement par enfant (pour rendre 17,1 Md€).
"""
import csv
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent.parent / "5_donnees"
RECETTE, ENFANTS = 234.68, 17.1          # Md€
M0, M = 0.08, 0.48

d = {k: [] for k in ("poids", "couple", "enfants", "y1", "y2")}
for ligne in csv.DictReader(open(ICI / "distribution_revenus.csv", encoding="utf-8")):
    for k in d:
        d[k].append(float(ligne[k]))
w, cp, k, y1, y2 = (np.array(d[c]) for c in ("poids", "couple", "enfants", "y1", "y2"))
haut, bas = np.maximum(y1, y2), np.minimum(y1, y2)        # le parent le mieux payé, l'autre


def impot(y, y_demi):
    """T(y) = m0·y + (M − m0)·[y − y_demi·arctan(y / y_demi)] : primitive exacte du taux marginal."""
    y = np.maximum(y, 0.0)
    return M0 * y + (M - M0) * (y - y_demi * np.arctan(y / y_demi))


def recette(y_demi, abattement=0.0):
    """Md€. L'abattement des enfants est retiré du revenu du parent le mieux payé ; le reste passe sur l'autre."""
    ab = abattement * k
    reste = np.maximum(ab - haut, 0.0)
    t = impot(haut - ab, y_demi) + impot(bas - reste, y_demi) * cp
    return float((w * t).sum() / 1e9)


def dichotomie(f, lo, hi, cible, croissante):
    for _ in range(80):
        mi = (lo + hi) / 2
        if (f(mi) < cible) == croissante:
            lo = mi
        else:
            hi = mi
    return mi


print(f"Adultes : {(w * (1 + cp)).sum() / 1e6:.1f} millions ; enfants : {(w * k).sum() / 1e6:.1f} millions")
print(f"Assiette : {(w * (haut + bas * cp)).sum() / 1e9:.0f} Md€")

# 1. ce que rapporteraient les taux d'aujourd'hui sur cette assiette
ty, tm = np.loadtxt(ICI / "taux_marginal_actuel.csv", delimiter=",", skiprows=1, unpack=True)
cumul = np.r_[0.0, np.cumsum((tm[1:] + tm[:-1]) / 2 * np.diff(ty))] + tm[0] * ty[0]
actuel = lambda y: np.interp(np.maximum(y, 0), ty, cumul) + tm[-1] * np.maximum(y - ty[-1], 0)   # noqa: E731
r_auj = float((w * (actuel(haut) + actuel(bas) * cp)).sum() / 1e9)
base = (w * (haut + bas * cp)).sum() / 1e9
besoin = RECETTE + ENFANTS
print(f"Taux d'aujourd'hui sur l'assiette élargie : {r_auj:.1f} Md€, soit {100 * r_auj / base:.1f} % des revenus")
print(f"Recette nécessaire avant abattement : {besoin:.1f} Md€, soit {100 * besoin / base:.1f} % "
      f"-> taux plus bas de {100 * (1 - besoin / r_auj):.1f} % en moyenne")

# 2. y_demi : plus il est haut, plus le taux monte tard, moins l'impôt rapporte
y_demi = dichotomie(lambda v: recette(v), 1e3, 1e6, besoin, croissante=False)
print(f"y_demi = {y_demi:.0f} €  (recette {recette(y_demi):.1f} Md€)")

# 3. abattement par enfant qui rend exactement 17,1 Md€
sans = recette(y_demi)
abat = dichotomie(lambda a: sans - recette(y_demi, a), 0.0, 30000.0, ENFANTS, croissante=True)
print(f"Abattement par enfant = {abat:.0f} €  (recette finale {recette(y_demi, abat):.1f} Md€ pour {RECETTE:.1f})")

# 4. taux marginal à quelques niveaux, et écart maximal au taux d'aujourd'hui
marg = lambda y: M0 + (M - M0) / (1 + (y_demi / np.maximum(y, 1e-9)) ** 2)   # noqa: E731
for v in (10e3, 20e3, 30e3, 40e3, 60e3, 100e3, 160e3, 300e3):
    print(f"  y = {v:7.0f} € : nouveau {100 * marg(v):4.1f} %   aujourd'hui {100 * np.interp(v, ty, tm):4.1f} %")
ecart = marg(ty) - tm
print(f"Écart maximal au-dessus du taux d'aujourd'hui : {100 * ecart.max():.1f} points, vers y = {ty[ecart.argmax()]:.0f} €")
