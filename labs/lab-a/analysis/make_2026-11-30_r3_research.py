"""Plumbline: round 3 research requests for 2026-11-30, the pre-registered CC and N = 4 batch.

Same designs as the r3 section of labs/lab-a/analysis/make_2026-11-30_r2_r3.py, with IDs shifted by +6
(r3/001-005 become r3/007-011). The shift is needed because r3/001-006 are the P-0038 review runs on the
review account (filed 2026-11-30, round 3, out/requests/2026-11-30/r3/lab-a/001-006.json). The r2 section
of that generator is not run again: r2/001-006 were filed earlier and have results.

Mapping: 007 = CC horizontal sep 5 (old r3/001); 008 = CC diagonal sep 5 (old 002); 009 = ABAB square side 4
(old 003); 010 = CC horizontal sep 9 (old 004); 011 = CC replicate of r1/005 (old 005).

Run from the repo root: python3 -I out/labs/lab-a/analysis/make_2026-11-30_r3_research.py
"""
import json
import os

ROOT = os.getcwd()
DATE, LAB = "2026-11-30", "lab-a"
DT = 0.005
ROUND = "r3"
OFFSET = 6
C0 = [5.0, 5.0]


def pair(sp1, sp2, centre, d, sep):
    n = (d[0] ** 2 + d[1] ** 2) ** 0.5
    u = [d[0] / n, d[1] / n]
    p1 = [centre[0] - sep / 2 * u[0], centre[1] - sep / 2 * u[1]]
    p2 = [centre[0] + sep / 2 * u[0], centre[1] + sep / 2 * u[1]]
    return [{"species": sp1, "pos": p1, "vel": [0.0, 0.0]}, {"species": sp2, "pos": p2, "vel": [0.0, 0.0]}]


def write(num, parts, T, purpose):
    rid = f"{DATE}/{ROUND}/{LAB}/{num:03d}"
    req = {"request_id": rid, "lab": LAB, "account": "research", "purpose": purpose[:500],
           "setup": {"particles": parts, "duration": T, "sample_dt": DT}, "instruments": ["tracker"]}
    path = os.path.join(ROOT, "out/requests", DATE, ROUND, LAB, f"{num:03d}.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as fh:
        json.dump(req, fh, indent=2)
    cost = 1 + 0.02 * len(parts) * T
    print(rid, "".join(p["species"] for p in parts), "T", T, "est cost", round(cost, 2))


designs = [
    (pair("C", "C", C0, [1.0, 0.0], 5.0), 4.0,
     "CC horizontal, separation 5, at rest, T 4 (CC orientation check, pre-registered as old r3/001)."),
    (pair("C", "C", C0, [1.0, 1.0], 5.0), 4.0,
     "CC diagonal, separation 5, at rest, T 4 (CC orientation check, pre-registered as old r3/002)."),
    ([{"species": s, "pos": p, "vel": [0.0, 0.0]}
      for s, p in [("A", [3.0, 3.0]), ("B", [7.0, 3.0]), ("A", [7.0, 7.0]), ("B", [3.0, 7.0])]], 3.0,
     "ABAB square side 4, at rest, T 3. N = 4 additivity test with AB, AA and BB pairs only (no C); pre-registered as old r3/003."),
    (pair("C", "C", C0, [1.0, 0.0], 9.0), 4.0,
     "CC horizontal, separation 9, at rest, T 4 (CC coupling vs separation, table edge; pre-registered as old r3/004)."),
    (pair("C", "C", C0, [0.6, 0.8], 7.0), 4.0,
     "CC replicate of r1/005 (separation 7, direction (0.6, 0.8), T 4; pre-registered as old r3/005)."),
]

for i, (parts, T, purpose) in enumerate(designs, start=1):
    write(i + OFFSET, parts, T, purpose)
