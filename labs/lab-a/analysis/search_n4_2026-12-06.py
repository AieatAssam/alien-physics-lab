"""Seeded random search for round-1 (2026-12-06) mixed-species moving layouts under the law.

Accept a layout only if: species A/B, N in {2,3,4}, all initial pair distances in [5.2, 8.8] (margin),
inside the chamber with 0.5 margin, speeds <= 0.6, predicted min pair separation over the run >= 5.3,
and law-vs-free-flight RMSE/L >= 0.010 (discriminates). Prints the best few per (N, species mix).
Run: python3 -I out/labs/lab-a/analysis/search_r1_2026-12-06.py
"""
import importlib.util
import math
import os
import random

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location(
    "m", os.path.join(ROOT, "labs/lab-a/analysis/make_2026-12-05_r3_moving.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

rng = random.Random(7)
found = []
for trial in range(4000):
    n = 4
    T = rng.choice([2.0, 3.0])
    parts = []
    for _ in range(n):
        sp = rng.choice(["A", "B"])
        x, y = rng.uniform(1.0, 9.0), rng.uniform(1.0, 9.0)
        vx, vy = rng.uniform(-0.6, 0.6), rng.uniform(-0.6, 0.6)
        parts.append(m.part(sp, x, y, vx, vy))
    d = m.pair_dists(parts)
    if min(d) < 5.2 or max(d) > 8.8:
        continue
    if any(not (0.5 <= p["pos"][0] <= 9.5 and 0.5 <= p["pos"][1] <= 9.5) for p in parts):
        continue
    traj = m.simulate(parts, T, 0.01, law=True)
    mps = m.min_pair_sep(traj)
    if mps < 5.3:
        continue
    null = m.simulate(parts, T, 0.01, law=False)
    disc = m.rmse_over_L(null, traj)
    if disc < 0.010 or len(set(p["species"] for p in parts)) < 2:
        continue
    species = "".join(sorted(p["species"] for p in parts))
    found.append((disc, n, T, species, mps, parts))

found.sort(key=lambda r: -r[0])
print(f"accepted {len(found)} of 4000 trials")
seen = set()
for disc, n, T, species, mps, parts in found[:40]:
    key = (n, species, T)
    if key in seen:
        continue
    seen.add(key)
    print(f"N={n} T={T} species={species} disc={disc:.4f} minsep={mps:.3f} cost={m.cost(n, T):.2f}")
    for p in parts:
        print(f"   {p['species']} pos={[round(c,3) for c in p['pos']]} vel={[round(c,3) for c in p['vel']]}")
