"""Divergence onset for identical-input dt 0.0045 runs (post-hoc, existing data only).
For each pair, first sample time t where |separation difference| exceeds 0.5, and the
separation at contact (first crossing below 0.2) for each run.
Usage: python3 -I onset_dt0045_2026-11-29.py <repo_root>
"""
import json, math, sys
from pathlib import Path
from itertools import combinations
root = Path(sys.argv[1])
RUNS = [("2026-11-28","r3","003"),("2026-11-28","r3","004"),("2026-11-29","r1","009"),
        ("2026-11-29","r2","001"),("2026-11-29","r2","002"),("2026-11-29","r2","003")]

def load(day, rnd, rid):
    res = json.loads((root/"results"/day/rnd/"lab-c"/f"{rid}.json").read_text())
    ts, seps = [], []
    for s in res["samples"]:
        p = s["particles"]
        ts.append(s["t"]); seps.append(math.hypot(p[0]["pos"][0]-p[1]["pos"][0], p[0]["pos"][1]-p[1]["pos"][1]))
    return ts, seps

def contact(ts, seps):
    for i,r in enumerate(seps):
        if r < 0.2:
            return ts[i]
    return None

data = {r: load(*r) for r in RUNS}
print("contact time (first sample sep < 0.2):")
for r in RUNS:
    print(f"  {r[0][5:]}/{r[1]}/{r[2]}: t_c = {contact(*data[r])}")
print("first t with |dsep| > 0.5 (identical inputs, same dt => same sample times):")
for a, b in combinations(RUNS, 2):
    ta, sa = data[a]; tb, sb = data[b]
    onset = None
    for t, x, y in zip(ta, sa, sb):
        if abs(x-y) > 0.5:
            onset = t; break
    print(f"  {a[0][5:]}/{a[1]}/{a[2]} vs {b[0][5:]}/{b[1]}/{b[2]}: onset {onset}")
