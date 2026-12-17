"""IS, variantes demandées par l'auteur le 16/12/2026 (note8p/LISTE_A_CHIFFRER.md, lignes 6 à 9).

Lancer depuis fiscalite/ : python3 note8p/calculs/is5_variantes.py  -> sorties/is5.json + is5.md

Relance is4_reforme.py deux fois (déduction plafonnée à 50 %, puis portée à 100 %), lit les séries en caisse et applique
le même retraitement que bouclage4.py (doublons avec la partie III retirés, Md€ de 2025). Puis cale les calendriers sur
la convention « toutes les réformes démarrent en 2028 » par un simple décalage d'un an des séries :
  - déduction immédiate (équipements et logiciels) : premier exercice 2029 dans is4 -> 2028 (série avancée d'un an) ;
  - fin du taux réduit : premier exercice 2027 dans is4 -> 2028 (série retardée d'un an) ;
  - crédits d'impôt culture et revalorisation des déficits : démarrent déjà sur l'exercice 2028, inchangés.
Crédits culture : série propre (is3.json, niches_paquet.credits_culture, exercice N encaissé en N+1) × facteur prudent
0,75, et non plus une part fixe (poids 2026) de la série des quatre niches, dont les profils diffèrent (correction du
16/12/2026). Déficits : la montée en charge de pal.json est indexée par exercice ; l'économie d'impôt est encaissée
l'année suivante (exercice N -> caisse N+1, correction du 16/12/2026).
Le décalage conserve chaque montant en euros de 2025 ; il est exact (vérifié : la déduction décalée égale la série
native « départ 2028 » de is3.json, ramenée en euros de 2025, à 0,001 Md€ près). « À terme » = 2040, comme le tableau 1.
À la fin, is4 est relancé avec la valeur de parametres.json pour que is4.json reste celui du scénario retenu.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

N8 = Path(__file__).resolve().parent.parent
S = N8 / "sorties"
FISC = N8.parent
P = json.loads((N8 / "parametres.json").read_text(encoding="utf-8"))
G, AREF = P["croissance_nominale"], P["annee_reference"]
ANS = list(range(2027, 2041))
D = lambda a: (1 + G) ** (a - AREF)
K25 = (1 + G) ** (AREF - 2025)
DB = P["doublons_partie3"]
NP = json.loads((S / "is3.json").read_text(encoding="utf-8"))["niches_paquet"]
F = DB["facteurs_prudents"]
PART_NICHES = (sum(F[k] * NP[k]["montant_2026"] for k in DB["niches_is_conservees"])
               / sum(F[k] * NP[k]["montant_2026"] for k in F))
PAL = json.loads((S / "pal.json").read_text(encoding="utf-8"))["pertes"]["national"]["indexation_cout_regime_Md"]
DEF = {int(a): v for a, v in PAL["montee_en_charge_indicative"].items()}


def lance(tf):
    env = dict(os.environ)
    if tf is not None:
        env["DEDUCTION_TAUX_FINAL"] = str(tf)
    subprocess.run([sys.executable, str(N8 / "calculs" / "is4_reforme.py")], cwd=FISC, env=env, check=True,
                   stdout=subprocess.DEVNULL)
    return json.loads((S / "is4.json").read_text(encoding="utf-8"))["annuel_caisse"]


def lignes(c):
    """Composantes en Md€ de 2025, calendrier is4 (avant décalage)."""
    out = {}
    for a in ANS:
        x = c[str(a)]
        out[a] = dict(taux_reduit=x["is_fin_taux_reduit_prudent"] / D(a),
                      culture=F["credits_culture"] * NP["credits_culture"]["serie"].get(str(a - 1), 0.0) / D(a),
                      deduction=(x["is_deduction_50_depart_2029"] + x["is_reinvest_logiciels_acquis"]
                                 + x["is_reinvest_deduction_75_puis_100"]) / D(a),
                      deficits=-K25 * DEF.get(a - 1, PAL["central"] if a - 1 >= 2032 else 0.0))
    return out


def decale(s, k):
    """Série décalée de k années (k = −1 : avancée), montants en euros de 2025 conservés ; au-delà de 2040, 2040."""
    return {a: s.get(min(max(a - k, ANS[0]), ANS[-1]), 0.0) if ANS[0] <= a - k else 0.0 for a in ANS}


res, md = {}, ["# IS : variantes du 16/12/2026 (Md€ de 2025, années d'encaissement, départ en 2028)", ""]
for nom, tf in (("50", 0.5), ("100", 1.0)):
    brut = lignes(lance(tf))
    comp = {k: {a: brut[a][k] for a in ANS} for k in ("taux_reduit", "culture", "deduction", "deficits")}
    comp["deduction"] = decale(comp["deduction"], -1)
    comp["taux_reduit"] = decale(comp["taux_reduit"], +1)
    tot = {a: sum(comp[k][a] for k in comp) for a in ANS}
    res[nom] = dict(composantes={k: {a: round(v, 3) for a, v in s.items()} for k, s in comp.items()},
                    total={a: round(v, 3) for a, v in tot.items()},
                    cumul_2028_2040=round(sum(tot.values()), 2))
    md += [f"## Déduction immédiate à {nom} %", "",
           "| Composante | " + " | ".join(str(a) for a in (2028, 2029, 2030, 2031, 2032, 2033, 2035, 2040)) + " |",
           "|---" * 9 + "|"]
    for k, lib in (("taux_reduit", "Fin du taux réduit"), ("culture", "Fin des crédits culture"),
                   ("deduction", f"Déduction immédiate {nom} %"), ("deficits", "Revalorisation des déficits")):
        md.append(f"| {lib} | " + " | ".join(f"{comp[k][a]:+.1f}" for a in (2028, 2029, 2030, 2031, 2032, 2033, 2035, 2040)) + " |")
    md.append("| **Total** | " + " | ".join(f"**{tot[a]:+.1f}**" for a in (2028, 2029, 2030, 2031, 2032, 2033, 2035, 2040)) + " |")
    md += ["", f"Cumul 2028-2040 : {sum(tot.values()):+.1f} Md€.", ""]

i = json.loads((S / "pal.json").read_text(encoding="utf-8"))["pertes"]["national"]["oat10"]["taux"]
md += ["## Revalorisation des déficits reportables : à quoi elle sert, ce qu'elle coûte", "",
       "Une société qui perd 100 ne reçoit rien de l'État ; elle pourra déduire ces 100 de ses bénéfices futurs, mais"
       " seulement quand elle en fera, et pour leur montant nominal. Si elle redevient bénéficiaire quatre ans plus tard,"
       " l'économie d'impôt de 25 arrive quatre ans après la perte et a perdu de sa valeur. L'État prend donc sa part des"
       " bénéfices tout de suite mais sa part des pertes en retard : cela pénalise les projets risqués, dont les pertes"
       " viennent d'abord. Revaloriser chaque année les déficits reportés au taux d'emprunt de l'État"
       f" ({100*i:.2f} % en 2025, OAT à 10 ans) rend à la perte sa valeur, sans verser d'argent aux entreprises qui échouent.",
       "",
       f"Coût = 25 % × déficits imputés chaque année × ((1 + {100*i:.2f} %)^âge − 1). Avec {PAL.get('deficits_imputes_central_Md', 32):g} Md€ imputés par an"
       f" (DGFiP, Statistiques n° 51 : environ 35 Md€ en 2024 et en 2025) et un âge moyen de 4 ans à l'imputation"
       f" (hypothèse), 25 % × {PAL.get('deficits_imputes_central_Md', 32):g} × {(1+i)**4-1:.3f} = {PAL['central']:.2f} Md€ par an en régime permanent ; de"
       f" {PAL['grille']['C25_a2']:.1f} à {PAL['grille']['C40_a6']:.1f} Md€ selon ces deux paramètres. Seuls les"
       " déficits nés à partir de 2028 sont revalorisés ; l'économie d'impôt est encaissée l'année qui suit l'exercice :"
       " le coût monte de 2030 à 2033.", ""]

lance(None)   # rétablit is4.json pour le scénario de parametres.json
(S / "is5.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
(S / "is5.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print("\n".join(md))
