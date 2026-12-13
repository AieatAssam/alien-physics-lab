"""File round-1 moving-pair tests (research account, 2026-12-13) and tonight's grant proposal.

Purpose: test whether the at-rest A-C and B-C pair laws (fit in 2026-12-12/r3 001-007, see
fit_twobody_2026-12-13.py) extend to moving pairs at separation 1.5-2.5.
Pre-registered prediction (fixed before any result):
  A-C: k_A = -6.9 on A, k_C = -16.5 on C, exponent p = 2.3 (pooled at-rest fit, scale 1.08 of the 4-run mean).
  B-C: k_B = -4.3 on B, k_C = -7.2 on C, exponent p = 2.1 (runs 5-6 at-rest mean).
  Falsifier: RMSE/L <= 0.01 for t <= 5 for each run; above 0.02 at t <= 3 means the at-rest law does not extend to motion.
Usage: python3 -I file_moving_pairs_2026-12-13.py <out root>
"""
import json, os, sys
OUT = sys.argv[1]
DATE, RND, LAB = "2026-12-13", "r1", "lab-vernier"
RUNS = [
    ("A", "C", [4.25, 5.0], [0.0, 0.3], [5.75, 5.0], [0.0, 0.0],
     "A-C moving: A at rest-separation 1.5 with speed 0.3 along y, C at rest. Tests the at-rest A-C law under motion."),
    ("A", "C", [3.75, 5.0], [0.2, 0.0], [6.25, 5.0], [-0.2, 0.0],
     "A-C head-on at separation 2.5, speed 0.2 each toward the other. Tests the moving A-C law near closest approach."),
    ("A", "C", [4.0, 4.0], [0.2, 0.0], [5.5, 5.0], [0.0, 0.2],
     "A-C oblique at separation 1.8, both moving at speed 0.2 in perpendicular directions."),
    ("B", "C", [4.25, 5.0], [0.0, 0.3], [5.75, 5.0], [0.0, 0.0],
     "B-C moving: B at separation 1.5 with speed 0.3 along y, C at rest. Tests the at-rest B-C law under motion."),
]
PRED = ("Pre-registered: A-C k_A -6.9, k_C -16.5, p 2.3; B-C k_B -4.3, k_C -7.2, p 2.1. "
        "Falsifier: RMSE/L above 0.02 at t <= 3.")
for k, (s1, s2, p1, v1, p2, v2, note) in enumerate(RUNS, start=1):
    req = {
        "request_id": f"{DATE}/{RND}/{LAB}/{k:03d}",
        "lab": LAB, "account": "research",
        "purpose": (note + " " + PRED)[:500],
        "setup": {"particles": [
            {"species": s1, "pos": p1, "vel": v1},
            {"species": s2, "pos": p2, "vel": v2}],
            "duration": 5.0, "sample_dt": 0.01},
        "instruments": ["tracker"],
    }
    d = os.path.join(OUT, "requests", DATE, RND, LAB)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, f"{k:03d}.json"), "w") as f:
        json.dump(req, f, indent=2); f.write("\n")
print("filed", len(RUNS), "requests; cost each", 1 + 0.02 * 2 * 5.0)
