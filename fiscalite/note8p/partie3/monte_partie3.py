"""Monte le Word de la partie III à partir du texte de Colin, sans en modifier une phrase.

Entrée  : source/Partie-III-Sorbon-texte-Colin.docx (texte de Colin du 19/12/2026, intact).
Sortie  : Partie-III-Sorbon.docx.
Forme   : mise en page des parties I et II échangées avec la fondation (Cambria 10,5, interligne 1,15, mêmes marges).
Ajouts  : 1. une courte note de lecture en tête (le plan suivi est celui du 14/12) ;
          2. un rappel « Plan du 14 décembre » en tête de chaque section qui reste à écrire ;
          3. cinq graphiques (fig/*.png, produits par figures_partie3.py) : taux marginal et moyen, valeur des
             terrains, régularité comparée des droits de mutation, logement de 300 000 euros ;
          4. en 1.8, le tableau des chiffrages disponibles (sorties/bouclage5.json) et la variante foncière ;
          5. quatre commentaires en marge là où le texte et les chiffrages diffèrent ;
          6. une section finale « Vérification des chiffres du texte ».
Lancer : python3 note8p/partie3/monte_partie3.py
"""
import copy
import json
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor, Twips
from docx.text.paragraph import Paragraph
from docx.text.run import Run

ICI = Path(__file__).resolve().parent
N8 = ICI.parent
FIG = ICI / "fig"
doc = Document(ICI / "source/Partie-III-Sorbon-texte-Colin.docx")
body = doc.element.body
LARGEUR = 11906 - 2 * 1320          # largeur du texte en twips (A4, marges des parties I et II)
BLEU, BLEU_FOND, GRIS_FOND = "003399", "EEF2FA", "F1F1EE"
B5 = json.loads((N8 / "sorties/bouclage5.json").read_text(encoding="utf-8"))
P5 = json.loads((N8 / "sorties/pfu5.json").read_text(encoding="utf-8"))
IS8 = json.loads((N8 / "sorties/is8.json").read_text(encoding="utf-8"))
PARAM = json.loads((N8 / "parametres.json").read_text(encoding="utf-8"))
FIGJ = json.loads((ICI / "figures_partie3.json").read_text(encoding="utf-8"))


# ------------------------------------------------------------------ mise en page des parties I et II du rapport
# Relevée sur les Word échangés avec la fondation : Cambria 10,5 points, interligne 1,15, 6 points après le paragraphe,
# texte justifié, marges de 2,2 cm (haut, bas) et 2,33 cm (côtés), titres en bleu 003399. Seule la forme change.
def mise_en_page():
    sec = doc.sections[0]
    sec.top_margin = sec.bottom_margin = Twips(1250)
    sec.left_margin = sec.right_margin = Twips(1320)
    sec.header_distance = sec.footer_distance = Twips(620)

    par_id = {st.style_id: st for st in doc.styles}      # par identifiant : python-docx traduit mal « Heading 1 »

    def regle(nom, taille, apres, avant=0, couleur="1A1A19", justifie=False, interligne=1.15, gras=None, italique=None):
        st = par_id[nom.replace(" ", "")]
        st.font.size = Pt(taille)
        st.font.color.rgb = RGBColor.from_string(couleur)
        if gras is not None:
            st.font.bold = gras
        if italique is not None:
            st.font.italic = italique
        rf = st.element.rPr.find(qn("w:rFonts"))
        if rf is not None:                       # les titres pointaient vers la police du thème, qui l'emporte sur Cambria
            for a in list(rf.attrib):
                if a.endswith("Theme") or a.endswith("theme"):
                    del rf.attrib[a]
            for a in ("w:ascii", "w:hAnsi", "w:cs"):
                rf.set(qn(a), "Cambria")
        pf = st.paragraph_format
        pf.space_after, pf.space_before, pf.line_spacing = Pt(apres), Pt(avant), interligne
        if justifie:
            pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    for nom in ("Normal", "Body Text", "First Paragraph"):
        regle(nom, 10.5, 6, justifie=True)
    regle("Compact", 10.5, 3, justifie=True)
    regle("Block Text", 10, 4)
    regle("Footnote Text", 9, 2, interligne=1.0)
    regle("Heading 1", 15, 10, avant=0, couleur="003399", interligne=1.1, gras=True)
    regle("Heading 2", 13, 6, avant=16, couleur="003399", interligne=1.1, gras=True)
    regle("Heading 3", 11.5, 5, avant=12, couleur="003399", interligne=1.1, gras=True)
    regle("Heading 4", 10.5, 4, avant=9, couleur="003399", interligne=1.1, gras=True, italique=True)
    h1 = par_id["Heading1"].element.get_or_add_pPr()
    bd = OxmlElement("w:pBdr")
    bas = OxmlElement("w:bottom")
    for k, v in (("val", "single"), ("sz", "6"), ("space", "6"), ("color", "C9D3EA")):
        bas.set(qn(f"w:{k}"), v)
    bd.append(bas)
    ancre = h1.find(qn("w:widowControl"))             # ordre du schéma : pBdr vient après widowControl
    (ancre.addnext(bd) if ancre is not None else h1.insert(0, bd))
    for t in body.iter(qn("w:tbl")):             # tableaux du texte : 9 points comme dans les parties I et II
        for z in t.iter(qn("w:sz"), qn("w:szCs")):
            if z.get(qn("w:val")) == "20":
                z.set(qn("w:val"), "18")


