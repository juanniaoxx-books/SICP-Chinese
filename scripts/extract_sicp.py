#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 SICP PDF 抽取第 1–5 章英文正文（含 <!-- pNN --> 页标）与图题清单。

PyMuPDF 的 ToUnicode CMap 把 Libre Libertine 的小型大写字母/连字映射到私用区
(PUA) 码位；这里用一张人工核对过的表把它们还原，避免译文里出现“方框字”。
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "sicp.pdf"
OUT = ROOT / "work" / "src"

# chapter -> (PDF first page, PDF last page) 1-based, from the PDF outline
RANGES = {
    1: (29, 134),
    2: (135, 321),
    3: (322, 514),
    4: (515, 693),
    5: (694, 861),
}

PUA = {
    0xE039: "ft", 0xE03A: "ck", 0xE03B: "ch", 0xE03C: "tt",
    0xE048: "Q", 0xE049: "Th", 0xE050: "&",
    0xE051: "a", 0xE052: "b", 0xE053: "c", 0xE054: "d", 0xE055: "e",
    0xE056: "v", 0xE057: "g", 0xE058: "h", 0xE059: "i", 0xE05A: "j",
    0xE05B: "k", 0xE05C: "l", 0xE05D: "m", 0xE05E: "n", 0xE05F: "o",
    0xE060: "p", 0xE062: "r", 0xE063: "s", 0xE064: "t", 0xE065: "u",
    0xE066: "v", 0xE067: "w", 0xE068: "x", 0xE069: "y",
    0xE06D: "-", 0xE0E0: "f",
    0xE118: "0", 0xE119: "1", 0xE11A: "2", 0xE11B: "3", 0xE11C: "4",
    0xE11D: "5", 0xE11E: "6", 0xE11F: "7", 0xE120: "8", 0xE121: "9",
    # 拼图记号 / 数学括号（近似还原，译者在 LaTeX 中重排）
    0xF8EB: "⎛", 0xF8EC: "⎜", 0xF8ED: "⎝",
    0xF8F6: "⎞", 0xF8F7: "⎟", 0xF8F8: "⎠",
    0xF8F1: "⎡", 0xF8F2: "⎢", 0xF8F3: "⎣", 0xF8F4: "⎤",
}

LIGATURES = {
    "\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl", "\ufb03": "ffi",
    "\ufb04": "ffl", "\ufb05": "st", "\ufb06": "st",
    "\u2019": "'", "\u201c": '"', "\u201d": '"', "\u2018": "'",
}


def fix_text(text: str) -> str:
    text = "".join(PUA.get(ord(c), c) for c in text)
    for k, v in LIGATURES.items():
        text = text.replace(k, v)
    # 断词连字符合并
    text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)
    return text


def clean_page(page) -> str:
    # 用 rawdict 的字形 bbox 重建空格：小型大写字体的 PDF 抽取会丢空格
    dd = page.get_text("rawdict")
    lines = []
    for b in dd["blocks"]:
        for l in b.get("lines", []):
            out = []
            prev = None
            for sp in l["spans"]:
                for c in sp["chars"]:
                    if prev is not None and c["bbox"][0] - prev["bbox"][2] > 1.8:
                        out.append(" ")
                    out.append(c["c"])
                    prev = c
            lines.append("".join(out).rstrip())
    while lines and not lines[-1].strip():
        lines.pop()
    # 底部页码（SICP 正文页 1–5 数字页码；少数页面无页码）
    while lines and re.fullmatch(r"[0-9]{1,4}", lines[-1].strip()):
        lines.pop()
    while lines and not lines[0].strip():
        lines.pop(0)
    return fix_text("\n".join(lines)).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapters", default="1,2,3,4,5")
    args = ap.parse_args()
    doc = pymupdf.open(PDF)
    OUT.mkdir(parents=True, exist_ok=True)
    for ch in [int(x) for x in args.chapters.split(",")]:
        a, b = RANGES[ch]
        chunks = []
        figs = []
        for pno in range(a, b + 1):
            page = doc[pno - 1]
            cleaned = clean_page(page)
            chunks.append("\n<!-- p%d -->\n\n%s\n" % (pno, cleaned))
            for line in cleaned.splitlines():
                m = re.match(r"^\s*Figure\s+(\d+)\.(\d+)\s*:\s*(.*)$", line)
                if m and int(m.group(1)) == ch:
                    figs.append({"no": "%s.%s" % (m.group(1), m.group(2)),
                                 "caption": m.group(3).strip(), "page": pno})
        body = "\n".join(chunks)
        (OUT / ("ch%02d.en.txt" % ch)).write_text(body, encoding="utf-8")
        (OUT / ("ch%02d.figures.json" % ch)).write_text(
            json.dumps(figs, ensure_ascii=False, indent=1), encoding="utf-8")
        print("ch%d p%d-p%d chars=%d figs=%d" % (ch, a, b, len(body), len(figs)))


if __name__ == "__main__":
    main()
