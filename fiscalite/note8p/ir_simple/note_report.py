"""Report du barème lissé retenu (8 % -> 48 %) dans la note : exemples chiffrés, tableaux 2 et 6, figures g2 et g14.
Tout vient du calcul direct de ir_lisse_final.py (aucune simulation du droit actuel foyer par foyer).
Lancer depuis `fiscalite/` : python3 note8p/ir_simple/note_report.py
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent
NOTE = ICI.parent
sys.path[:0] = [str(ICI), str(NOTE), str(NOTE / "calculs")]
import ir_simple as m                                         # noqa: E402
import ir_lisse as L                                          # noqa: E402
import ir_lisse_final as F                                    # noqa: E402  (résout y_demi et l'abattement)
from charte import AUJ, NAIF, PROP, HAUSSE, ENCRE2, PLEINE, plt, axes, sauver, _fr  # noqa: E402
from matplotlib.ticker import FuncFormatter                   # noqa: E402
from matplotlib.patches import Patch                          # noqa: E402

plt.rcParams.update({"font.family": "Liberation Sans", "legend.frameon": False})
G, pop = F.G, F.pop
J = json.loads((ICI / "sorties/ir_lisse_final.json").read_text())
YD, AB = J["y_demi"], J["abattement"]
SZ = m.SMIC_Z


def T(y, yd=YD, m0=F.M0, haut=F.M):
    """Impôt dû (forme fermée, k = 2)."""
    y = np.maximum(np.asarray(y, float), 0)
    return m0 * y + (haut - m0) * (y - yd * np.arctan(y / yd))


def mg(y, yd=YD, m0=F.M0, haut=F.M):
    y = np.maximum(np.asarray(y, float), 1e-9)
    return m0 + (haut - m0) / (1 + (yd / y) ** 2)


def resout(besoin, m0=F.M0, haut=F.M, facteur=1.0):
    lo, hi = 1e2, 3e6
    for _ in range(60):
        yd = np.sqrt(lo * hi)
        lo, hi = (lo, yd) if facteur * L.recette(pop, lambda y: T(y, yd, m0, haut)) < besoin else (yd, hi)
    return yd


def abattement(yd, m0, haut, env):
    f = lambda y: T(y, yd, m0, haut)                          # noqa: E731
    sans = L.recette(pop, f)
    lo, hi = 0.0, 30000.0
    for _ in range(40):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if sans - L.recette(pop, f, a) < env else (lo, a)
    return a


assert abs(L.recette(pop, T) - J["besoin"]) < 0.1             # la forme fermée redonne la recette
out = dict(y_demi=YD, abattement=AB)

# ------------------------------------------------------------------ exemples de la note
old = lambda z, **k: float(m.cas_old(z / m.Z_W, **k)[0])      # noqa: E731
z2, z3 = 2 * SZ, 3 * SZ
out["julie"] = dict(dz_mois=(z3 - z2) / 12, avant_mois=(old(z3) - old(z2)) / 12, apres_mois=float(T(z3 - 500) - T(z2 - 500)) / 12)
out["julie"]["taux_avant"] = out["julie"]["avant_mois"] / out["julie"]["dz_mois"]
out["julie"]["taux_apres"] = out["julie"]["apres_mois"] / out["julie"]["dz_mois"]
# second revenu : couple, deux enfants, un salaire de 60 000 € brut ; l'autre reprend un mi-temps au Smic
w1, w2 = 60000.0, 0.5 * m.SMIC_W
av = float(m.cas_old(w1 + w2, kids=2, couple=True)[0] - m.cas_old(w1, kids=2, couple=True)[0])
ap = float(T(m.Z_W * w2 - 500))
out["second"] = dict(z2=m.Z_W * w2, avant=av, apres=ap, taux_avant=av / (m.Z_W * w2), taux_apres=ap / (m.Z_W * w2))
# revenus irréguliers (revenu imposable y, sans enfant)
out["antoine"] = float(5 * T(50000))
out["beatrice"] = float(sum(T(v) for v in (10e3, 20e3, 30e3, 70e3, 120e3)))
out["enfant_bas"], out["enfant_haut"] = F.M0 * AB, F.M * AB
out["enfant_median"] = float(T(30000) - T(30000 - AB))
out["cout_par_millier"] = (L.recette(pop, T, AB) - L.recette(pop, T, AB + 1000))
d = mg(F.y) - F.old_m
out["exces_max"] = float(100 * d.max())
out["baisse_moyenne"] = 1 - J["besoin"] / J["recette_bareme_actuel"]

# ------------------------------------------------------------------ tableau 2
A, H = 10.2, J["cible"] - 228.7 - 10.2                        # A : avantages gardés + CEHR ; H : niches hors données
elarg = J["recette_bareme_actuel"] - (J["cible"])             # ce que l'assiette élargie rapporte aux taux réels d'aujourd'hui
baisse = J["recette_bareme_actuel"] - J["besoin"]
HS = json.loads((NOTE / "sorties/bouclage4.json").read_text())["annuel"]["2032"]["heures_sup_cotisations"]
out["tab2"] = dict(elargissement=elarg, enfants=-J["env"], baisse=-baisse, heures_sup=HS, solde=elarg - J["env"] - baisse + HS)
f1 = lambda v: ("+" if v >= 0 else "$-$") + _fr(abs(v), 1)    # noqa: E731
(NOTE / "tableaux/tab2.tex").write_text(r"""\begin{table}[!htbp]\small\setlength{\tabcolsep}{4pt}
\caption{Le nouvel impôt sur le revenu : ce que l'assiette élargie rapporte et ce qui est rendu (Md€ de 2025, 2032 et à terme)}\label{tab:t2}
\begin{tabularx}{\linewidth}{@{}Xrc@{}}
\toprule
\textbf{Composante} & \textbf{Md€} & \textbf{Statut} \\
\midrule
Assiette élargie, aux taux réels d'aujourd'hui & """ + f1(elarg) + r""" & CAL \\
\quad\emph{dont fin du quotient familial (coût publié)} & \emph{17,1} & DED \\
\quad\emph{dont fin du quotient conjugal (coût publié)} & \emph{12,5} & DED \\
\quad\emph{dont retraités : CSG alignée (11,3) et fin de l'abattement de 10~\% (5,3)} & \emph{16,6} & DED \\
\quad\emph{dont niches supprimées, forfait de 500 € et autres (solde)} & \emph{""" + _fr(elarg - 17.1 - 12.5 - 16.6, 1) + r"""} & CAL \\
Abattement de """ + _fr(round(AB, -1)).replace(" ", r"\,") + r""" € par enfant & """ + f1(-J["env"]) + r""" & HYP \\
Baisse des taux (nouveau barème) & """ + f1(-baisse) + r""" & CAL \\
Heures supplémentaires : fin de l'exonération de cotisations salariales (nette) & """ + f1(HS) + r""" & DED \\
\midrule \textbf{Solde public} & \textbf{""" + f1(elarg - J["env"] - baisse + HS) + r"""} & \\
\bottomrule
\end{tabularx}
\par\vspace{2pt}{\raggedright\scriptsize\color{gris}Source : calculs des auteurs à partir des revenus déclarés en 2024 par tranche de revenu fiscal de référence (DGFiP, IRCOM), répartis entre 54,7 millions d'adultes ; recettes constatées de l'impôt sur le revenu, de la CSG et de la CRDS (228,7 Md€) ; coûts publiés : Conseil des prélèvements obligatoires (2024) pour les quotients, Voies et moyens (PLF 2027) et direction de la sécurité sociale pour les retraités ; cotisations des heures supplémentaires : Commission des comptes de la sécurité sociale (octobre 2026), nettes de l'effet sur le nouvel impôt (taux marginal de 20~\% [H]). Première ligne : recette du barème réel d'un salarié seul (impôt sur le revenu, CSG et CRDS) appliqué au revenu de chaque adulte après cotisations, moins la recette à tenir ; avant réaction des comportements. Les lignes en italique sont des coûts publiés dispositif par dispositif, donnés pour ordre de grandeur : ils ne s'additionnent pas exactement, et la dernière est un solde. Statut : DED, donnée publiée ; CAL, calculé ; HYP, paramètre choisi.\par}
\end{table}
""", encoding="utf-8")

# ------------------------------------------------------------------ tableau 6 : variantes, à recettes constantes
VAR = [("Barème retenu", dict()), ("Sommet à 45~\\%", dict(haut=0.45)), ("Sommet à 50~\\%", dict(haut=0.50)),
       ("Premier taux à 5~\\%", dict(m0=0.05)), ("Premier taux à 10~\\%", dict(m0=0.10)),
       ("Sans abattement par enfant", dict(env=0.0)), ("Enveloppe des enfants : 16,6~Md€ (Insee)", dict(env=m.INSEE_QF)),
       ("Revenus surestimés de 6~\\%", dict(facteur=0.94))]
rows, out["variantes"] = [], {}
for lib, kw in VAR:
    m0, haut, env, fac = kw.get("m0", F.M0), kw.get("haut", F.M), kw.get("env", J["env"]), kw.get("facteur", 1.0)
    yd = resout(J["cible"] + env, m0, haut, fac)
    a = abattement(yd, m0, haut, env / fac) if env else 0.0
    tx = [100 * float(mg(s * SZ - 500, yd, m0, haut)) for s in (1, 2, 3, 5)]
    out["variantes"][lib] = dict(y_demi=yd, abattement=a, taux=tx)
    g = lambda s: r"\textbf{" + s + "}" if not kw else s      # noqa: E731
    rows.append(" & ".join(g(x) for x in (lib, _fr(100 * m0, 0), _fr(100 * haut, 0), _fr(round(yd, -2)).replace(" ", r"\,"),
                                          _fr(round(a, -1)).replace(" ", r"\,") if a else "--",
                                          " / ".join(_fr(t, 1) for t in tx))) + r" \\")
(NOTE / "tableaux/tab6.tex").write_text(r"""\begin{table}[!htbp]\small\setlength{\tabcolsep}{4pt}
\caption{Variantes du barème, à recettes constantes}\label{tab:t6}
\begin{tabularx}{\linewidth}{@{}Xrrrrr@{}}
\toprule
& \textbf{Premier} & \textbf{Sommet} & \textbf{Mi-hauteur} & \textbf{Abattement} & \textbf{Taux marginal à} \\
\textbf{Variante} & \textbf{taux (\%)} & \textbf{(\%)} & \textbf{(€)} & \textbf{par enfant (€)} & \textbf{1 / 2 / 3 / 5 Smic (\%)} \\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabularx}
\par\vspace{2pt}{\raggedright\scriptsize\color{gris}Source : calculs des auteurs (\texttt{ir\_simple/note\_report.py}). Dans chaque variante, le revenu de mi-hauteur est recalculé pour que le barème rapporte la même recette, puis l'abattement pour que les familles reçoivent la même enveloppe. Revenu de mi-hauteur : revenu auquel le taux marginal est à mi-chemin entre le premier taux et le sommet ; plus il est bas, plus les taux montent tôt. Taux marginaux d'un salarié seul sans enfant. Dernière ligne : si les revenus imposables étaient inférieurs de 6~\% à notre estimation.\par}
\end{table}
""", encoding="utf-8")

# ------------------------------------------------------------------ g2 : taux moyen et taux marginal, salarié seul
z = np.linspace(500, 250e3, 2500)
e = 50.0
o = np.array([old(v) for v in z])
om = np.array([(old(v + e) - old(v)) / e for v in z])
naif = None
try:                                                          # fusion naïve (ircsg6_fusion_naive.py), si disponible
    import ircsg3_droit as DR
    FN = json.loads((NOTE / "sorties/fusion_naive.json").read_text(encoding="utf-8"))
    DR.TAUX_IR = np.array(FN["points"]["taux"])
    nv = DR.charge([("A", z, 1.082 / 1.20)], 0, False, dict(csg_ded=False))["ir"]
    DR.TAUX_IR = np.array(FN["taux_actuels"])
    naif = (100 * nv / z, 100 * np.gradient(nv, z))
    out["naif_max"] = float(np.max(naif[1][z < 250e3]))
except Exception as ex:                                       # noqa: BLE001
    print("fusion naïve non tracée :", ex)
y = z - 500
ta_n, tm_n = 100 * T(y) / z, 100 * mg(y)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(PLEINE, 2.55), gridspec_kw=dict(wspace=0.28))
a1.plot(z, 100 * o / z, color=AUJ, lw=1.6, label="Aujourd'hui")
a2.plot(z, 100 * om, color=AUJ, lw=1.4, label="Aujourd'hui")
if naif:
    a1.plot(z, naif[0], color=NAIF, lw=1.4, label="Fusion naïve")
    a2.plot(z, naif[1], color=NAIF, lw=1.4, label="Fusion naïve")
    k = int(np.argmin(np.abs(z - 150e3)))
    a2.text(150e3, naif[1][k] + 2, _fr(naif[1][k], 0) + " %", color=NAIF, fontsize=6.5, ha="center")
a1.plot(z, ta_n, color=PROP, lw=2.2, label="Nouvel impôt")
a2.plot(z, tm_n, color=PROP, lw=2.2, label="Nouvel impôt")
a2.fill_between(z, 100 * om, tm_n, where=(tm_n > 100 * om + 0.05), color=HAUSSE, alpha=0.25, lw=0)
for zz in (3 * SZ, 120e3, 210e3):
    i = int(np.argmin(np.abs(z - zz)))
    a1.text(zz - 4e3, 100 * o[i] / z[i] + 2.2, _fr(100 * o[i] / z[i], 1) + " %", color=AUJ, fontsize=6, ha="right")
    a1.text(zz + 5e3, ta_n[i] - 3.6, _fr(ta_n[i], 1) + " %", color=PROP, fontsize=6, ha="left")
a1.set_title("Impôt payé, en % du revenu", fontsize=7.5, loc="left", color=ENCRE2)
a2.set_title("Prélèvement sur 100 € de plus", fontsize=7.5, loc="left", color=ENCRE2)
a1.set_ylim(0, 52)
a2.set_ylim(0, 68)
pctf = FuncFormatter(lambda v, _: _fr(v) + " %")
for ax in (a1, a2):
    for m_, lab_ in ((1, "Smic"), (3, "3 Smic")):
        ax.axvline(m_ * SZ, color="#bbbbbb", lw=0.6, ls=":", zorder=0)
        ax.text(m_ * SZ, ax.get_ylim()[1] * 0.94, lab_, fontsize=6, color=ENCRE2, ha="center", va="bottom")
    ax.set_xlim(0, 250e3)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: _fr(v / 1000) + " k€"))
    ax.yaxis.set_major_formatter(pctf)
    ax.tick_params(labelsize=6.5)
    axes(ax)
fig.text(0.5, 0.0, "Revenu annuel après cotisations sociales", fontsize=6.8, ha="center", color=ENCRE2)
h, l = a2.get_legend_handles_labels()
h.append(Patch(color=HAUSSE, alpha=0.25, lw=0))
l.append("Taux marginal supérieur à aujourd'hui")
fig.legend(h, l, loc="upper center", ncol=4, fontsize=6.5, bbox_to_anchor=(0.5, -0.04))
sauver(fig, "g2_taux_marginaux",
       "barème de l'impôt sur le revenu, CSG et CRDS de 2025 ; calculs des auteurs (note8p/ir_simple/note_report.py).",
       "Salarié vivant seul, sans enfant, sans niche ni frais réels. Aujourd'hui : taux réels, c'est-à-dire rapportés au"
       " revenu après cotisations ; la tranche à 30 % y pèse 25 %, parce que l'impôt sur le revenu ne taxe ni les 10 % de"
       " frais ni la CSG déductible, et la CSG-CRDS 10,7 %."
       + (" Fusion naïve : l'impôt sur le revenu actuel est gardé (abattement de 10 %, décote) et la recette de la CSG et"
          " de la CRDS est reportée sur son barème, à recette égale." if naif else "")
       + " Nouvel impôt : taux marginal de 8 % au premier euro, qui tend vers 48 % ; forfait de 500 € de frais déduit."
       " Zones orangées : une courbe sans marche commence à monter avant les marches d'aujourd'hui et les dépasse de"
       f" {_fr(out['exces_max'], 0)} points au plus. Repères : 1 Smic = 19 200 € de revenu après cotisations (21 600 € brut par an, 2025).")

# ------------------------------------------------------------------ g14 : cinq ménages médians, € par mois
YD0 = resout(J["cible"])                                      # même courbe sans abattement par enfant, à recette égale
out["y_demi_sans_abattement"] = YD0
LIB = {"ret_couple": "Couple de retraités,\nchacun la pension médiane", "celib": "Célibataire au\nsalaire médian",
       "smic_couple": "Couple de smicards,\nsans enfant", "couple_2e": "Couple, deux enfants,\nchacun le salaire médian",
       "mono_2e": "Couple, deux enfants,\nun seul salaire médian"}
rws = {r["cle"]: r for r in csv.DictReader(open(NOTE / "sorties/cas_medians_of.csv", encoding="utf-8"))}
RES = {}
for k in LIB:
    r = rws[k]
    ys = sorted((max(float(b) - 500, 0.0) if (s == "sal" and float(b) > 500) else float(b)
                 for b, s in zip(r["bases"].split(";"), r["statuts"].split(";"))), reverse=True)
    ab = AB * int(r["enfants"])
    ya = [max(ys[0] - ab, 0)] + [max(v - max(ab - ys[0], 0), 0) for v in ys[1:]]
    RES[k] = dict(aujourdhui=float(r["charge"]) / 12, naif=float(sum(T(v, YD0) for v in ys)) / 12,
                  reforme=float(sum(T(v) for v in ya)) / 12)
out["menages"] = RES
fig, ax = plt.subplots(figsize=(PLEINE, 3.3))
yy_ = np.arange(len(LIB))[::-1]
hh = 0.26
for yy, k in zip(yy_, LIB):
    v = RES[k]
    for off, key, col in ((hh, "aujourdhui", AUJ), (0, "naif", NAIF), (-hh, "reforme", PROP)):
        ax.barh(yy + off, v[key], height=hh, color=col, zorder=2)
        txt = _fr(v[key]) + " €"
        if key != "aujourdhui":
            dl = v[key] - v["aujourdhui"]
            txt += f"  ({'+' if dl > 0 else '−'}{_fr(abs(dl))})"
        ax.text(v[key] + 8, yy + off, txt, va="center", fontsize=6.8, color=PROP if key == "reforme" else ENCRE2,
                fontweight="bold" if key == "reforme" else "normal")
ax.set_yticks(yy_)
ax.set_yticklabels(list(LIB.values()), fontsize=7.2)
ax.set_xlim(0, max(max(v.values()) for v in RES.values()) * 1.32)
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: _fr(v) + " €"))
ax.set_xlabel("Impôt sur le revenu, CSG et CRDS, € par mois (entre parenthèses : écart avec aujourd'hui)", fontsize=7.2)
ax.legend(handles=[Patch(color=AUJ, label="Aujourd'hui"), Patch(color=NAIF, label="Impôt individuel sans abattement"),
                   Patch(color=PROP, label="Notre réforme, avec l'abattement par enfant")],
          loc="lower center", bbox_to_anchor=(0.45, 1.0), ncol=3, fontsize=7)
axes(ax, grille="x")
ax.spines["left"].set_visible(False)
ax.tick_params(axis="y", length=0)
sauver(fig, "g14_menages",
       "OpenFisca-France 176.1 (droit des revenus 2025) pour aujourd'hui ; calculs des auteurs pour le nouvel impôt"
       " (note8p/ir_simple/note_report.py).",
       "Salaire médian : 2 183 € net par mois (secteur privé, 2023, Insee), soit 33 100 € brut par an ; pension médiane :"
       " 1 500 € brut par mois, ordre de grandeur (la DREES publie la moyenne, 1 666 € brut fin 2023, pas la médiane) ;"
       " enfants de 7 et 10 ans ; aucune niche. Impôt individuel sans abattement : même courbe, dont les taux montent"
       f" un peu plus tard (mi-hauteur à {_fr(round(YD0, -2))} € au lieu de {_fr(round(YD, -2))} €) puisque rien n'est rendu aux familles."
       f" Notre réforme : abattement de {_fr(round(AB, -1))} € par enfant sur le revenu du parent qui gagne le plus."
       " Forfait de 500 € par salaire dans les deux cas.")

(ICI / "sorties/note_report.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
print(json.dumps(out, indent=1, ensure_ascii=False))