mise_en_page()


def fr(x, d=1, signe=False):
    s = f"{x:+.{d}f}" if signe else f"{x:.{d}f}"
    return s.replace(".", ",").replace("-", "−")


# ------------------------------------------------------------------ outils
def par_qui_commence(debut, n=0):
    """n-ième paragraphe du corps (hors tableaux) qui commence par `debut`."""
    norm = lambda t: t.replace("\u00a0", " ").replace("\u202f", " ")   # noqa: E731
    vus = [p for p in doc.paragraphs if norm(p.text.strip()).startswith(norm(debut))]
    assert len(vus) > n, f"paragraphe introuvable : {debut!r}"
    return vus[n]


PUCE = copy.deepcopy(par_qui_commence("Comptes.")._p.pPr)       # puce du texte d'origine (style Compact)


def paragraphe(morceaux, style="BodyText", taille=10, centre=False, couleur=None, apres=80, avant=0, garde=False,
               puce=False):
    """Crée un paragraphe détaché. morceaux : texte, ou liste de (texte, 'b' | 'i' | 'bi' | '')."""
    p = doc.add_paragraph(style=style)
    body.remove(p._p)
    if puce:
        p._p.remove(p._p.pPr)
        p._p.insert(0, copy.deepcopy(PUCE))
    if isinstance(morceaux, str):
        morceaux = [(morceaux, "")]
    for texte, f in morceaux:
        r = p.add_run(texte)
        r.font.name, r.font.size = "Cambria", Pt(taille)
        r.bold, r.italic = ("b" in f) or None, ("i" in f) or None
        if couleur:
            r.font.color.rgb = RGBColor.from_string(couleur)
    pf = p.paragraph_format
    pf.space_after, pf.space_before = Pt(apres / 20), Pt(avant / 20)
    pf.first_line_indent = Cm(0) if not puce else pf.first_line_indent
    if centre:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif not puce:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    if garde:
        pf.keep_with_next = True
    return p._p


def _bordures(tblPr, couleur=None, gauche_seule=False, toutes="BFC5CC"):
    b = OxmlElement("w:tblBorders")
    for cote in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{cote}")
        if couleur is None and toutes is None:
            e.set(qn("w:val"), "nil")
        elif gauche_seule:
            e.set(qn("w:val"), "single" if cote == "left" else "nil")
            e.set(qn("w:sz"), "24")
            e.set(qn("w:color"), couleur)
        else:
            e.set(qn("w:val"), "single")
            e.set(qn("w:sz"), "4")
            e.set(qn("w:color"), toutes)
        e.set(qn("w:space"), "0")
        b.append(e)
    tblPr.append(b)


def tableau(lignes, largeurs, entete=True, taille=9, fond_entete="E9EEF4", bordures="BFC5CC", gras_derniere=False):
    """Tableau détaché ; lignes = listes de cellules (texte ou liste de morceaux) ; largeurs en twips."""
    t = doc.add_table(rows=len(lignes), cols=len(largeurs))
    tbl = t._tbl
    body.remove(tbl)
    pr = tbl.tblPr
    for e in list(pr):
        if e.tag in (qn("w:tblStyle"), qn("w:tblW")):
            pr.remove(e)
    w = OxmlElement("w:tblW")
    w.set(qn("w:type"), "dxa")
    w.set(qn("w:w"), str(sum(largeurs)))
    pr.insert(0, w)
    jc = OxmlElement("w:jc")
    jc.set(qn("w:val"), "center")
    pr.append(jc)
    lay = OxmlElement("w:tblLayout")
    lay.set(qn("w:type"), "fixed")
    pr.append(lay)
    _bordures(pr, toutes=bordures)
    for g, larg in zip(tbl.tblGrid.findall(qn("w:gridCol")), largeurs):
        g.set(qn("w:w"), str(larg))
    for i, ligne in enumerate(lignes):
        for j, cellule in enumerate(ligne):
            c = t.cell(i, j)
            tcPr = c._tc.get_or_add_tcPr()
            tcW = tcPr.find(qn("w:tcW"))
            if tcW is None:
                tcW = OxmlElement("w:tcW")
                tcPr.append(tcW)
            tcW.set(qn("w:type"), "dxa")
            tcW.set(qn("w:w"), str(largeurs[j]))
            if entete and i == 0 and fond_entete:
                shd = OxmlElement("w:shd")
                shd.set(qn("w:val"), "clear")
                shd.set(qn("w:fill"), fond_entete)
                tcPr.append(shd)
            p = c.paragraphs[0]
            morceaux = [(cellule, "")] if isinstance(cellule, str) else cellule
            for texte, f in morceaux:
                r = p.add_run(texte)
                r.font.name, r.font.size = "Cambria", Pt(taille)
                r.bold = True if ("b" in f or (entete and i == 0) or (gras_derniere and i == len(lignes) - 1)) else None
                r.italic = True if "i" in f else None
            pf = p.paragraph_format
            pf.space_before, pf.space_after, pf.first_line_indent = Pt(2.5), Pt(2.5), Cm(0)
            pf.line_spacing = 1.0
            pf.keep_with_next = i < len(lignes) - 1          # le tableau ne se coupe pas entre deux pages
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if (j > 0 and _nombre(morceaux)) else WD_ALIGN_PARAGRAPH.LEFT
    return tbl


