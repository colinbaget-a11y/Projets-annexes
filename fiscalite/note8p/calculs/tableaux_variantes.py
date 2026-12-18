"""Tableaux des variantes (16/12/2026) : tab6 (IR-CSG), tab7 (foncier), tab8 (IS), lus dans les sorties
ircsg8.json, foncier5.json et is5.json. Aucun chiffre saisi à la main.
Lancer depuis fiscalite/ : python3 note8p/calculs/tableaux_variantes.py (après les trois scripts de variantes)."""
import json
from pathlib import Path

N8 = Path(__file__).resolve().parent.parent
S, T = N8 / "sorties", N8 / "tableaux"
L = lambda n: json.loads((S / n).read_text(encoding="utf-8"))
IR, FO, IS = L("ircsg8.json"), L("foncier5.json"), L("is5.json")


def f(x, d=1, signe=True):
    s = f"{x:+.{d}f}" if signe else f"{x:.{d}f}"
    s = s.replace(".", ",").replace("-", "$-$")
    return "0,0" if s in ("+0,0", "$-$0,0") and d == 1 else s


def table(nom, titre, entete, cols, lignes, source, label):
    txt = (r"\begin{table}[!htbp]\small\setlength{\tabcolsep}{4pt}" "\n"
           r"\caption{" + titre + r"}\label{" + label + "}\n"
           r"\begin{tabularx}{\linewidth}{@{}" + cols + "@{}}\n\\toprule\n" + entete + r" \\" "\n\\midrule\n"
           + "\n".join(lignes) + "\n\\bottomrule\n\\end{tabularx}\n"
           r"\par\vspace{2pt}{\raggedright\scriptsize\color{gris}" + source + r"\par}" "\n\\end{table}\n")
    (T / f"{nom}.tex").write_text(txt, encoding="utf-8")


# ---------------------------------------------------------------- IR-CSG
oui = lambda b: "oui" if b else "non"
ordre = sorted(IR["variantes"].values(), key=lambda v: (not v["franchise"], not v["forfait"], v["quotient_familial"]))
R = []
for v in ordre:
    t = v["taux"]
    central = v["franchise"] and v["forfait"] and not v["quotient_familial"]
    lib = (oui(v["franchise"]) + " & " + oui(v["forfait"]) + " & " + oui(v["quotient_familial"]))
    ligne = (lib + " & " + f(v["cout_statique"]) + " & " + f(v["deplacement_points"], 2) + " & "
             + " / ".join(f(x, 1, False) for x in t[1:5]) + r" \\")
    R.append(" & ".join(r"\textbf{" + c.strip() + "}" for c in ligne.replace(r" \\", "").split("&")) + r" \\"
             if central else ligne)
table("tab6", "Variantes du nouvel impôt sur le revenu, à recettes constantes (Md€ de 2025)",
      r"\textbf{Franchise par enfant} & \textbf{Forfait de 500 €} & \textbf{Quotient familial} & \textbf{Coût}"
      r" & \textbf{Barème (points)} & \textbf{Taux aux 4 premiers seuils (\%)}",
      "ccc rrX", R,
      f"Source : calculs des auteurs (modèle de foyers calé sur les déclarations de 2024). En gras : scénario central"
      f" (franchise de {IR['franchise']:.0f} € par enfant). Coût : ce que la variante coûte (+) ou rapporte ($-$) au barème"
      " central, à comportements inchangés. Barème : points ajoutés (+) ou retirés ($-$) aux taux jusqu'à 2 Smic"
      " (moitié à 3,5 Smic) pour garder la recette ; le taux maximal de 48~\\% ne bouge pas. Seuils : 1, 1,5, 2 et"
      " 3,5 Smic. Quotient familial : une demi-part par enfant chez le parent qui gagne le plus, avantage plafonné comme"
      " aujourd'hui, sans quotient conjugal.", "tab:t6")

