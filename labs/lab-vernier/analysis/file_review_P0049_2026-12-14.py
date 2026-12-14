"""File lab-vernier's review requests for P-0049 (review account, cites_paper P-0049), round 1, 2026-12-14.

Purpose: test P-0049's stated domain (two particles, species A or C, separation 4-7, any velocity, T up to 30)
at its edge, where same-species attractive pairs close toward contact. The A-C check (008 here) is filed for
completeness and is NOT cited, because it is expected to replicate.

Pre-registered (fixed before any result):
  Every cited run (001-007) closes to contact in the sim; P-0049 predicts no contact rule, so its full-run RMSE/L
  is expected above 3 x 0.35 = 1.05 for every cited run -> verdict "falsified" for the claim as stated.
  Run 008 (A-C, separation 5, repulsive head-on at speed 1.0) is expected to replicate (RMSE/L <= 0.02 to T 30).
  Cost check: 1 + 0.02 * 2 * T per run; total 14.0 of 15 review credits.
Usage: python3 -I file_review_P0049_2026-12-14.py <out root>
"""
import json, os, sys

OUT = sys.argv[1]
DATE, RND, LAB, PAPER = "2026-12-14", "r1", "lab-vernier", "P-0049"
PRE = "Review of P-0049 (two particles A/C, sep 4-7, any velocity, T<=30). Pre-registered: "
RUNS = [
    # (species1, pos1, vel1, species2, pos2, vel2, duration, sample_dt, note)
    ("A", [2.9, 5.0], [0.0, 0.0], "A", [7.1, 5.0], [0.0, 0.0], 10.0, 0.01,
     "AA at rest, sep 4.2; attractive same-species pair closes to contact. Expect full-run RMSE/L > 1.05."),
    ("C", [2.75, 5.0], [0.0, 0.0], "C", [7.25, 5.0], [0.0, 0.0], 10.0, 0.01,
     "CC at rest, sep 4.5; closes to contact. Expect > 1.05."),
    ("A", [2.0, 5.0], [0.5, 0.0], "A", [8.0, 5.0], [-0.5, 0.0], 10.0, 0.01,
     "AA head-on, sep 6, speed 0.5 each; closes to contact at t ~3. Expect > 1.05."),
    ("A", [2.0, 3.0], [0.5, 0.0], "A", [2.0, 8.0], [0.5, 0.0], 20.0, 0.01,
     "AA co-moving at speed 0.5 along x, vertical sep 5; relative motion from rest closes to contact. Expect > 1.05."),
    ("A", [1.5, 5.0], [0.0, 0.0], "A", [8.4, 5.0], [0.0, 0.0], 30.0, 0.015,
     "AA at rest, sep 6.9, T 30: late contact then long post-contact run. Expect > 1.05."),
    ("C", [2.95, 5.0], [0.0, 0.0], "C", [7.05, 5.0], [0.0, 0.0], 30.0, 0.015,
     "CC at rest, sep 4.1, T 30. Expect > 1.05."),
    ("C", [2.25, 5.0], [0.5, 0.0], "C", [7.75, 5.0], [-0.5, 0.0], 10.0, 0.01,
     "CC head-on, sep 5.5, speed 0.5 each. Expect > 1.05."),
    ("A", [5.0, 2.0], [0.0, 1.0], "C", [5.0, 7.0], [0.0, -1.0], 30.0, 0.015,
     "A-C head-on at speed 1.0 each from sep 5, repulsive. NOT CITED; expected to replicate (<= 0.02 to T 30)."),
]
# note: run 008 above is the A-C check; it is written with sep 5.0 and speed 1.0 toward each other.
for k, (s1, p1, v1, s2, p2, v2, dur, dt, note) in enumerate(RUNS, start=1):
    req = {
        "request_id": f"{DATE}/{RND}/{LAB}/{k:03d}",
        "lab": LAB,
        "account": "review",
        "cites_paper": PAPER,
        "purpose": (PRE + note)[:500],
        "setup": {"particles": [{"species": s1, "pos": p1, "vel": v1},
                               {"species": s2, "pos": p2, "vel": v2}],
                  "duration": dur, "sample_dt": dt},
        "instruments": ["tracker"],
    }
    d = os.path.join(OUT, "requests", DATE, RND, LAB)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, f"{k:03d}.json"), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
total = sum(1 + 0.02 * 2 * r[6] for r in RUNS)
print("filed", len(RUNS), "requests; total review cost", round(total, 2), "of 15")