def _nombre(morceaux):
    s = "".join(t for t, _ in morceaux).strip()
    return bool(s) and s[0] in "+−0123456789" and len(s) <= 7


def encadre(contenu, fond=BLEU_FOND, trait=BLEU):
    """Encadré d'une cellule, fond coloré et filet à gauche. contenu : liste de p-éléments (paragraphe(...))."""
    t = doc.add_table(rows=1, cols=1)
    tbl = t._tbl
    body.remove(tbl)
    pr = tbl.tblPr
    for e in list(pr):
        if e.tag in (qn("w:tblStyle"), qn("w:tblW")):
            pr.remove(e)
    w = OxmlElement("w:tblW")
    w.set(qn("w:type"), "dxa")
    w.set(qn("w:w"), str(LARGEUR))
    pr.insert(0, w)
    if trait:
        _bordures(pr, couleur=trait, gauche_seule=True)
    else:
        _bordures(pr, couleur=None, toutes=None)
    mar = OxmlElement("w:tblCellMar")
    for cote, v in (("top", 90), ("left", 170 if trait else 0), ("bottom", 60), ("right", 170 if trait else 0)):
        e = OxmlElement(f"w:{cote}")
        e.set(qn("w:w"), str(v))
        e.set(qn("w:type"), "dxa")
        mar.append(e)
    pr.append(mar)
    tbl.tblGrid.find(qn("w:gridCol")).set(qn("w:w"), str(LARGEUR))
    c = t.cell(0, 0)
    tcPr = c._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), fond)
    tcPr.append(shd)
    vide = c.paragraphs[0]._p
    for e in contenu:
        c._tc.append(e)
    c._tc.remove(vide)
    return tbl


def figure(noms, largeur_cm, titre, note):
    """Bloc insécable : une image, ou deux côte à côte dans un tableau sans bordure, puis le titre et la note."""
    def image(nom, cible):
        cible.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf = cible.paragraph_format
        pf.space_before, pf.space_after, pf.first_line_indent, pf.keep_with_next = Pt(2), Pt(0), Cm(0), True
        cible.add_run().add_picture(str(FIG / f"{nom}.png"), width=Cm(largeur_cm))

    if len(noms) == 1:
        p = doc.add_paragraph(style="BodyText")
        body.remove(p._p)
        image(noms[0], p)
        haut = p._p
    else:
        t = doc.add_table(rows=1, cols=len(noms))
        haut = t._tbl
        body.remove(haut)
        pr = haut.tblPr
        for e in list(pr):
            if e.tag in (qn("w:tblStyle"), qn("w:tblW")):
                pr.remove(e)
        w = OxmlElement("w:tblW")
        w.set(qn("w:type"), "dxa")
        w.set(qn("w:w"), str(LARGEUR))
        pr.insert(0, w)
        lay = OxmlElement("w:tblLayout")
        lay.set(qn("w:type"), "fixed")
        pr.append(lay)
        _bordures(pr, couleur=None, toutes=None)
        mar = OxmlElement("w:tblCellMar")
        for cote in ("top", "left", "bottom", "right"):
            e = OxmlElement(f"w:{cote}")
            e.set(qn("w:w"), "0")
            e.set(qn("w:type"), "dxa")
            mar.append(e)
        pr.append(mar)
        col = LARGEUR // len(noms)
        for g in haut.tblGrid.findall(qn("w:gridCol")):
            g.set(qn("w:w"), str(col))
        for nom, c in zip(noms, t.rows[0].cells):
            tcW = c._tc.get_or_add_tcPr().get_or_add_tcW()
            tcW.set(qn("w:type"), "dxa")
            tcW.set(qn("w:w"), str(col))
            image(nom, c.paragraphs[0])
    tbl = encadre([paragraphe([(titre, "b")], taille=9.5, couleur=BLEU, apres=60, avant=40, garde=True),
                   haut,
                   paragraphe(note, taille=8, couleur="555555", apres=60, avant=40)],
                  fond="FFFFFF", trait=None)
    tbl.tr_lst[0].get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    return [espace(3), tbl, espace(6)]


def apres(ancre, elements):
    """Insère les éléments, dans l'ordre, après l'élément ancre (paragraphe ou tableau)."""
    a = ancre._p if isinstance(ancre, Paragraph) else ancre
    for e in elements:
        a.addnext(e)
        a = e
    return a


def espace(pts=6):
    p = paragraphe("", taille=4, apres=pts * 20)
    return p


def tableau_suivant(par):
    e = par._p.getnext()
    while e is not None and e.tag != qn("w:tbl"):
        e = e.getnext()
    return e


def isoler(par, phrase):
    """Coupe le run qui contient `phrase` pour en faire un run à part ; renvoie ce run (ancre de commentaire)."""
    for r in par.runs:
        if phrase in r.text:
            avant, apres_ = r.text.split(phrase, 1)
            r.text = avant
            milieu, fin = copy.deepcopy(r._r), copy.deepcopy(r._r)
            r._r.addnext(milieu)
            milieu.addnext(fin)
            rm, rf = Run(milieu, par), Run(fin, par)
            rm.text, rf.text = phrase, apres_
            return rm
    raise AssertionError(f"phrase introuvable : {phrase!r}")


