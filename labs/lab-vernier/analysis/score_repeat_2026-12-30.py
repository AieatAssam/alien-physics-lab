"""Score determinism of the A-B rest pair repeats (2026-12-30 r2/001-004).

Usage: python3 -I score_repeat_2026-12-30.py <repo> <results-json>...
Prints separation per run at common sample times and the spread across the
repeat set. Tracker noise sd per coordinate is ~0.05, so separation noise ~0.07.
"""
import json, math, sys

repo = sys.argv[1]
paths = sys.argv[2:]

def load(rel):
    d = json.load(open(f"{repo}/{rel}"))
    out = {}
    for s in d["samples"]:
        t = round(s["t"], 6)
        p = s["particles"]
        out[t] = (p[0]["pos"], p[1]["pos"])
    return out

def sep(pa, pb):
    return math.dist(pa, pb)

runs = {p: load(p) for p in paths}
times = [0.2, 0.4, 0.5, 0.6, 0.8, 1.0, 1.2, 1.5, 1.8, 2.0]
print("t      " + "  ".join(f"{p.split('/')[-1][:-5]:>8}" for p in paths) + "    spread")
for t in times:
    row, vals = [], []
    for p in paths:
        r = runs[p]
        key = min(r.keys(), key=lambda k: abs(k - t))
        if abs(key - t) > 1e-4:
            row.append(f"{'-':>8}")
            continue
        v = sep(*r[key])
        vals.append(v)
        row.append(f"{v:8.3f}")
    spread = (max(vals) - min(vals)) if vals else float("nan")
    print(f"{t:<6} " + "  ".join(row) + f"    {spread:6.3f}")
