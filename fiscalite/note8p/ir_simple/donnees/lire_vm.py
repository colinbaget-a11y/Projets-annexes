import re, sys, csv
L = open(sys.argv[1], encoding="utf-8", errors="ignore").read().split("\n")
hdr = re.compile(r"^\s{4,}(\d{6}) – (.*)$")
num = r"(-?\d[\d ]*|nc|-|ε)"
vline = re.compile(r"^\s+" + num + r"\s{3,}" + num + r"\s{3,}" + num + r"\s{3,}Fin d.incidence")
rows = {}
idx = [i for i, l in enumerate(L) if hdr.match(l)]
for a, i in enumerate(idx):
    end = idx[a + 1] if a + 1 < len(idx) else min(i + 40, len(L))
    end = min(end, i + 40)
    code, titre = hdr.match(L[i]).groups()
    k = i + 1
    while k < end and re.match(r"^\s{15,}\S", L[k]) and not re.search(r"Impact|Réalisation|\d{4}\s+\d{4}", L[k]):
        titre += " " + L[k].strip(); k += 1
    vals = fiab = ben = None
    for k2 in range(i, end):
        m = vline.match(L[k2])
        if m and vals is None: vals = [g.replace(" ", "") for g in m.groups()]
        if L[k2].startswith("Fiabilité"): fiab = re.sub(r"\s+", " ", L[k2][len("Fiabilité du réalisé"):]).strip()
        if L[k2].startswith("Bénéficiaires"): ben = re.sub(r"\s+", " ", L[k2][len("Bénéficiaires"):]).strip()
    if vals and code not in rows:
        rows[code] = [code, titre.strip()] + vals + [fiab or "", ben or ""]
w = csv.writer(open(sys.argv[2], "w", newline="", encoding="utf-8"))
w.writerow(["code", "titre", "r2025", "p2026", "p2027", "fiabilite", "beneficiaires"])
for r in rows.values(): w.writerow(r)
print(len(rows))