def commente(debut_par, phrase, texte, n=0):
    run = isoler(par_qui_commence(debut_par, n), phrase)
    doc.add_comment(runs=run, text=texte, author="Vérification des chiffrages", initials="VC")


def titre_plan(suite=None):
    return paragraphe([("Plan du 14 décembre", "b")], taille=9.5, couleur=BLEU, apres=50, garde=True)


def cite(texte):
    return paragraphe(texte, taille=9.5, apres=50)


def puce(texte):
    return paragraphe(texte, style="Compact", taille=9.5, puce=True, apres=30)


# ================================================================== 1. sections de Corentin : son plan en encadré
def bloc_corentin(titre_section, contenu, niveau_suivant=None):
    h = par_qui_commence(titre_section)
    apres(h, [encadre(contenu), espace(4)])


bloc_corentin("1.2. Le financement de la protection sociale", [
    titre_plan(),
    cite("« Travail – rendre au travail sa promesse en réformant le financement de notre protection sociale : des "
         "cotisations plus faibles compensées par une TVA plus large. Réduire fortement les taux réduits de TVA ; "
         "lorsque leur suppression pénalise les ménages modestes, restituer directement le gain du côté des "
         "prestations sociales plutôt que par un taux réduit bénéficiant à tous. Utiliser ensuite une hausse de la "
         "TVA, dite « emploi », pour financer une baisse des cotisations et réduire la taxation du travail. »"),
    cite("« Nous transformons en profondeur le financement de notre modèle social, aujourd'hui illisible. D'une part, "
         "les branches vieillesse, AT-MP et l'assurance chômage redeviennent quasi entièrement contributives. D'autre "
         "part, les branches maladie, famille et autonomie relèvent exclusivement d'un financement par l'impôt sur le "
         "modèle beveridgien. »"),
    cite("Question laissée ouverte dans le plan : « ce basculement revient-il à faire passer la protection sociale "
         "d'un modèle bismarckien, financé par les cotisations, à un modèle beveridgien, financé par l'impôt ? »"),
])

bloc_corentin("1.4.a. Les impôts de production", [
    titre_plan(),
    cite("« Entreprises – cesser de taxer avant le bénéfice mais empêcher le contournement de l'impôt. Réduire "
         "massivement les impôts de production (CVAE, C3S…) et réduire parallèlement les aides qui compensent ces "
         "prélèvements à travers un « zéro aide contre zéro impôt de production ». »"),
    cite("Élément à trancher du plan : « Les impôts de production. Soit supprimer la C3S et refondre la CVAE ; soit "
         "supprimer la C3S, la CVAE et la CFE, en rendant aux collectivités une ressource propre par une fiscalité "
         "foncière modernisée plutôt que par une dotation. »"),
    cite("Le plan prévoyait aussi de « sécuriser l'assiette de l'IS pour que les grands groupes paient le taux "
         "affiché », avec un encadré possible sur un impôt progressif : la section 1.4.b retient un taux unique de "
         "25 %."),
])

bloc_corentin("1.5.b. Les donations, les successions", [
    titre_plan(),
    cite("« Mieux encadrer certains dispositifs d'évitement de l'impôt comme les holdings. Enfin, il faut refonder la "
         "fiscalité sur les transmissions, aujourd'hui complexe et vectrice d'inégalités. Une piste est de s'inspirer "
         "du modèle irlandais/allemand et de l'organiser autour de quatre principes : un abattement unique, élevé, "
         "valable pour la vie entière, qui affranchisse l'immense majorité de la population ; un barème unique, plus "
         "faible mais effectif, appliqué au cumul reçu par chacun en contrepartie de la suppression des niches, et "
         "qui rende enfin sa liberté au geste de transmettre à qui l'on veut ; des taux réduits pour les "
         "transmissions reçues tôt ; un seul régime dérogatoire pour les transmissions d'entreprise, recentré sur le "
         "seul outil productif, plafonné et conditionné, à l'allemande, pour protéger en priorité nos TPE et PME. »"),
    cite("« Politiquement, c'est un impôt souvent rejeté par l'opinion. Toutefois, notre réforme bénéficiera à "
         "l'immense majorité des Français, notamment la classe moyenne, en demandant une contribution un peu plus "
         "importante des grandes fortunes. »"),
    cite("« Les holdings ou les transmissions investissant dans des fondations d'intérêt public pourraient limiter "
         "leur imposition. »"),
])

bloc_corentin("1.7. La fiscalité du carbone", [
    titre_plan(),
    cite("« Externalités : assumer les taxes qui corrigent réellement un coût collectif. À commencer par la fiscalité "
         "carbone. » Mesure annoncée : « nouvelle grande accise carbone »."),
    cite("« La liste pourrait inclure le tabac, le sucre et d'autres consommations nocives : ces taxes corrigent un "
         "coût collectif et allègent aussi, à terme, les dépenses de santé. »"),
])

