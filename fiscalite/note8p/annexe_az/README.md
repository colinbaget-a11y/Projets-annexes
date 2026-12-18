# Annexe « les chiffrages de A à Z »

Annexe longue, lisible sans les programmes (et par un assistant d'IA) : pour chaque réforme, données [D],
hypothèses [H], choix [C], calculs [K] et résultats année par année.

- `build_annexe.py` : génère `annexe_chiffrages_A_Z.md` à partir des sorties (`sorties/*.json`, `ir_simple/sorties/`,
  CSV des Voies et moyens). Tous les tableaux et la plupart des nombres du texte sont lus dans ces sorties.
- `controle.py` : refait les calculs clés du texte et vérifie leur présence dans le Markdown.
- `entete.tex` : préambule LaTeX pour pandoc.

Depuis `fiscalite/` :

    python3 note8p/annexe_az/build_annexe.py
    python3 note8p/annexe_az/controle.py
    cd note8p/annexe_az && pandoc annexe_chiffrages_A_Z.md -o annexe_chiffrages_A_Z.pdf --pdf-engine=pdflatex \
        --toc -H entete.tex -V lang=fr -V geometry:margin=2.2cm -V colorlinks=true -V linkcolor=black

lualatex échoue dans l'environnement (police Latin Modern non chargée) : utiliser pdflatex.
