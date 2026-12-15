#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""裁切 SICP 插图：按 “Figure N.M: ...” 图题，取其上方紧邻的绘图/小字号文字簇。"""
from __future__ import annotations

import argparse
import collections
import json
import re
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "sicp.pdf"
RANGES = {1: (29, 134), 2: (135, 321), 3: (322, 514), 4: (515, 693), 5: (694, 861)}
CAP_RE = re.compile(r"^\s*Figure\s+(\d+)\.(\d+)\s*:")


def block_text(b):
    if b.get("type", 0) != 0:
        return ""
    return " ".join(s["text"] for l in b.get("lines", []) for s in l["spans"]).strip()


def block_size(b):
    c = collections.Counter()
    for l in b.get("lines", []):
        for s in l["spans"]:
            c[round(s["size"] * 2) / 2] += len(s["text"])
    return c.most_common(1)[0][0] if c else 0


def items_on_page(page, skip_rects):
    items = []
    # text blocks smaller than body size (labels, code, captions excluded separately)
    d = page.get_text("dict")
    for b in d["blocks"]:
        if b.get("type", 0) != 0:
            continue
        t = block_text(b)
        if not t.strip():
            continue
        if CAP_RE.match(t):
            continue
        if block_size(b) < 10.0:
            items.append(("text", pymupdf.Rect(b["bbox"]), t[:40]))
    # vector drawings
    for dr in page.get_drawings():
        r = dr["rect"]
        if r.is_empty or r.width <= 0 or r.height <= 0:
            continue
        # 忽略整页背景框或极细的页边线
        if r.width > page.rect.width * 0.85 and r.height < 3:
            continue
        items.append(("draw", r, ""))
    # raster images
    for img in page.get_images(full=True):
        for r in page.get_image_rects(img[0]):
            items.append(("img", r, ""))
    # 去掉明显在正文区之外且宽大的（页眉页脚/水印）
    return items


def cluster(items, gap=14):
    if not items:
        return []
    arr = sorted(items, key=lambda x: (x[1].y0, x[1].x0))
    groups = []
    cur = [arr[0]]
    cur_rect = pymupdf.Rect(arr[0][1])
    for it in arr[1:]:
        r = it[1]
        if r.y0 <= cur_rect.y1 + gap and r.y1 >= cur_rect.y0 - gap:
            cur.append(it)
            cur_rect |= r
        else:
            groups.append((cur, cur_rect))
            cur = [it]
            cur_rect = pymupdf.Rect(r)
    groups.append((cur, cur_rect))
    return groups


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapter", type=int, required=True)
    ap.add_argument("--only", default="")
    ap.add_argument("--debug", action="store_true")
    args = ap.parse_args()
    doc = pymupdf.open(PDF)
    a, b = RANGES[args.chapter]
    outdir = ROOT / "images" / ("ch%02d" % args.chapter)
    outdir.mkdir(parents=True, exist_ok=True)
    cats = {}
    for pno in range(a, b + 1):
        page = doc[pno - 1]
        blocks = page.get_text("dict")["blocks"]
        caps = []
        for bl in blocks:
            if bl.get("type", 0) != 0:
                continue
            t = block_text(bl)
            if CAP_RE.match(t):
                m = CAP_RE.match(t)
                if int(m.group(1)) == args.chapter:
                    caps.append((bl, m.group(0).strip()))
        if not caps:
            continue
        items = items_on_page(page, None)
        groups = cluster(items)
        for bl, label in caps:
            cb = pymupdf.Rect(bl["bbox"])
            num = re.search(r"(\d+)\.(\d+)", label).group(0)
            if args.only and num not in args.only.split(","):
                continue
            # cluster 的底边在图题上方 (允许重叠 5pt)，取最近的
            cands = []
            for g, gr in groups:
                if gr.y1 <= cb.y0 + 5 and gr.y1 >= cb.y0 - 80 and gr.width > 20 and gr.height > 10:
                    cands.append((g, gr))
            if not cands:
                print("未裁", num, "p", pno, "no cluster near caption")
                continue
            g, gr = max(cands, key=lambda x: x[1].y1)
            clip = pymupdf.Rect(gr.x0 - 3, gr.y0 - 3, gr.x1 + 3, gr.y1 + 3)
            if clip.x0 < 0: clip.x0 = 0
            if clip.y0 < 0: clip.y0 = 0
            pix = page.get_pixmap(dpi=200, clip=clip)
            fn = outdir / ("fig-%s.png" % num.replace(".", "-"))
            pix.save(str(fn))
            cats[num] = (pno, [round(x, 1) for x in clip], pix.width, pix.height)
            print("图", num, "p%d" % pno, "->", fn.name, "%dx%d" % (pix.width, pix.height))
    print("完成", len(cats))


if __name__ == "__main__":
    main()
