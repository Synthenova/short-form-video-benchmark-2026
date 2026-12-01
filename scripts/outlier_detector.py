#!/usr/bin/env python3
"""Flag p90 view outliers with above-median like-to-view ratios per platform & niche."""
import csv
from collections import defaultdict
from pathlib import Path

def quantile(sorted_vals, q):
    pos = (len(sorted_vals) - 1) * q
    lo = int(pos)
    hi = min(lo + 1, len(sorted_vals) - 1)
    return sorted_vals[lo] * (1 - (pos - lo)) + sorted_vals[hi] * (pos - lo)

def main():
    csv_path = Path(__file__).resolve().parent.parent / "data" / "observations.csv"
    rows = list(csv.DictReader(csv_path.open(newline="", encoding="utf-8")))
    buckets = defaultdict(list)
    for r in rows:
        buckets[(r["platform"], r["niche"])].append(r)

    stats = {}
    for key, grp in buckets.items():
        v = sorted(float(r["views"]) for r in grp if r.get("views"))
        ltv = sorted(float(r["like_to_view_pct"]) for r in grp if r.get("like_to_view_pct"))
        stats[key] = (quantile(v, 0.5), quantile(v, 0.9), quantile(ltv, 0.5))

    outliers = []
    for r in rows:
        p50, p90, p50_ltv = stats[(r["platform"], r["niche"])]
        views = float(r["views"])
        ltv = float(r["like_to_view_pct"])
        if views >= p90 and ltv >= p50_ltv and p50 > 0:
            outliers.append((views / p50, r))

    outliers.sort(key=lambda x: x[0], reverse=True)
    for mult, r in outliers[:20]:
        print(f"{mult:6.1f}x | {r['platform']:9s} | {r['niche']:22s} | {int(float(r['views'])):>10,d} views | {float(r['like_to_view_pct']):5.2f}% LTV | {r['canonical_url']}")

if __name__ == "__main__":
    main()