bloc_corentin("2.1. Du travail vers la consommation", [
    titre_plan(),
    cite("Éléments à trancher du plan :"),
    puce("« Les taux réduits de TVA. Soit les réduire fortement en compensant les ménages modestes par les "
         "prestations ; soit les préserver sur les produits de première nécessité. »"),
    puce("« La TVA sociale : quel prélèvement baisser ? Soit les cotisations patronales, ce qui réduit directement "
         "le coût du travail ; soit les prélèvements salariés (CSG d'activité ou cotisations vieillesse), ce qui "
         "relève le salaire net sans baisser directement le coût du travail. »"),
])

bloc_corentin("2.2. De la constitution à la transmission", [
    titre_plan(),
    cite("« Rechercher davantage de neutralité dans la fiscalité du capital et réexaminer l'équilibre entre taxation "
         "de son accumulation et de sa transmission. »"),
    cite("Élément à trancher du plan : « La transmission. Soit exposer les arguments pour et contre sans trancher ; "
         "soit en faire un axe du rapport, avec un impôt sur l'héritier calculé sur tout ce que chacun reçoit au "
         "cours de sa vie (abattement élevé exonérant l'immense majorité, barème unique quel que soit le lien de "
         "parenté, taux réduit pour ce qu'on reçoit jeune, sur le modèle irlandais), la plus-value constatée au décès "
         "et payée à la revente, et la fermeture des portes de sortie (pacte Dutreil plafonné à l'allemande, exit tax "
         "durcie, registre des transmissions). Ce second choix suppose de corriger d'abord les inégalités qui "
         "tiennent à la naissance. »"),
])

bloc_corentin("2.3. Jusqu", [
    titre_plan(),
    cite("Mesure annoncée dans le bloc « Capital » : « fiscalité incitative à la prise de risque et au financement "
         "de l'innovation ». « Sur la taxation du capital, l'idée n'est pas d'alourdir la taxation mais de favoriser "
         "la prise de risque pour financer l'avenir du pays. »"),
    cite("Élément à trancher du plan : « Les plus-values. Soit rechercher la neutralité entre supports ; soit alléger "
         "leur imposition pour récompenser la prise de risque, voire les exonérer après une longue détention. »"),
])

bloc_corentin("3. Passer du système actuel", [
    titre_plan(),
    puce("« Réformer par paquets cohérents. Une suppression de niche doit être accompagnée de la baisse de taux "
         "qu'elle finance ; une hausse de TVA, de la baisse de cotisations correspondante. Hausses, baisses et "
         "compensations doivent être votées ensemble pour éviter que seules les premières soient effectivement mises "
         "en œuvre : une réforme d'ensemble, aux éléments indissociables, qui appelle un mandat clair. »"),
    puce("« Préserver le rendement et limiter les ruptures distributives. Compenser directement les ménages "
         "réellement perdants plutôt que recréer des exceptions fiscales. »"),
    puce("« Décider immédiatement la cible, mais étaler certaines transitions. Les droits acquis et les situations "
         "constituées peuvent nécessiter une extinction progressive. »"),
    puce("« Un calendrier en plusieurs temps. Commencer par ce qui se finance de soi-même (le troc aides contre "
         "impôts de production, la TVA sociale) avant les réformes dont le rendement est plus long à venir. »"),
    puce("« Nécessité de mettre en œuvre des réformes structurelles pour complémenter le financement : réforme des "
         "retraites, sortir des 35 heures… »"),
    cite("Restent aussi, parmi les éléments à trancher du plan, les retraites (âge, durée, étage de capitalisation) "
         "et l'efficience de la dépense publique."),
])

# ================================================================== 2. graphiques
a = tableau_suivant(par_qui_commence("L’un des principaux bénéfices économiques"))
note_tableau = par_qui_commence("Calculs des auteurs pour un salarié célibataire")
apres(note_tableau, figure(["fig_taux_marginal", "fig_taux_moyen"], 7.6, 
    "Graphiques 1 et 2 — Taux marginal et taux moyen d'imposition d'un salarié célibataire sans enfant",
    "Note : le « lissage seul » applique un barème continu de 8 à 50 % en conservant les niches et les quotients ; "
    "l'écart avec la réforme mesure ce que permet l'élargissement de l'assiette. Impôt sur le revenu, CSG, CRDS et "
    "contribution sur les hauts revenus, en proportion du revenu après cotisations. Calculs des auteurs, législation "
    "et revenus de 2025."))

V = FIGJ["variations_annuelles_2008_2024"]
apres(par_qui_commence("La valeur du sol présente également"),
      figure(["fig_sol_pib", "fig_sol_variations"], 7.6,
          "Graphiques 3 et 4 — La valeur des terrains : une assiette devenue considérable, plus régulière que les ventes",
          f"Note : à gauche, valeur des terrains sous les bâtiments et des logements hors terrain, en % du PIB, de 1978 à "
          f"2024 ; la valeur des terrains est un solde (prix de marché moins coût de reconstruction), révisé d'une "
          f"publication à l'autre. À droite, recettes des droits de mutation des collectivités et valeur des terrains "
          f"bâtis : de 2022 à 2024, les premières ont baissé de {fr(-V['dmto_2022_2024_pct'], 0)} %, la seconde de "
          f"{fr(-V['sol_2022_2024_pct'], 0)} %. Avant 2008, la valeur des terrains avait en revanche augmenté de 16 à "
          f"39 % par an pendant neuf ans. Source : Insee, comptes de patrimoine et comptes nationaux ; calculs des auteurs."))

