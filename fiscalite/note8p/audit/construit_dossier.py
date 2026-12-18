"""Assemble le dossier d'audit (audit/dossier_audit/ et dossier_audit.zip) à partir des fichiers à jour.

Lancer depuis `fiscalite/` : python3 note8p/audit/construit_dossier.py
Le texte de LISEZMOI.md est dans audit/LISEZMOI_audit.md ; tout le reste est copié ou exporté.
"""
import csv
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

ICI = Path(__file__).resolve().parent
NOTE, FISC = ICI.parent, ICI.parent.parent
OUT = ICI / "dossier_audit"
if OUT.exists():
    shutil.rmtree(OUT)

COPIES = {
    "1_documents": ["fiches/fiches.pdf", "note.pdf", "annexe_technique.pdf", "note.docx"],
    "2_calculs_a_la_main": ["fiches/fiche_total.tex", "fiches/fiche_ir.tex", "fiches/fiche_foncier.tex",
                            "fiches/fiche_is.tex", "fiches/fiche_pfu.tex"],
    "3_resultats": ["parametres.json", "sorties/bouclage4.json", "sorties/bouclage4.txt",
                    "ir_simple/sorties/ir_lisse_final.json", "ir_simple/sorties/note_report.json",
                    "ir_simple/sorties/niches.csv", "sorties/foncier6.json", "sorties/foncier6.md",
                    "sorties/foncier4.json", "sorties/is5.json", "sorties/is5.md", "sorties/pal.json",
                    "sorties/pfu_options.json", "sorties/tableaux_v7.json"],
    "4_programmes": ["audit/refaire_bareme.py", "fiches/verif_fiches.py", "calculs/bouclage4.py",
                     "ir_simple/ir_simple.py", "ir_simple/ir_lisse.py", "ir_simple/ir_lisse_final.py",
                     "ir_simple/note_report.py", "calculs/foncier_calculs.py", "calculs/foncier3_calculs.py",
                     "calculs/foncier4_calculs.py", "calculs/foncier6_calendriers.py", "calculs/is3_reforme.py",
                     "calculs/is4_reforme.py", "calculs/is5_variantes.py", "calculs/pal_pertes.py",
                     "calculs/pfu_options.py", "calculs/tableaux_v7.py"],
    "5_donnees": ["../donnees/ircom_national_revenus2024.csv", "../donnees/ir_2042_cases_revenus2024.csv",
                  "ir_simple/donnees/vm_plf2027_tome2.csv"],
    "6_contexte": ["POUR_CORENTIN.md", "audit/part_imposable_sources.md", "audit/recherche_australie.md",
                   "audit/recherche_bade_wurtemberg.md"],
}
for dossier, fichiers in COPIES.items():
    (OUT / dossier).mkdir(parents=True)
    for f in fichiers:
        shutil.copy(NOTE / f, OUT / dossier / Path(f).name)
src = FISC / "foncier" / "donnees" / "terrains_secteurs_2025.csv"
for cand in (src, NOTE / "donnees" / "terrains_secteurs_2025.csv", ICI / "terrains_secteurs_2025.csv"):
    if cand.exists():
        shutil.copy(cand, OUT / "5_donnees" / cand.name)
        break
shutil.copy(ICI / "LISEZMOI_audit.md", OUT / "LISEZMOI.md")

# distribution des revenus et taux d'aujourd'hui, exportés du modèle pour que le barème se refasse sans lui
sys.path.insert(0, str(NOTE / "ir_simple"))
import ir_simple as m      # noqa: E402
import ir_lisse as L       # noqa: E402

pop = L.population()
with open(OUT / "5_donnees" / "distribution_revenus.csv", "w", newline="", encoding="utf-8") as fh:
    wr = csv.writer(fh)
    wr.writerow(["poids", "couple", "enfants", "y1", "y2"])
    for w, c, k, a, b in zip(pop["w"], pop["cp"], pop["f"].k.values, pop["y1"], pop["y2"]):
        wr.writerow([f"{w:.3f}", int(c), f"{k:g}", f"{a:.2f}", f"{b * c:.2f}"])
z = np.linspace(500, 250000, 2000)
e = 50.0
old_m = np.array([(m.cas_old((zz + e) / m.Z_W)[0] - m.cas_old(zz / m.Z_W)[0]) / e for zz in z])
with open(OUT / "5_donnees" / "taux_marginal_actuel.csv", "w", newline="", encoding="utf-8") as fh:
    wr = csv.writer(fh)
    wr.writerow(["y_revenu_apres_cotisations_moins_500", "taux_marginal_reel_actuel"])
    for yy, t in zip(z - m.FORFAIT, old_m):
        wr.writerow([f"{yy:.2f}", f"{t:.5f}"])

# sorties des deux programmes de contrôle
for nom, cmd, cwd in (("verif_fiches_sortie.txt", [sys.executable, str(NOTE / "fiches/verif_fiches.py")], FISC),
                      ("refaire_bareme_sortie.txt", [sys.executable, "4_programmes/refaire_bareme.py"], OUT)):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-2000:]
    (OUT / "3_resultats" / nom).write_text(r.stdout, encoding="utf-8")
    print(nom, ":", r.stdout.strip().splitlines()[-1])

zipf = ICI / "dossier_audit.zip"
if zipf.exists():
    zipf.unlink()
shutil.make_archive(str(ICI / "dossier_audit"), "zip", root_dir=ICI, base_dir="dossier_audit")
print("dossier_audit.zip :", f"{zipf.stat().st_size / 1e6:.1f} Mo ;", sum(1 for p in OUT.rglob('*') if p.is_file()), "fichiers")