# ---------------------------------------------------------------- foncier
R = []
for k, v in FO["variantes"].items():
    a = v["annuel"]
    R.append(f"$-${k}~\\% & " + f(-v["cout_dmto"], 1, False).replace("$-$", "") + " & " + f(v["E"], 1, False) + " & "
             + f(v["taux_sol"], 3, False) + r"~\% & " + f"{v['moyenne_logement']:.0f}" + " & "
             + f(a["2032"]["net"]) + " & " + f(v["E_avec_deductibilite"], 1, False) + " (" + f(v["taux_avec_deductibilite"], 3, False)
             + r"~\%) \\")
# Scénario du 16/12/2026 : le tableau 7 de la note est désormais écrit par foncier6_calendriers.py (trois
# calendriers) ; l'ancien tableau (baisse partielle des droits) reste disponible sous le nom tab7_variantes_dmto.
table("tab7_variantes_dmto", "Baisse des droits de mutation et taxe sur le sol qui la finance (Md€ de 2025)",
      r"\textbf{Baisse des droits} & \textbf{Coût} & \textbf{Taxe sur le sol} & \textbf{Taux} & \textbf{€ par logement}"
      r" & \textbf{Solde 2032} & \textbf{Si la taxe est déductible}",
      "lrrrrrX", R,
      "Source : calculs des auteurs (valeurs DVF, comptes de patrimoine de l'Insee, droits de 2025 au taux permanent). La"
      " taxe sur le sol est fixée pour que le solde soit nul à terme ; départ en 2028, trois paliers égaux. Taux sur la"
      " valeur du sol après la baisse de valeur que la taxe provoque. € par logement : hausse moyenne de la taxe des"
      " logements des ménages. Dernière colonne : taxe nécessaire si elle est déductible du bénéfice des entreprises et"
      " des revenus fonciers. Le solde de 2032 reste légèrement négatif à cause du report de paiement offert aux"
      " propriétaires modestes.", "tab:t7b")

# ---------------------------------------------------------------- IS
ANS = ["2029", "2030", "2031", "2032", "2035", "2040"]
LIB = dict(taux_reduit="Fin du taux réduit", culture="Fin des crédits d'impôt culture",
           deficits="Revalorisation des déficits reportables")
R = []
for k in ("taux_reduit", "culture", "deficits"):
    R.append(LIB[k] + " & " + " & ".join(f(IS["50"]["composantes"][k][a]) for a in ANS) + r" & \\")
for nom in ("50", "100"):
    R.append(f"Déduction immédiate de {nom}~\\% & " + " & ".join(f(IS[nom]["composantes"]["deduction"][a]) for a in ANS)
             + r" & \\")
for nom in ("50", "100"):
    R.append((r"\midrule " if nom == "50" else "") + rf"\textbf{{Solde avec une déduction de {nom}~\%}} & "
             + " & ".join(r"\textbf{" + f(IS[nom]["total"][a]) + "}" for a in ANS)
             + r" & \textbf{" + f(IS[nom]["cumul_2028_2040"]) + r"} \\")
table("tab8", "Réforme de l'impôt sur les sociétés selon le taux de déduction immédiate (Md€ de 2025)",
      r"\textbf{Composante} & \textbf{2029} & \textbf{2030} & \textbf{2031} & \textbf{2032} & \textbf{2035}"
      r" & \textbf{2040} & \textbf{Cumul 2028-2040}",
      "Xrrrrrrr", R,
      "Source : DGFiP, \\emph{Statistiques} n\\textsuperscript{o}~51 ; Insee ; Évaluation des voies et moyens (PLF 2026) ;"
      " calculs des auteurs. Années d'encaissement, réforme votée pour les exercices 2028 et suivants. Déduction : 25~\\%"
      " la première année, 50~\\% la deuxième, puis 50 ou 100~\\% ; logiciels acquis inclus. La suppression du crédit"
      " d'impôt recherche (deux tiers comptés en partie III ; dernier tiers, +2,1~Md€ dès 2032) et celle des niches"
      " outre-mer (+0,65~Md€) ne sont pas reprises dans ce tableau.", "tab:t8")
print("tab6, tab7_variantes_dmto, tab8 écrits")