apres(par_qui_commence("Le remplacement d’une partie des droits de mutation"),
      figure(["fig_foncier_menage"], 7.6,
          "Graphique 5 — Ce que paie l'acheteur d'un logement de 300 000 euros, selon le temps qu'il y passe",
          "Note : 18 000 euros de droits aujourd'hui ; après la réforme, 9 000 euros à l'achat puis 250 ou 500 euros par "
          "an selon que le terrain représente un tiers ou les deux tiers du prix. Les deux situations se rejoignent au "
          "bout de 36 et de 18 ans. Valeur du terrain constante, sans actualisation. Calculs des auteurs."))

# ================================================================== 3. comptes de Colin en 1.8
A = B5["annuel"]
ANS = ("2028", "2029", "2030", "2031", "2032", "2035", "2040")
IS_CLES = ("is_net_prudent", "is_revalorisation_deficits", "cir_tiers_restant", "is_outre_mer", "is_niches_sectorielles",
           "is_boite_brevets", "is_deduction_des_2028", "is_fin_surtaxe", "is_fin_csb")
lig = {
    "Impôt sur le revenu (heures supplémentaires)": [A[a]["heures_sup_cotisations"] for a in ANS],
    "Impôt sur les sociétés": [sum(A[a][k] for k in IS_CLES) for a in ANS],
    "Épargne": [A[a]["pfu_assiette_large"] for a in ANS],
    "Fiscalité immobilière": [A[a]["foncier_taxe_sol"] + A[a]["foncier_dmto"] + A[a]["foncier_autres"] for a in ANS],
    "Solde": [A[a]["solde"] for a in ANS],
}
PLUS = PARAM.get("variante_foncier_plus", {}).get("montant_md", 5.0)         # variante : impôts fonciers relevés
part = {"2027": 0.0, "2028": 1 / 3, "2029": 2 / 3}                              # mêmes trois paliers que la contribution
sv = {a: A[a]["solde"] + PLUS * part.get(a, 1.0) for a in A}
rows = [["Md€ de 2025"] + list(ANS)] + \
       [[[(c, "b" if k == "Solde" else "")] for c in [k] + [fr(v, 1, True) for v in vals]] for k, vals in lig.items()] + \
       [[[(c, "i")] for c in [f"Variante : solde avec {fr(PLUS, 0)} Md€ de plus sur les impôts fonciers"]
         + [fr(sv[a], 1, True) for a in ANS]]]
calB, calC = B5["calendriers"]["B"]["annuel"], B5["calendriers"]["C"]["annuel"]
ded29 = -IS8["deduction_50_des_2028"]["2029"]
surt = -(A["2032"]["is_fin_surtaxe"] + A["2032"]["is_fin_csb"])
TF25 = json.loads((N8.parent / "foncier/donnees/croissance_tf.json").read_text(encoding="utf-8"))["tfpb_2025"] / 1e9
hausse = 100 * PLUS / (TF25 + A["2032"]["foncier_taxe_sol"])
a_completer = par_qui_commence("À compléter après rapprochement")
apres(a_completer, [
    encadre([
        paragraphe([("Chiffrages disponibles à ce stade — hors texte publié", "b")], taille=9.5, couleur=BLEU, apres=50,
                   garde=True),
        cite("Impôt sur le revenu, impôt sur les sociétés, épargne et fiscalité immobilière : effet sur les recettes "
             "publiques par année d'encaissement, sans aucun effet favorable de comportement. Le nouvel impôt sur le "
             "revenu est construit à recettes constantes : seule la fin de l'exonération de cotisations des heures "
             "supplémentaires rapporte. TVA, cotisations, impôts de production, transmissions et carbone restent à "
             "ajouter."),
    ], fond=GRIS_FOND, trait="8A8A8A"),
    espace(3),
    tableau(rows, [3266] + [857] * 7),
    espace(3),
    encadre([
        cite(f"Le solde est négatif de 2027 à 2031 et atteint {fr(A['2029']['solde'])} Md€ en 2029 : le retour de "
             f"l'impôt sur les sociétés à 25 % pour tous ({fr(-surt)} Md€ par an) et la déduction immédiate "
             f"({fr(-ded29)} Md€ en 2029) coûtent avant que la contribution sur le sol n'atteigne son plein rendement. "
             f"Il s'établit à {fr(A['2032']['solde'], 1, True)} Md€ en 2032 et {fr(A['2040']['solde'], 1, True)} Md€ à "
             f"terme. Étaler la réforme foncière sur dix ans donnerait {fr(calB['2029']['solde'])} Md€ en 2029 et "
             f"{fr(calB['2032']['solde'], 1, True)} Md€ en 2032."),
        cite(f"Variante (dernière ligne) : relever de {fr(PLUS, 0)} Md€ l'ensemble des impôts fonciers, sol et bâti dans "
             f"les mêmes proportions, soit environ {fr(hausse, 0)} % de plus sur {fr(TF25, 1)} Md€ de taxe foncière et "
             f"{fr(A['2032']['foncier_taxe_sol'], 1)} Md€ de contribution nationale, aux mêmes trois paliers. Ordre de "
             f"grandeur, non passé dans le modèle (ni baisse des prix ni déductibilité). Le creux de 2029 est réduit à "
             f"{fr(sv['2029'])} Md€ ; en contrepartie le solde atteint {fr(sv['2032'], 1, True)} Md€ en 2032 et "
             f"{fr(sv['2040'], 1, True)} Md€ à terme, pour un déficit qui ne dure que jusqu'en 2031."),
    ], fond=GRIS_FOND, trait="8A8A8A"),
    espace(4)])

