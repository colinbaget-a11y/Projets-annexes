"""Convertit note8p/note.tex en note8p/note.docx (pandoc), en dépliant les commandes de figure de preambule8p.tex.

Lancer depuis fiscalite/note8p : python3 tex2docx8p.py
"""
import re
import subprocess
from pathlib import Path

D = Path(__file__).resolve().parent
src = (D / "note.tex").read_text(encoding="utf-8")
corps = src[src.index("\\begin{document}") + len("\\begin{document}"):src.index("\\end{document}")]


def source(f):
    txt = (D / "figures" / f"{f}_source.tex").read_text(encoding="utf-8").replace("\\par", " ")
    return " ".join(txt.split())


def fig(f, titre, lab):
    return (f"\n\n\\begin{{figure}}\n\\includegraphics{{figures/{f}.png}}\n\\caption{{{titre}}}\\label{{{lab}}}\n"
            f"\\end{{figure}}\n\n{{\\small {source(f)}}}\n\n")


corps = re.sub(r"\\input\{tableaux/([^}]*)\}", lambda m: (Path(__file__).parent / "tableaux" / (m.group(1) + ".tex")).read_text(encoding="utf-8").replace("tabularx}{\\linewidth}", "tabular}").replace("end{tabularx}", "end{tabular}").replace("{@{}X", "{@{}l"), corps)
corps = re.sub(r"\\deuxgraphiques\{([^}]*)\}\{([^}]*)\}\{([^}]*)\}%?\s*\{([^}]*)\}\{([^}]*)\}\{([^}]*)\}",
               lambda m: fig(m.group(1), m.group(2), m.group(3)) + fig(m.group(4), m.group(5), m.group(6)), corps,
               flags=re.S)
corps = re.sub(r"\\graphique\{([^}]*)\}\{([^}]*)\}\{([^}]*)\}",
               lambda m: fig(m.group(1), m.group(2), m.group(3)), corps, flags=re.S)
# figure 1 + tableau du barème : on garde l'image puis le tableau
corps = re.sub(r"\\begin\{minipage\}\[t\]\{[^}]*\}", "", corps)
corps = corps.replace("\\end{minipage}", "").replace("\\hfill", "")
corps = re.sub(r"\\includegraphics\[width=\\linewidth\]\{figures/([^}]*)\.pdf\}", r"\\includegraphics{figures/\1.png}", corps)
corps = re.sub(r"\\input\{figures/([^}]*)_source\.tex\}", lambda m: source(m.group(1)), corps)
corps = corps.replace("\\captionsetup{type=table}", "")
corps = re.sub(r"\\graphiqueetroit\{([^}]*)\}\{([^}]*)\}\{([^}]*)\}\{[^}]*\}",
               lambda m: fig(m.group(1), m.group(2), m.group(3)), corps, flags=re.S)
corps = re.sub(r"\\multicolumn\{(\d+)\}\{@\{\}([lcr])\}", r"\\multicolumn{\1}{\2}", corps)   # pandoc ne lit pas @{} ici
# numéros des figures et des tableaux, dans l'ordre d'apparition une fois tout déplié
nums, nf, nt = {}, 0, 0
for m in re.finditer(r"\\label\{((fig|tab):[^}]*)\}", corps):
    if m.group(2) == "fig":
        nf += 1
        nums[m.group(1)] = str(nf)
    else:
        nt += 1
        nums[m.group(1)] = str(nt)
