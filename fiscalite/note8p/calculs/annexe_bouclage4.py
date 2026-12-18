"""Écrit annexes/annexe_bouclage.tex (scénario central unique) à partir de sorties/bouclage4.json et is4.json."""
import json
from pathlib import Path

D = Path(__file__).resolve().parent.parent
S = D / "sorties"
A = json.loads((S / "bouclage4.json").read_text(encoding="utf-8"))["annuel"]
_P = json.loads((D / "parametres.json").read_text(encoding="utf-8"))
IS5 = json.loads((S / "is5.json").read_text(encoding="utf-8"))["100" if _P.get("deduction_taux_final", 1.0) >= 1.0 else "50"]["composantes"]
DEP = _P.get("annee_depart_reformes", 2028)
ans = sorted(A)
f = lambda x: ("$-$" if x < -0.049 else "") + f"{abs(x):.1f}".replace(".", "{,}")
isl = [("\\quad dont fin du taux réduit", "taux_reduit"), ("\\quad dont fin des crédits d'impôt culture", "culture"),
       ("\\quad dont déduction immédiate", "deduction")]
L = [("Taxe nationale sur le sol", "foncier_taxe_sol"), ("Droits de mutation", "foncier_dmto"),
     ("Report, déductibilité, calendrier", "foncier_autres"), ("Impôt sur les sociétés", "is_net_prudent")]
t = ["\\begin{table}[!htbp]\\centering\\scriptsize\\setlength{\\tabcolsep}{2.1pt}",
     "\\caption{Trajectoire complète du scénario central (Md€ par an, années d'encaissement, euros de 2025 ;"
     " + = recette publique en plus)}",
     "\\begin{tabular}{@{}l" + "r" * len(ans) + "@{}}\\toprule", " & " + " & ".join(a[2:] for a in ans) + " \\\\ \\midrule"]
for lab, k in L:
    t.append(lab + " & " + " & ".join(f(A[a][k]) for a in ans) + " \\\\")
    if k == "is_net_prudent":
        for lab2, ks in isl:
            t.append(lab2 + " & " + " & ".join(f(IS5[ks][a]) for a in ans) + " \\\\")
t.append("Revalorisation des déficits reportables & " + " & ".join(f(A[a]["is_revalorisation_deficits"]) for a in ans) + " \\\\")
t.append("Baisse supplémentaire de l'impôt sur le travail & " + " & ".join(f(A[a]["ir_financement_externe"]) for a in ans) + " \\\\")
t.append("Prélèvement forfaitaire unique ramené à 30~\\% & " + " & ".join(f(A[a]["pfu_30"]) for a in ans) + " \\\\")
for lab3, k3 in (("Heures supplémentaires : cotisations salariales (net)", "heures_sup_cotisations"),
                 ("Crédit d'impôt recherche (dernier tiers)", "cir_tiers_restant"), ("Niches outre-mer de l'IS", "is_outre_mer"),
                 ("Assurance-vie", "assurance_vie"), ("Livrets réglementés et épargne logement", "livrets_epargne_logement")):
    t.append(lab3 + " & " + " & ".join(f(A[a][k3]) for a in ans) + " \\\\")       # niches supprimées en plus le 18/12/2026
t.append("\\textbf{Solde} & " + " & ".join("\\textbf{" + f(A[a]["solde"]) + "}" for a in ans) + " \\\\")
t.append("\\emph{Réserve : plus-values (prudent)} & " + " & ".join(f(A[a]["reserve_plus_values"]) for a in ans) + " \\\\")
t += ["\\bottomrule\\end{tabular}", "\\end{table}"]
txt = (r"""\subsection{Un seul scénario central, des recettes prudentes}
Règles [C] : chaque baisse n'entre en vigueur qu'avec la recette qui la finance ; les recettes
incertaines (niches de l'IS, dont le tiers du crédit d'impôt recherche que la partie III laisse) sont comptées à leur rendement prudent, après réaction des
entreprises ; les recettes de la fin de l'effacement des plus-values ne financent
rien (réserve) ; les évolutions du droit en vigueur (fin de la contribution exceptionnelle sur l'IS ; extinction de la
CRDS fin 2033) ne sont ni comptées ni utilisées. Toutes les réformes démarrent en """ + str(DEP) + r""". La fusion de l'IR et de la CSG monte en charge à recette
constante chaque année (les niches supprimées financent la baisse du barème au rythme de leur extinction) ; la ligne
« baisse supplémentaire » est le financement externe qu'elle reçoit, minimum vieillesse corrigé compris, et net du coût de la revalorisation des déficits reportables de l'impôt sur les sociétés, qu'il finance. Taxe
nationale sur le sol par tiers en """ + f"{DEP}-{DEP + 2}" + r""", droits de mutation baissés au même rythme. Déduction immédiate de 25~\% pour
l'exercice """ + str(DEP) + r""", de 50~\% ensuite, logiciels acquis inclus dès """ + str(DEP + 2) + r""" (IS encaissé l'année suivante) ; le passage à 100~\% est
chiffré en variante dans la note. Prélèvement forfaitaire unique ramené à 30~\% à partir de """ + str(DEP) + r""". Niches supprimées en plus le 18/12/2026, à partir de """ + str(DEP) + r"""
(coûts statiques des Voies et moyens du PLF 2027 et de la CCSS d'octobre 2026) : exonération des cotisations salariales sur
les heures supplémentaires, nette de l'effet sur le nouvel impôt ; dernier tiers du crédit d'impôt recherche, dès 2032 ;
niches outre-mer de l'IS ; assurance-vie et livrets réglementés hors livret d'épargne populaire, par cinquièmes de 2028 à 2032. Montants en Md€ de 2025 (séries d'IS
déflatées de 3~\% par an). Le solde est négatif en """ + " et ".join(a for a in ans if A[a]["solde"] < -0.049) + r""", au plus bas
de """ + f(min(A[a]["solde"] for a in ans)) + r"""~Md€, et de """ + f(A["2040"]["solde"]) + r"""~Md€ à terme (programme
\texttt{calculs/bouclage4.py}).

""")
(D / "annexes" / "annexe_bouclage.tex").write_text(txt + "\n".join(t) + "\n", encoding="utf-8")
print("annexe_bouclage.tex écrit")
