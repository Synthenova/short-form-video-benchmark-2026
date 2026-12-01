#!/usr/bin/env python3
"""Reproduce platform and niche summary tables from data/observations.csv."""
import csv
import statistics
from collections import defaultdict
from pathlib import Path

def quantile(sorted_vals, q):
    if not sorted_vals:
        return 0.0
    pos = (len(sorted_vals) - 1) * q
    lo = int(pos)
    hi = min(lo + 1, len(sorted_vals) - 1)
    frac = pos - lo
    return sorted_vals[lo] * (1 - frac) + sorted_vals[hi] * frac

def main():
    csv_path = Path(__file__).resolve().parent.parent / "data" / "observations.csv"
    groups = defaultdict(list)
    with csv_path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            groups[(row["platform"], row["niche"])].append(row)

    print(f"{'Platform':12s} {'Niche':24s} {'n':>4s} {'Median Views':>14s} {'p90 Views':>14s} {'Median LTV%':>12s}")
    print("-" * 86)
    for (plat, niche) in sorted(groups):
        rows = groups[(plat, niche)]
        views = sorted(float(r["views"]) for r in rows if r.get("views"))
        ltvs = sorted(float(r["like_to_view_pct"]) for r in rows if r.get("like_to_view_pct"))
        print(
            f"{plat:12s} {niche:24s} {len(rows):4d} "
            f"{quantile(views, 0.5):14,.0f} {quantile(views, 0.9):14,.0f} "
            f"{quantile(ltvs, 0.5):11.2f}%"
        )

if __name__ == "__main__":
    main()