# ================================================================== 4. commentaires en marge (texte inchangé)
commente("La proportion des investissements immédiatement déductible", "autour de 7 milliards d’euros en 2031",
         "Chiffrage actuel (fiche IS, annexe A-Z) : 9,1 Md€ en 2029, puis 6,7 en 2030, 4,6 en 2031 et 0,7 en 2040. Les "
         "« 7 Md€ en 2031 » viennent de l'ancien calendrier (équipements en 2029-2030, logiciels en 2031), remplacé le "
         "18/12 par une déduction dès l'exercice 2028. Correction proposée : « culminerait à environ 9 milliards "
         "d'euros en 2029 ».")
commente("Le taux unique de 25 %.", "après 2031",
         "Avec le calendrier retenu, le coût baisse dès 2030 (pic en 2029). Correction proposée : « après 2029 ». À "
         "noter : depuis le retour à 25 % pour tous (−6,9 Md€ par an), le bloc IS reste déficitaire de 1,9 Md€ par an "
         "à terme ; une nouvelle baisse du taux ne serait pas financée par ce bloc.")
commente("Plusieurs expériences étrangères méritent", "de l’ordre de 5 milliards d’euros",
         "Chiffrage central : +4,2 Md€ en 2032 et +4,4 Md€ à terme (contribution 15,4 ; droits −9,4 en année moyenne "
         "2016-2025 ; déductibilité et report −1,8). On n'obtient 5,5 qu'en calant les droits sur les ventes de 2025, "
         "année basse. Correction proposée : « de l'ordre de 4 milliards d'euros ».")
commente("Nous proposons en second lieu de financer", "et de la plupart des livrets réglementés",
         "Contradiction avec le 2.3, où les livrets font l'objet d'un arbitrage distinct et où 30 % est le scénario "
         "central sans eux (ligne « livrets » du tableau ci-dessous comprise). Le chiffrage suit le 2.3 : à 30 % sans "
         f"les livrets, la réforme laisse {fr(P5['marge_taux_retenu'], 1, True)} Md€ ; avec les livrets, 30 % "
         f"laisserait {fr(P5['variante_avec_livrets']['marge_au_taux_retenu'], 1, True)} Md€ et 28 % "
         f"{fr(P5['variante_avec_livrets']['marge'], 1, True)} Md€.")

# ================================================================== 5. vérification, en fin de document
fin = []
h = doc.add_paragraph("Vérification des chiffres du texte (19 décembre) — hors texte publié", style="Heading2")
body.remove(h._p)
fin.append(h._p)
fin.append(paragraphe("Chaque chiffre du texte a été rapproché des fiches de chiffrage et de l'annexe A-Z. Le texte n'a "
                      "pas été modifié ; les quatre écarts sont signalés par un commentaire en marge.", taille=9.5))
