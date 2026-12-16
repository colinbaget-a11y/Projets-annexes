"""Contrôle de l'assiette du nouvel impôt sur le revenu (décembre 2026, après relecture externe).

Deux sorties dans note8p/sorties/ircsg7_assiette.md (et .json) :
1. le tableau de passage par tranche de revenu fiscal de référence (IRCOM, revenus 2024) : ce que le modèle retire
   (revenus hors barème) et ce qu'il garde (bénéfices et loyers), selon trois façons de répartir les revenus hors barème ;
2. la sensibilité du barème à cinq variantes : répartition des revenus hors barème (prorata, haut), bénéfices et loyers
   calés sur les totaux publiés (IRCSG_IND=cale), concubins avec enfants séparés des couples (IRCSG_FAM=concubins),
   salaires étrangers imposables en France réintégrés (cases 1AG à 1DG).
Chaque variante relance note8p/calculs/ircsg4_modele.py avec une variable d'environnement ; le scénario central
(sorties/ircsg4.json) n'est pas modifié. Lancement : python3 note8p/calculs/ircsg7_assiette.py (environ une minute).
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[1]
OUT = ICI.parent / "sorties"
sys.path[:0] = [str(RACINE / "ir_csg"), str(RACINE)]
import ir_csg as m  # noqa: E402

L = []


def p(s=""):
    L.append(s)


def fr(a, n=1):
    return f"{a:,.{n}f}".replace(",", " ").replace(".", ",")


# ------------------------------------------------------------------ 1. tableau par tranche
xc = m.distribution(indep="mixte")[0]                      # base calée (défaut)
os.environ["IRCSG_IND"] = "solde"
D = {mode: m.distribution(indep=mode)[0] for mode in ("prorata", "mixte", "haut")}   # ancienne base (solde)
x = D["mixte"]
del os.environ["IRCSG_IND"]
T = pd.DataFrame(dict(tranche=x.tranche, foyers_M=x.foyers / 1e6, rfr=x.rfr, salaires=x.sal_ircom, pensions=x.pens_ircom,
                      solde=x.autres, hb_prorata=D["prorata"].capital, hb_mixte=x.capital, hb_haut=D["haut"].capital,
                      benef_loyers=x.ind, benef_loyers_cale=xc.ind, hb_cale=xc.capital, ir_net=x.ir, ir_hors_bareme=x.ir_autres))


def part_haut(serie, q):
    """Part de `serie` détenue par la fraction q des foyers au RFR le plus élevé (foyers classés par tranche ; à
    l'intérieur d'une tranche, répartition uniforme [H])."""
    reste, tot = q * x.foyers.sum(), 0.0
    for i in reversed(range(len(x))):
        f = min(1.0, reste / x.foyers.iloc[i])
        tot += f * serie.iloc[i]
        reste -= f * x.foyers.iloc[i]
        if reste <= 0:
            break
    return tot / serie.sum()


CONC = {k: [part_haut(T[k], q) for q in (0.10, 0.01, 0.001)] for k in ("hb_prorata", "hb_mixte", "hb_haut", "hb_cale")}
CONC_DGFIP = [9.53 / 10.32, 8.08 / 10.32, 5.65 / 10.32]     # impôt hors barème, DGFiP Statistiques n° 41, tableau 2 (revenus 2024)

p("# Assiette du nouvel impôt sur le revenu : tableau par tranche et tests de sensibilité")
p()
p("Produit par `note8p/calculs/ircsg7_assiette.py`. Revenus de 2024, Md€. Statuts : [E] publié, [C] calcul, [H] hypothèse.")
p()
p("## 1. Comment le modèle construit l'assiette de chaque tranche")
p()
p("La DGFiP publie par tranche de revenu fiscal de référence (RFR) le nombre de foyers, le RFR, les salaires, les pensions "
  "et l'impôt net [E]. Elle ne publie pas les autres revenus par tranche. Le modèle les obtient par solde [C] : "
  "RFR − 90 % × (salaires + pensions), ramené à zéro s'il est négatif. De ce solde, il retire les revenus hors barème "
  f"(dividendes, intérêts, plus-values : {fr(m.CAP_PFU_TOT)} Md€ au total [E]) ; le reste est traité comme des bénéfices "
  "d'indépendants et des loyers, qui entrent dans le nouvel impôt. C'était la base du scénario central jusqu'au "
  "16/12/2026 ; le scénario central utilise désormais la colonne « calés » du tableau.")
p()
p("La répartition des revenus hors barème entre tranches n'est pas publiée. Trois conventions [H] : « prorata » (même "
  "part du solde dans chaque tranche), « haut » (logés d'abord dans les tranches les plus hautes), « mixte » (moyenne des "
  "deux, retenue dans le scénario central).")
p()
p("| Tranche de RFR (€) | Foyers (M) | RFR | Salaires | Pensions | Solde | Hors barème, prorata | mixte | haut | "
  "Bénéfices et loyers (solde) | idem, calés (central) | IR net | dont hors barème |")
p("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for _, r in T.iterrows():
    p(f"| {r.tranche} | {fr(r.foyers_M, 2)} | {fr(r.rfr)} | {fr(r.salaires)} | {fr(r.pensions)} | {fr(r.solde)} | "
      f"{fr(r.hb_prorata)} | {fr(r.hb_mixte)} | {fr(r.hb_haut)} | {fr(r.benef_loyers)} | {fr(r.benef_loyers_cale)} | "
      f"{fr(r.ir_net)} | {fr(r.ir_hors_bareme)} |")
s = T.drop(columns="tranche").sum()
p(f"| **Total** | {fr(s.foyers_M, 1)} | {fr(s.rfr)} | {fr(s.salaires)} | {fr(s.pensions)} | {fr(s.solde)} | "
  f"{fr(s.hb_prorata)} | {fr(s.hb_mixte)} | {fr(s.hb_haut)} | {fr(s.benef_loyers)} | {fr(s.benef_loyers_cale)} | "
  f"{fr(s.ir_net)} | {fr(s.ir_hors_bareme)} |")
p()
bas = T.tranche.isin(list(T.tranche[:4]))
p("**Deux défauts visibles dans ce tableau.**")
p()
p(f"- Sous 20 000 € de RFR ({fr(T.foyers_M[bas].sum(), 1)} millions de foyers), le solde est nul : le modèle n'y place "
  "aucun indépendant, aucun loyer, aucun revenu financier. Or la DGFiP attribue aux foyers non imposés "
  f"{fr(xc.attrs['ind_cale']['non_imposes_ind'])} Md€ de bénéfices et de loyers et "
  f"{fr(xc.attrs['ind_cale']['non_imposes_capital'])} Md€ de revenus hors barème [E]. Le solde est nul parce que le RFR "
  "est diminué de charges que le calcul ignore (frais réels, pensions alimentaires versées, épargne retraite, déficits).")
p(f"- Au total, les bénéfices et loyers obtenus par solde valent {fr(s.benef_loyers)} Md€, pour 113,9 Md€ publiés [E].")
p()
p("La colonne « calés » corrige les deux : total porté à 113,9 Md€ ; part des foyers non imposés répartie comme leur RFR "
  "[H] ; le reste garde la forme du solde.")
p()
p("**Les revenus hors barème sont-ils retirés aux bons foyers ?** Seul repère publié : la répartition de l'impôt hors "
  "barème par dixième de RFR par part (DGFiP Statistiques n° 41, revenus 2024) [E]. Le modèle classe par RFR du foyer, "
  "pas par part : la comparaison est indicative.")
p()
p("| Part détenue par les foyers les plus aisés | 10 % | 1 % | 0,1 % |")
p("|---|---:|---:|---:|")
p(f"| Impôt hors barème, DGFiP | {fr(100 * CONC_DGFIP[0], 0)} % | {fr(100 * CONC_DGFIP[1], 0)} % | {fr(100 * CONC_DGFIP[2], 0)} % |")
for k, lib in (("hb_prorata", "Revenus hors barème, convention prorata"), ("hb_mixte", "convention mixte, sans calage (ancien central)"),
               ("hb_haut", "convention haut"), ("hb_cale", "mixte, calé sur les non-imposés (central)")):
    p(f"| {lib} | {fr(100 * CONC[k][0], 0)} % | {fr(100 * CONC[k][1], 0)} % | {fr(100 * CONC[k][2], 0)} % |")
p()

# ------------------------------------------------------------------ 2. sensibilité du barème
_ANC = {"IRCSG_IND": "solde", "IRCSG_FAM": "couples"}
VARIANTES = [("central", "Scénario central (base calée, concubins séparés)", {}),
             ("ancien", "Ancien scénario central (solde, tous les enfants aux couples)", _ANC),
             ("prorata", "Ancien, hors barème réparti au prorata", dict(_ANC, CAPITAL="prorata")),
             ("haut", "Ancien, hors barème logé en haut", dict(_ANC, CAPITAL="haut")),
             ("cale", "Ancien, bénéfices et loyers calés seuls", dict(_ANC, IRCSG_IND="cale")),
             ("fam", "Ancien, concubins séparés seuls", dict(_ANC, IRCSG_FAM="couples") | {"IRCSG_FAM": "concubins"}),
             ("central_haut", "Central, hors barème logé en haut", {"CAPITAL": "haut"}),
             ("central_prorata", "Central, hors barème réparti au prorata", {"CAPITAL": "prorata"}),
             ("etr", "Salaires étrangers imposables en France (1AG) réintégrés, CSG comprise (majorant)", {"_PATCH": "1"})]
RES = {}
for cle, lib, env in VARIANTES:
    nom = f"_sens_{cle}"
    e = dict(os.environ, IRCSG_SORTIE=nom, **{k: v for k, v in env.items() if not k.startswith("_")})
    if "_PATCH" in env:
        code = ("import sys, runpy; sys.path[:0]=[%r, %r, %r]; import ir_csg as m; m.PART_SAL=(823.9+13.3)/925.4; "
                "sys.argv=[%r]; runpy.run_path(sys.argv[0], run_name='__main__')"
                % (str(RACINE / "ir_csg"), str(RACINE), str(ICI), str(ICI / "ircsg4_modele.py")))
        cmd = [sys.executable, "-c", code]
    else:
        cmd = [sys.executable, str(ICI / "ircsg4_modele.py")]
    subprocess.run(cmd, env=e, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    r = json.loads((OUT / f"{nom}.json").read_text(encoding="utf-8"))
    for suf in (".json", "_calculs.txt"):
        (OUT / f"{nom}{suf}").unlink()
    c = {s_["etape"]: s_["Md"] for s_ in r["cascade_brute"]}
    mc = r["moyennes_categories"]
    RES[cle] = dict(libelle=lib, taux=r["bareme"]["taux"], ecart_inexplique=r["recette_a_tenir"]["ecart_inexplique"],
                    cible=r["recette_a_tenir"]["cible_finale"], observe=c["observe"], conjugal=c["conjugal"], qf=c["qf"],
                    franchise=c["franchise"], bareme=c["bareme"], retraites=mc["Retraités"]["net"], actifs=mc["Actifs"]["net"],
                    couples_sans_enfant_M=mc["Couples d'actifs sans enfant"]["foyers_M"])
ref = json.loads((OUT / "ircsg4.json").read_text(encoding="utf-8"))["bareme"]["taux"]
assert max(abs(a - b) for a, b in zip(ref, RES["central"]["taux"])) < 1e-9, "le scénario central a changé"

p("## 2. Ce que ces choix changent au barème")
p()
p("Chaque ligne relance le modèle complet avec une seule modification. Le barème est recalé à chaque fois pour rendre "
  "ce qui est pris.")
p()
p("| Variante | Taux à 0 € | à 1 Smic | à 2 Smic | à 3,5 Smic | Écart inexpliqué (Md€) | Quotient conjugal | Quotient "
  "familial | Franchise | Effort net des retraités (€ par foyer) |")
p("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for cle, d in RES.items():
    t = d["taux"]
    p(f"| {d['libelle']} | {fr(100 * t[0], 2)} % | {fr(100 * t[1], 2)} % | {fr(100 * t[3], 2)} % | {fr(100 * t[4], 2)} % | "
      f"{fr(d['ecart_inexplique'])} | {fr(d['conjugal'])} | {fr(d['qf'])} | {fr(d['franchise'])} | {fr(d['retraites'], 0)} |")
p()
t0 = [d["taux"][0] for d in RES.values()]
ue = [d["ecart_inexplique"] for d in RES.values()]
p(f"**Lecture.** D'une variante à l'autre, tous les taux bougent ensemble de {fr(100 * (min(t0) - RES['central']['taux'][0]), 2)} à "
  f"+{fr(100 * (max(t0) - RES['central']['taux'][0]), 2)} point autour du scénario central. Un point vaut environ 13 Md€ : "
  "la bande représente moins de 1 Md€.")
p()
p("**Pourquoi le barème bouge si peu.** Le barème n'est pas réglé sur la recette observée, mais sur ce que le droit "
  "actuel rapporte *dans le modèle*, niches déduites. Quand une variante ajoute de l'assiette ou la déplace, l'impôt "
  "actuel simulé et le nouvel impôt simulé montent ou baissent ensemble.")
p()
p(f"**Ce qui bouge : l'écart inexpliqué**, de {fr(min(ue))} à {fr(max(ue))} Md€. C'est l'impôt que le droit actuel "
  "rapporterait dans le modèle au-delà de ce que la DGFiP constate, une fois toutes les niches connues retirées. Le "
  "modèle suppose que le nouvel impôt est surestimé du même montant [H]. Si cet écart venait au contraire d'avantages du "
  "droit actuel absents du modèle et que la réforme supprime, le nouvel impôt rapporterait ce montant en plus : la "
  "réforme serait une hausse d'impôt de cet ordre : le budget y gagne, le contribuable y perd. Le cas inverse (un nouvel "
  "impôt surestimé de plus que cet écart) n'est pas exclu, mais aucune variante ne l'indique.")
p()
p("## 3. Salaires de source étrangère : une exclusion trop large")
p()
p("Le modèle retire ensemble 33,0 Md€ de salaires étrangers, au motif qu'un crédit d'impôt annule l'impôt français. "
  "C'est vrai pour une partie seulement (brochure pratique de l'impôt sur le revenu 2025, p. 83-84 et 359 ; notice du "
  "formulaire 2047 ; totaux par case des déclarations, revenus 2024) [E] :")
p()
p("- **Cases 1AF à 1DF, 19,7 Md€.** Résidents dont le salaire étranger ouvre droit à un crédit d'impôt égal à l'impôt "
  "français : pas d'impôt français net, mais ce salaire relève le taux appliqué aux autres revenus du foyer. La même "
  "case reçoit les salaires français des non-résidents, soumis à une retenue à la source. Les deux ne sont pas séparés "
  "dans les totaux publiés.")
p("- **Cases 1AG à 1DG, 13,3 Md€.** Salaires imposables en France au barème, notamment ceux des frontaliers (cantons "
  "suisses de l'accord frontalier, zones frontalières belge et allemande). Le modèle les exclut à tort.")
p("- **CSG et CRDS.** Dues seulement si le salarié relève de l'assurance maladie française. La case correspondante "
  "(8TR) ne totalise que 0,16 Md€ : presque aucun de ces salaires ne paie la CSG [C, lecture des totaux].")
p()
p("Conséquence sur le chiffrage : réintégrer les 13,3 Md€ déplace le barème de +0,01 point (dernière ligne du tableau "
  "ci-dessus, qui leur applique à tort la CSG : c'est un majorant). Ce qui reste à décider est une règle, pas un chiffre : "
  "un frontalier paie aujourd'hui l'impôt au barème sans CSG ; un impôt fusionné lui ferait payer l'équivalent de la "
  "CSG, sauf régime particulier.")
p()
p("## 4. Dividendes imposés au barème sur option")
p()
p("2 540 106 foyers ont coché la case 2OP pour les revenus de 2024 (881 000 en 2018) [E, totaux par case]. Le montant "
  "des revenus et de l'impôt concernés n'est publié nulle part [recherche infructueuse]. Dans le modèle, tous les "
  "revenus financiers sont retirés de l'assiette, option ou non. L'impôt au barème payé par les optants reste dans "
  "l'impôt observé : il réduit d'autant l'écart inexpliqué affiché, sans toucher au barème. La question ouverte est là "
  "aussi une règle : que devient l'option quand le barème actuel disparaît.")
p()
p("## 5. Familles")
p()
p("Dans l'ancien scénario central, 87 % des couples d'actifs ont des enfants, parce que tous les enfants hors parents isolés "
  "leur sont attribués. Or 57 % des foyers mariés ou pacsés n'ont personne à charge (DGFiP Analyses n° 8, janvier 2025, "
  "revenus 2022) [E]. La variante « concubins » cale la part des couples avec enfants sur ce chiffre et donne les enfants "
  "restants à des déclarants seuls sans la case T [H] ; elle est désormais dans le scénario central. Seule, elle déplace le barème de −0,04 point. Le quotient familial tombe de "
  f"{fr(RES['ancien']['qf'])} à {fr(RES['central']['qf'])} Md€ et la franchise de {fr(-RES['ancien']['franchise'])} à "
  f"{fr(-RES['central']['franchise'])} Md€. Les résultats par type de famille (gains et pertes des "
  "couples avec un, deux ou trois enfants) restent fragiles à ce niveau de détail ; les totaux le sont moins.")
p()
(OUT / "ircsg7_assiette.md").write_text("\n".join(L) + "\n", encoding="utf-8")
json.dump(dict(tableau=T.to_dict(orient="records"), concentration=dict(dgfip_impot_hors_bareme=CONC_DGFIP, **CONC),
               variantes=RES), open(OUT / "ircsg7_assiette.json", "w"), ensure_ascii=False, indent=1, default=float)
print("\n".join(L[-14:]))