manquants = sorted({m.group(1) for m in re.finditer(r"\\ref\{([^}]*)\}", corps)} - set(nums))
assert not manquants, f"renvois sans étiquette : {manquants}"
corps = re.sub(r"\\ref\{([^}]*)\}", lambda m: nums[m.group(1)], corps)
corps = re.sub(r"\\chiffre\{([^}]*)\}\{([^}]*)\}", r"\\textbf{\1} (\2) ; ", corps)
corps = re.sub(r"\\begin\{enbref\}|\\end\{enbref\}|\\par\\vspace\{5pt\}", "\n\n", corps)
corps = re.sub(r"\\begin\{tcolorbox\}\[[^\]]*\]|\\end\{tcolorbox\}", "", corps)
corps = corps.replace("\\color{white}", "")
# en-tête
t = "Taxer mieux plutôt que davantage"
st = "Impôt sur le revenu, fiscalité foncière, impôt sur les sociétés et prélèvement forfaitaire unique. Document de travail du 18 décembre 2026, montants en Md€ de 2025."
debut = corps.index("{\\bfseries\\color{bleu}L'ESSENTIEL}") if "L'ESSENTIEL" in corps else corps.index("\\section{")
corps = f"\\section*{{{t}}}\n\n\\emph{{{st}}}\n\n" + corps[debut:]
for c in ("\\color{gris}", "\\raggedright", "\\scriptsize", "\\small", "\\vspace{1pt}", "\\vspace{2pt}", "\\vspace{3pt}",
          "\\vspace{4pt}", "\\setlength{\\tabcolsep}{3.2pt}"):
    corps = corps.replace(c, "")
corps = re.sub(r"\\setlength\{\\tabcolsep\}\{[^}]*\}", "", corps)
corps = corps.replace("\\textsuperscript{er}", "er")
# signes simples en texte plutôt qu'en formule : une formule Word peut ne pas s'afficher dans une cellule de tableau
for a_, b_ in (("$-$", "−"), ("$\\times$", "×"), ("$\\approx$", "≈")):
    corps = corps.replace(a_, b_)
doc = "\\documentclass{article}\n\\usepackage{booktabs}\n\\begin{document}\n" + corps + "\n\\end{document}\n"
tmp = D / "note_docx_tmp.tex"
tmp.write_text(doc, encoding="utf-8")
subprocess.run(["pandoc", str(tmp.name), "-f", "latex", "-t", "docx", "-o", "note.docx", "--resource-path", "."],
               cwd=D, check=True)
tmp.unlink()
print("note.docx écrit")

# largeur des colonnes : pandoc les fait toutes égales, ce qui casse les libellés ; on élargit la première
from docx import Document                      # noqa: E402
from docx.oxml import OxmlElement              # noqa: E402
from docx.oxml.ns import qn                    # noqa: E402

d = Document(str(D / "note.docx"))
TOT = 9070                                     # largeur utile en vingtièmes de point (16 cm)
for tb in d.tables:
    n = len(tb.columns)
    if n < 2:
        continue
    prem = max(2550, TOT - (1250 if n <= 5 else 1050 if n <= 6 else 820) * (n - 1)) if n > 4 else TOT // 2
    larg = [prem] + [(TOT - prem) // (n - 1)] * (n - 1)
    pr = tb._tbl.tblPr
    for nom in ("w:tblW", "w:tblLayout"):
        for e in pr.findall(qn(nom)):
            pr.remove(e)
    w = OxmlElement("w:tblW"); w.set(qn("w:w"), str(TOT)); w.set(qn("w:type"), "dxa"); pr.append(w)
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); pr.append(lay)
    for j, g in enumerate(tb._tbl.tblGrid.findall(qn("w:gridCol"))):
        g.set(qn("w:w"), str(larg[min(j, n - 1)]))
    for tr in tb._tbl.findall(qn("w:tr")):
        j = 0
        for tc in tr.findall(qn("w:tc")):
            tcpr = tc.get_or_add_tcPr()
            span = tcpr.find(qn("w:gridSpan"))
            k = int(span.get(qn("w:val"))) if span is not None else 1
            for e in tcpr.findall(qn("w:tcW")):
                tcpr.remove(e)
            e = OxmlElement("w:tcW"); e.set(qn("w:w"), str(sum(larg[j:j + k]))); e.set(qn("w:type"), "dxa"); tcpr.append(e)
            j += k
d.save(str(D / "note.docx"))
print("largeurs de colonnes ajustées")