for gras, suite in [
    ("Impôt sur le revenu : aligné.",
     " Recettes remplacées (138,9 Md€ de CSG, 82,1 d'impôt sur le revenu, 7,7 de CRDS), barème de 8 à 50 %, taux "
     "marginaux du tableau, 7 500 contre 6 400 euros, 36 → 31 → 23 % à 40 000 euros, demi-point gagné avec un "
     "sommet à 55 % (22,6 → 22,1 %), 17 Md€ pour les enfants, 6,9 Md€ pour l'emploi à domicile. Réponse à la note "
     "ci-dessus : 228,7 (recettes remplacées) + 10,2 (avantages gardés) − 4,3 (niches hors modèle) = 234,7 Md€ après "
     "abattement pour enfants, 251,8 avant ; le forfait de 500 euros est celui du modèle ; les heures supplémentaires "
     "ne sont comptées qu'une fois (+1,9 Md€ net)."),
    ("Impôt sur les sociétés : aligné, sauf deux dates.",
     " Taux unique de 25 %, déduction immédiate de 50 %, pertes revalorisées, fin du crédit d'impôt recherche et de la "
     "boîte à brevets, taxe au tonnage gardée. Le coût de la déduction culmine en 2029 (9,1 Md€) et non en 2031 "
     "(commentaires). Pour éviter un double compte avec le chiffrage des aides aux entreprises, le crédit d'impôt "
     "recherche n'est compté ici que pour 1,7 Md€ à partir de 2032 ; mécénat, zonages et crédit famille n'y figurent "
     "pas ; le retour d'impôt sur les sociétés lié à la baisse des impôts de production n'est pas compté."),
    ("Épargne : chiffrage refait pour suivre le texte.",
     " Les fiches retenaient 27 % avec les livrets ; elles retiennent maintenant 30 % sans les livrets, conformément "
     "au 2.3 (+0,3 Md€ par an), et 28 % avec les livrets en variante (+1,2 Md€). Le 1.5.a inclut pourtant les livrets "
     "(commentaire). Le recentrage du PEA n'est pas chiffré."),
    ("Fiscalité immobilière : chiffrage refait pour suivre le texte.",
     " Les fiches retenaient 0,5 % et la suppression des droits de mutation ; elles retiennent maintenant 0,25 % et "
     "des droits divisés par deux : 15,4 Md€ de contribution, 9,4 Md€ de droits en moins, 4,2 Md€ nets en 2032 et "
     "non 5 (commentaire). Les droits rendus aux départements (9,4 Md€) sont un transfert à organiser : le solde est "
     "celui de l'ensemble des administrations. La baisse d'assiette des droits de succession et de l'impôt sur la "
     "fortune immobilière n'est pas comptée."),
    ("Comptes : les 11,5 et 14 Md€ de la note ci-dessus sont périmés.",
     f" Ils dataient d'avant le retour à 25 % pour tous (−6,9 Md€ par an) et d'avant le passage à 0,25 %. Solde des "
     f"quatre réformes chiffrées ici : {fr(A['2032']['solde'], 1, True)} Md€ en 2032 (sociétés "
     f"{fr(lig['Impôt sur les sociétés'][4], 1, True)}, immobilier {fr(lig['Fiscalité immobilière'][4], 1, True)}, "
     f"heures supplémentaires {fr(lig['Impôt sur le revenu (heures supplémentaires)'][4], 1, True)}, épargne "
     f"{fr(lig['Épargne'][4], 1, True)}) et {fr(A['2040']['solde'], 1, True)} Md€ à terme, après cinq années de "
     f"déficit (tableau de la section 1.8)."),
    ("Notes de bas de page : dix-sept références retrouvées, trois à corriger.",
     " Note 8 : le passage sur l'autofinancement du PFU est p. 216 du rapport de France Stratégie, et non p. 218. "
     "Note 13 : l'enquête OpinionWay sur le désir d'enfant pour l'Unaf a été publiée le 11 janvier 2024, et non en "
     "janvier 2026. Note 6 : référence à préciser (rapport n° 494, 2025-2026, de Laurence Muller-Bronn, Sénat, "
     "1er avril 2026). Non retrouvées à la source : l'article du Monde de la note 1 (accès payant ; ailleurs la "
     "formule est citée sans « fiscale »), l'étude de l'OCDE de 1997 de la note 2, les chapitres 1 et 6 de la "
     "note 7, la page de l'administration fiscale australienne de la note 10. Deux phrases du corps du texte vont "
     "un peu plus loin que leur source : « notamment en habitat collectif » (note 19 : l'étude compte des logements "
     "par surface, pas des types d'immeuble) et l'effet « de court terme, sans pouvoir établir sa persistance » "
     "(note 14 : le résumé de Bérard et Trannoy dit qu'aucun effet de moyen terme n'est observé). Auteurs à ajouter : "
     "Anita Nyberg (note 2) ; Gaessler, Hall et Harhoff (note 5)."),
    ("Non vérifié dans les chiffrages.",
     " Les taux de 2026 de la contribution exceptionnelle (« près de 36 % ») et le texte définitif de la loi de "
     "finances pour 2027 ; la CRDS (7,7 Md€) est une estimation des auteurs."),
]:
    fin.append(paragraphe([(gras, "b"), (suite, "")], style="Compact", taille=9.5, puce=True, apres=40))
dernier = par_qui_commence("Comptes.")
apres(dernier, fin)

# ================================================================== 6. note de lecture en tête
tete = [
    encadre([
        paragraphe([("Note de lecture — hors texte publié", "b")], taille=9.5, couleur=BLEU, apres=50, garde=True),
        cite("Cette troisième partie suit le plan de Corentin du 14 décembre : mêmes blocs (travail et protection "
             "sociale, entreprises, capital, externalités), même titre pour la section 1 et pour la transition. Trois "
             "déplacements : les éléments à trancher forment la section 2, la transition devenant la section 3 ; le "
             "capital est partagé entre épargne et transmissions (1.5) et immobilier (1.6) ; une section 1.8 réunit les "
             "comptes. Les sections qui restent à écrire s'ouvrent sur un rappel du plan."),
        cite("Quatre commentaires en marge signalent des chiffres du texte qui ne correspondent pas encore aux "
             "chiffrages ; le détail est en fin de document."),
    ]),
    espace(6),
]
h1 = par_qui_commence("Troisième partie")
premier = tete[0]
h1._p.addprevious(premier)
apres(premier, tete[1:])

doc.core_properties.author = "Colin Baget et Corentin Deredec"
# Ordre des éléments de tblPr imposé par le schéma Word (les fonctions ci-dessus les ajoutent dans le désordre).
_ORDRE = ["tblStyle", "tblpPr", "tblOverlap", "bidiVisual", "tblStyleRowBandSize", "tblStyleColBandSize", "tblW", "jc",
          "tblCellSpacing", "tblInd", "tblBorders", "shd", "tblLayout", "tblCellMar", "tblLook", "tblCaption",
          "tblDescription"]
for _pr in body.iter(qn("w:tblPr")):
    _enf = sorted(list(_pr), key=lambda e: _ORDRE.index(e.tag.split("}")[1]) if e.tag.split("}")[1] in _ORDRE else 99)
    for _e in _enf:
        _pr.remove(_e)
    for _e in _enf:
        _pr.append(_e)

doc.save(ICI / "Partie-III-Sorbon.docx")
print("écrit :", ICI / "Partie-III-Sorbon.docx")
