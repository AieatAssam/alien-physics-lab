"""Writes the round-3 review-account requests that test P-0057 at its domain floor (pairs 3.5 apart, moving,
mixed species, T 30). Layouts fixed before any result exists; pre-registration in
out/labs/lab-vernier/analysis/prereg_P0057_review_2026-12-29.md. Run with -I:
  python3 -I make_review_P0057_r3_2026-12-29.py <repo>
"""
import json
import math
import os
import sys

repo = sys.argv[1]
OUT = os.path.join(repo, "out", "requests", "2026-12-29", "r3", "lab-vernier")
PURPOSE = ("Review of P-0057 (lab-keystone) at its domain floor. Moving particles, mixed species, all initial pair "
           "separations 3.5 to 9, T 30. Tracker only. Layout fixed before results; scored with P-0057 predict() "
           "(bar 1.8 = 3 x 0.6; claim-consistent if <= 0.6).")
LAYOUTS = {
    "001": ([("A", [2.0, 3.0], [0.5, 0.4]), ("B", [5.5, 3.0], [-0.5, 0.4]),
             ("C", [2.0, 6.5], [0.5, -0.4]), ("B", [5.5, 6.5], [-0.5, -0.4])], 30.0),
    "002": ([("A", [2.0, 5.0], [0.8, 0.0]), ("B", [6.0, 5.0], [-0.8, 0.0]),
             ("C", [3.5, 8.5], [0.0, -0.3])], 30.0),
    "003": ([("A", [2.0, 2.0], [0.4, 0.0]), ("A", [5.6, 2.0], [-0.4, 0.0])], 30.0),
    "004": ([("C", [2.0, 2.0], [0.6, 0.2]), ("A", [5.6, 2.0], [-0.3, 0.5]),
             ("C", [2.0, 5.6], [0.4, -0.3]), ("B", [5.6, 5.6], [-0.5, -0.2])], 30.0),
}
os.makedirs(OUT, exist_ok=True)
for num, (parts, T) in LAYOUTS.items():
    seps = [math.dist(parts[i][1], parts[j][1]) for i in range(len(parts)) for j in range(i + 1, len(parts))]
    assert min(seps) >= 3.5 - 1e-9 and max(seps) <= 9.0, (num, seps)
    assert all(0 <= x <= 10 for p in parts for x in p[1]), num
    assert len(parts) <= 4 and all(p[0] in "ABC" for p in parts), num
    req = {
        "request_id": "2026-12-29/r3/lab-vernier/" + num,
        "lab": "lab-vernier",
        "account": "review",
        "purpose": PURPOSE,
        "cites_paper": "P-0057",
        "setup": {
            "particles": [{"species": s, "pos": pos, "vel": vel} for s, pos, vel in parts],
            "duration": T,
            "sample_dt": 0.02,
        },
        "instruments": ["tracker"],
    }
    with open(os.path.join(OUT, num + ".json"), "w") as f:
        json.dump(req, f, indent=1)
    print(num, len(parts), "min sep %.2f max sep %.2f" % (min(seps), max(seps)), "cost %.2f" % (1 + 0.02 * len(parts) * T))
