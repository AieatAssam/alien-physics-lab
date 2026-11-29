"""Plumbline round 1 requests, 2026-11-29 (research account, tracker only).

Purpose (pre-registered in NOTEBOOK.md before results):
  * 001-002 and 004-005: same-species B-B and C-C couplings in 3 to 4 body geometries at separations 2.6 to 4.24,
    T = 1 to 2. The charge model gives g_CC = q_C^2 = 0.25 (2-body fit at r0 = 9 gave 0.28) and g_BB = 0.25
    (2-body fit gave 0.26). A square of four C (or four B) at side 3 is the cleanest test of the same-species value.
  * 003: close triangle, side 2.6, species B, B, C (tests B-B and B-C at the edge of the 2.5 to 4.25 band).
  * 006-007: 16-body 4x4 grid, spacing 2.5, the two species patterns already run (2026-11-27 r3 018 and 019), at T = 3.
    The P-0029 table (flat below 5) and the P-0037 nodes (2.5, 3.0, 3.5) differ at close range; 019 fitted at 0.017
    with the flat table and 0.008 with the P-0037 nodes at T = 1. T = 3 gives the close-range pairs more time to act.
Run from repo root: python3 -I out/labs/lab-a/analysis/make_2026-11-29_r1_requests.py
"""
import json
import os
import sys

import jsonschema

ROOT = os.getcwd()
DATE, ROUND, LAB = "2026-11-29", "r1", "lab-a"
OUT = os.path.join(ROOT, "out", "requests", DATE, ROUND, LAB)
SCHEMA = os.path.join(ROOT, "protocol", "request.schema.json")
K = 0.02  # season cost constant (cost = 1 + K * N * T)
DT = 0.005


def P(sp, x, y):
    return {"species": sp, "pos": [float(x), float(y)], "vel": [0.0, 0.0]}


def cost(n, T):
    return 1 + K * n * T


def square_parts(side, species, c=(5.0, 5.0)):
    h = side / 2.0
    corners = [(c[0] - h, c[1] - h), (c[0] + h, c[1] - h), (c[0] + h, c[1] + h), (c[0] - h, c[1] + h)]
    return [P(s, x, y) for s, (x, y) in zip(species, corners)]


def triangle_parts(side, species, c=(5.0, 5.0)):
    # equilateral, centred at c; vertices at the three corners of the triangle
    import math
    R = side / math.sqrt(3.0)
    verts = [(c[0], c[1] + R), (c[0] - side / 2, c[1] - R / 2), (c[0] + side / 2, c[1] - R / 2)]
    return [P(s, x, y) for s, (x, y) in zip(species, verts)]


def grid_parts(pattern, spacing=2.5, origin=1.25):
    parts = []
    k = 0
    for iy in range(4):
        for ix in range(4):
            parts.append(P(pattern[k], origin + ix * spacing, origin + iy * spacing))
            k += 1
    return parts


SPECS = [
    ("square side 3.0, B C B C (alternating corners): BB and CC on the diagonals (4.24), BC on the sides (3.0).",
     square_parts(3.0, "BCBC"), 1.0),
    ("square side 3.0, C C B B (adjacent pairs): BB and CC on opposite sides (3.0), BC on the other sides and diagonals.",
     square_parts(3.0, "CCBB"), 0.6),
    ("triangle side 2.6, B B C (close): BB at 2.6 and two BC pairs at 2.6, edge-of-band check.",
     triangle_parts(2.6, "BBC"), 0.4),
    ("square side 3.0, four C at rest: same-species C-C coupling in four bodies, longer window (g_CC test).",
     square_parts(3.0, "CCCC"), 0.5),
    ("square side 3.0, four B at rest: same-species B-B coupling in four bodies, longer window (g_BB test).",
     square_parts(3.0, "BBBB"), 0.8),
]


def build():
    schema = json.load(open(SCHEMA))
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for i, (purpose, parts, T) in enumerate(SPECS, start=1):
        rid = "%s/%s/%s/%03d" % (DATE, ROUND, LAB, i)
        req = {
            "request_id": rid,
            "lab": LAB,
            "account": "research",
            "purpose": purpose,
            "setup": {"particles": parts, "duration": T, "sample_dt": DT},
            "instruments": ["tracker"],
        }
        jsonschema.validate(req, schema)
        path = os.path.join(OUT, "%03d.json" % i)
        with open(path, "w") as f:
            json.dump(req, f, indent=2)
            f.write("\n")
        rows.append((i, "".join(p["species"] for p in parts), len(parts), T, cost(len(parts), T)))
    total = sum(r[4] for r in rows)
    for r in rows:
        print("%03d %-16s N=%2d T=%.1f cost=%.2f" % (r[0], r[1], r[2], r[3], r[4]))
    print("total cost %.2f of 40" % total)


if __name__ == "__main__":
    build()
    sys.exit(0)
