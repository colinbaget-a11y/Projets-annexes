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

def garde(p):
    rel = p.relative_to(RAC).parts
    if any(x in EXCLUS_DOSSIERS or x.startswith("version-") for x in rel):
        return False
    if p.suffix in EXCLUS_SUFFIXES or p.name.startswith("POUR_CORENTIN") or p.name == ".DS_Store":
        return False
    return p.is_file() and not p.is_symlink()

n = 0
with zipfile.ZipFile(DEST, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for i in INCLUS:
        b = RAC / i
        for p in ([b] if b.is_file() else sorted(b.rglob("*"))):
            if garde(p):
                z.write(p, p.relative_to(RAC).as_posix())
                n += 1
print(n, "fichiers,", round(DEST.stat().st_size / 1e6, 1), "Mo")
