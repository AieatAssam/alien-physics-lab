"""Stdlib-only post-contact summary for 2026-12-16 r3 lab-c runs 001-006.

Usage: python3 -I post_contact_2026-12-16_r3.py <repo_root>
Reports per-pair: first time sep < 0.5, minimum separation (time),
max separation after the minimum, and separation at the last sample.
"""
import json
import math
import os
import sys

root = sys.argv[1]
base = os.path.join(root, "results", "2026-12-16", "r3", "lab-c")


def pair_sep(sample, i, j):
    p = {q["id"]: q["pos"] for q in sample["particles"]}
    return math.dist(p[i], p[j])


for n in range(1, 7):
    path = os.path.join(base, f"{n:03d}.json")
    with open(path, encoding="utf-8") as fh:
        res = json.load(fh)
    samples = res["samples"]
    ids = sorted({q["id"] for q in samples[0]["particles"]})
    print(f"== 2026-12-16/r3/lab-c/{n:03d}  n={len(ids)}  samples={len(samples)}  "
          f"T={samples[-1]['t']}")
    for a in range(len(ids)):
        for b in range(a + 1, len(ids)):
            i, j = ids[a], ids[b]
            seps = [(s["t"], pair_sep(s, i, j)) for s in samples]
            t_min, sep_min = min(seps, key=lambda x: x[1])
            t_contact = next((t for t, d in seps if d < 0.5), None)
            after = [d for t, d in seps if t >= t_min]
            sep_max_after = max(after)
            print(f"  pair {i}-{j}: first sep<0.5 at t={t_contact}  "
                  f"min sep {sep_min:.3f} at t={t_min:.3f}  "
                  f"max sep after min {sep_max_after:.3f}  "
                  f"sep at end {seps[-1][1]:.3f}")
