#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按页把 work/src/chNN.en.txt 切成若干分片。

用法: python scripts/split_by_pages.py --chapter 1 --spec "A:37-45,B:46-54,C:55-65"
"""
import argparse, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapter", type=int, required=True)
    ap.add_argument("--spec", required=True)
    args = ap.parse_args()
    src = (ROOT / "work" / "src" / ("ch%02d.en.txt" % args.chapter)).read_text(encoding="utf-8")
    # 按 <!-- pN --> 分页
    parts = re.split(r"(?=<!-- p\d+ -->)", src)
    pages = {}
    for p in parts:
        m = re.match(r"<!-- p(\d+) -->", p)
        if m:
            pages[int(m.group(1))] = p
    outdir = ROOT / "work" / ("ch%02d" % args.chapter)
    outdir.mkdir(parents=True, exist_ok=True)
    for item in args.spec.split(","):
        name, rng = item.split(":")
        a, b = rng.split("-")
        a, b = int(a), int(b)
        body = "".join(pages[i] for i in range(a, b + 1) if i in pages)
        fn = outdir / ("part%s.en.txt" % name)
        fn.write_text(body, encoding="utf-8")
        print(fn.name, "p%d-p%d" % (a, b), len(body), "chars", len(body.split()), "words")


if __name__ == "__main__":
    main()
