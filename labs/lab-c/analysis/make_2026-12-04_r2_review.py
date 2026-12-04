"""Generator for lab-c round-2 (2026-12-04) review requests of P-0042 (lab-vernier, B-B pair at rest, K = 3.86).

Pre-registered (written before any result): edge probes at the claim's own r_range ends, 0.95 and 1.05,
T 0.3, tracker, two B at rest. Four runs at each edge in different orientations and places, all inside
the claim's domain (r0 within [0.95, 1.05] with 1e-3 tolerance, at rest, two particles, T <= 0.3).
Review account, cites_paper P-0042. Cost per run = 1 + 0.02 * 2 * 0.3 = 1.012; eight runs = 8.10 of 15.
Pass bar per run: judged RMSE/L of P-0042 predict() <= 3 * 0.007 = 0.021.
Run with python3 -I.
"""
import json
import math
import os

OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-04/r2/lab-c"
DATE = "2026-12-04"
ROUND = 2

RUNS = [
    # (index, r0 target, pos0, pos1, orientation label)
    (1, 0.95, (4.00, 5.00), (4.95, 5.00), "horizontal at centre-left, r0 0.95"),
    (2, 0.95, (2.00, 2.00), (2.00, 2.95), "vertical lower-left, r0 0.95"),
    (3, 0.95, (6.00, 6.00), (6.00 + 0.95 / math.sqrt(2), 6.00 + 0.95 / math.sqrt(2)), "diagonal centre, r0 0.95"),
    (4, 0.95, (8.95, 3.00), (8.00, 3.00), "horizontal right, reversed order, r0 0.95"),
    (5, 1.05, (5.00, 5.00), (6.05, 5.00), "horizontal centre, r0 1.05"),
    (6, 1.05, (7.00, 2.00), (7.00, 3.05), "vertical lower-right, r0 1.05"),
    (7, 1.05, (2.00, 7.00), (2.00 + 1.05 / math.sqrt(2), 7.00 + 1.05 / math.sqrt(2)), "diagonal upper-left, r0 1.05"),
    (8, 1.05, (2.00, 8.00), (3.05, 8.00), "horizontal upper-left, r0 1.05"),
]

os.makedirs(OUT, exist_ok=True)
for idx, r_target, p0, p1, label in RUNS:
    d = math.dist(p0, p1)
    assert 0.95 - 1e-9 <= d <= 1.05 + 1e-9, (idx, d)   # strictly inside the claim's r_range (tolerance-free check)
    assert abs(d - r_target) < 1e-9, (idx, d)
    for p in (p0, p1):
        assert all(0.0 <= c <= 10.0 for c in p), (idx, p)
    req = {
        "request_id": "%s/r%d/lab-c/%03d" % (DATE, ROUND, idx),
        "lab": "lab-c",
        "account": "review",
        "cites_paper": "P-0042",
        "purpose": ("Review P-0042 (lab-vernier, B-B pair at rest, constant K = 3.86, r_range [0.95, 1.05], T <= 0.3). "
                    "Edge probe: %s. The claim's K is tested at r0 = 1.00 only; this run is at the domain end. "
                    "Pre-registered pass: judged RMSE/L of P-0042 predict() <= 0.021." % label),
        "setup": {
            "particles": [
                {"species": "B", "pos": [p0[0], p0[1]], "vel": [0.0, 0.0]},
                {"species": "B", "pos": [p1[0], p1[1]], "vel": [0.0, 0.0]},
            ],
            "duration": 0.3,
            "sample_dt": 0.0003,
        },
        "instruments": ["tracker"],
    }
    with open(os.path.join(OUT, "%03d.json" % idx), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
print("wrote", len(RUNS), "requests to", OUT)
