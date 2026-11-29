"""Writes round-3 (2026-11-29) sample-timing replicate requests for lab-vernier.

Geometry as 2026-11-28/r3: two A at rest, x 4.5 and 5.5, y 5.0 (r0 1.0), T 0.6, tracker only.
Groups (pre-registered in NOTEBOOK.md before any result is read):
  001-006: sample_dt 0.0005 (1200 samples)  - mid level
  007-012: sample_dt 0.0003 (2000 samples)  - fine replicate
  013-018: sample_dt 0.001  (600 samples)   - coarse replicate
Cost 1.024 each, 18 runs = 18.43 research credits (budget 40).

Usage: python3 -I file_round3_2026-11-29.py <repo_root>
"""
import json, os, sys

R = sys.argv[1]
DATE = "2026-11-29"
ROUND = "r3"
LAB = "lab-vernier"
OUT = os.path.join(R, "out", "requests", DATE, ROUND, LAB)
os.makedirs(OUT, exist_ok=True)

GROUPS = [
    (range(1, 7), 0.0005, "mid level, pre-registered P4"),
    (range(7, 13), 0.0003, "fine replicate of 2026-11-28/r3/001-006, pre-registered P4"),
    (range(13, 19), 0.001, "coarse replicate of 2026-11-28/r3/007-012, pre-registered P4"),
]

for ids, dt, tag in GROUPS:
    for i in ids:
        rid = f"{DATE}/{ROUND}/{LAB}/{i:03d}"
        req = {
            "request_id": rid,
            "lab": LAB,
            "account": "research",
            "purpose": (f"Sample-timing curve, round 3 ({tag}). A-A at rest, r0 1.0 horizontal "
                        f"(x 4.5, 5.5; y 5.0), T 0.6, sample_dt {dt}. Primary metric: separation "
                        f"at t 0.60 below 1.0 (count per group)."),
            "setup": {
                "particles": [
                    {"species": "A", "pos": [4.5, 5.0], "vel": [0.0, 0.0]},
                    {"species": "A", "pos": [5.5, 5.0], "vel": [0.0, 0.0]},
                ],
                "duration": 0.6,
                "sample_dt": dt,
            },
            "instruments": ["tracker"],
        }
        with open(os.path.join(OUT, f"{i:03d}.json"), "w") as f:
            json.dump(req, f, indent=2)
            f.write("\n")
print("wrote", OUT)
