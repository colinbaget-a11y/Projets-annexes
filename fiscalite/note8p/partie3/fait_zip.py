"""Zip des programmes de calcul pour Corentin : sous-ensemble de fiscalite/, arborescence conservée.

Usage : python3 note8p/partie3/fait_zip.py <chemin du zip>
"""
import sys, zipfile
from pathlib import Path

RAC = Path(__file__).resolve().parents[3]          # racine du dépôt (fiscalite/ est dessous)
DEST = Path(sys.argv[1])
INCLUS = ["fiscalite/CLAUDE.md", "fiscalite/LISEZ-MOI-programmes.md", "fiscalite/note8p", "fiscalite/foncier",
          "fiscalite/is", "fiscalite/ir_csg", "fiscalite/pfu", "fiscalite/donnees", "fiscalite/lvt/donnees"] + sys.argv[2:]
EXCLUS_DOSSIERS = {"__pycache__", "audit", "plan_p3", "envoi_corentin"}
EXCLUS_SUFFIXES = {".aux", ".log", ".out", ".toc", ".pyc", ".zip"}

# Seuls documents joints : le Word de la partie III et sa source, les fiches et l'annexe A-Z. Les anciennes notes
# (PDF, Word) et leurs figures ne partent pas : elles sont périmées et alourdissent l'envoi. Le dossier
# note8p/figures part vide, parce que les programmes de calcul y réécrivent leurs figures.
DOCS_GARDES = {"Partie-III-Sorbon.docx", "Partie-III-Sorbon-texte-Colin.docx", "fiches_chiffrage_vdef.pdf",
               "annexe_chiffrages_A_Z.pdf"}


def garde(p):
    rel = p.relative_to(RAC).parts
    if p.suffix in (".pdf", ".docx") and p.name not in DOCS_GARDES and "fiche" not in rel and "fiches" not in rel:
        return False
    if rel[:3] == ("fiscalite", "note8p", "figures") or p.name in ("fiches.pdf", "recap.pdf"):
        return False
    if any(x in EXCLUS_DOSSIERS or x.startswith("version-") for x in rel):
        return False
    if p.suffix in EXCLUS_SUFFIXES or p.name.startswith("POUR_CORENTIN") or p.name == ".DS_Store":
        return False
    return p.is_file() and not p.is_symlink()

n = 0
with zipfile.ZipFile(DEST, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for i in INCLUS:
        b = RAC / i
        for p in ([b] if b.is_file() else [b] + sorted(b.rglob("*"))):
            if p.is_dir() and p.relative_to(RAC).parts[:3] == ("fiscalite", "note8p", "figures"):
                z.writestr(p.relative_to(RAC).as_posix() + "/", "")          # dossier vide, pour que les programmes y écrivent
            if garde(p):
                z.write(p, p.relative_to(RAC).as_posix())
                n += 1
print(n, "fichiers,", round(DEST.stat().st_size / 1e6, 1), "Mo")
