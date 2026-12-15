#!/usr/bin/env python3
"""把 work/chNN_terms.tsv 并入 data/glossary.tsv。"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
g = ROOT / "data/glossary.tsv"
rows = {}
if g.exists():
    for line in g.read_text(encoding="utf-8").splitlines()[1:]:
        c = line.split("\t")
        if len(c) >= 4:
            rows[c[0].lower()] = c[:4]
n = 0
for f in sorted((ROOT / "work").glob("ch*_terms.tsv")):
    ch = f.name[2:4].lstrip("0")
    for line in f.read_text(encoding="utf-8").splitlines():
        c = line.split("\t")
        if len(c) < 2 or not c[0].strip():
            continue
        en = c[0].strip()
        if en.lower() in rows:
            continue
        zh = c[1].strip()
        note = c[2].strip() if len(c) > 2 else ""
        rows[en.lower()] = [en, zh, note, ch]
        n += 1
out = ["en\tzh\tnote\tchapter"]
for k in sorted(rows):
    out.append("\t".join(rows[k]))
g.write_text("\n".join(out) + "\n", encoding="utf-8")
print("merged", n, "total", len(rows) - 0)
