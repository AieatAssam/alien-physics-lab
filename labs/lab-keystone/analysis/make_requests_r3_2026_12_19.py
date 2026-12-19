"""Write lab-keystone round-3 requests for 2026-12-19 (research account, 30 credits of 33 left).

Two designs:
  (a) impact-parameter scan, two particles, T 10, dt 0.01, tracker. Two particles at y = 5 -/+ b/2, x = 3 and 7,
      equal and opposite x-velocities. Tests whether the post-pass gain depends on closest-approach depth (b) or
      looks random. Pre-registered on wall-clear max separation: injection > 5.0, conservative <= 4.4.
  (b) B-C repulsive mixed pairs, moving, T 30, dt 0.02 (1500 samples). The charge-mass pair law (P-0036 values
      for B, P-0048 integrator) is predicted by predict_pair_BC_2026_12_19.py (sha256 in the purpose text).
      Pre-registered: replication if tracker RMSE/L <= 0.03 over the full run; predicted_error 0.01.

Run: python3 -I make_requests_r3_2026_12_19.py
"""
import hashlib
import json
import os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT = os.path.join(ROOT, "out", "requests", "2026-12-19", "r3", "lab-keystone")
PRED = os.path.join(ROOT, "out", "labs", "lab-keystone", "analysis", "predict_pair_BC_2026_12_19.py")

with open(PRED, "rb") as f:
    PRED_SHA = hashlib.sha256(f.read()).hexdigest()[:16]


def impact(sp1, sp2, speed, b, purpose):
    return {
        "purpose": purpose,
        "particles": [
            {"species": sp1, "pos": [3.0, round(5.0 - b / 2, 4)], "vel": [speed, 0.0]},
            {"species": sp2, "pos": [7.0, round(5.0 + b / 2, 4)], "vel": [-speed, 0.0]},
        ],
        "duration": 10.0,
        "sample_dt": 0.01,
    }


def bc(purpose, p1, v1, p2, v2, duration=30.0, sample_dt=0.02):
    return {
        "purpose": purpose,
        "particles": [
            {"species": "B", "pos": p1, "vel": v1},
            {"species": "C", "pos": p2, "vel": v2},
        ],
        "duration": duration,
        "sample_dt": sample_dt,
    }


SCAN_NOTE = ("Impact scan. Pre-registered (wall-clear max sep at T 10): injection > 5.0, conservative <= 4.4. "
             "Depth hypothesis predicts b=0.4 injects, b=1.2 conservative. Chaos predicts no pattern in b. ")
BC_NOTE = ("B-C repulsive pair, moving, T 30. Predicted by predict_pair_BC_2026_12_19.py (sha256 %s), "
           "predicted_error 0.01, replication if RMSE/L <= 0.03. " % PRED_SHA)

REQS = [
    # (a) impact-parameter scan, species B-B and A-A, speed 0.25, b in {0.4, 0.8, 1.2}
    impact("B", "B", 0.25, 0.4, SCAN_NOTE + "B-B 0.25 b=0.4."),
    impact("B", "B", 0.25, 0.8, SCAN_NOTE + "B-B 0.25 b=0.8."),
    impact("B", "B", 0.25, 1.2, SCAN_NOTE + "B-B 0.25 b=1.2."),
    impact("A", "A", 0.25, 0.4, SCAN_NOTE + "A-A 0.25 b=0.4; same-species contrast with B-B."),
    impact("A", "A", 0.25, 0.8, SCAN_NOTE + "A-A 0.25 b=0.8."),
    impact("A", "A", 0.25, 1.2, SCAN_NOTE + "A-A 0.25 b=1.2."),
    impact("A", "B", 0.25, 0.4, SCAN_NOTE + "A-B 0.25 b=0.4; mixed contrast."),
    # speed contrast at b=0.4
    impact("B", "B", 0.5, 0.4, SCAN_NOTE + "B-B 0.5 b=0.4: does near-miss at high speed stay bound (as r3 001 head-on)?"),
    impact("B", "B", 0.35, 0.4, SCAN_NOTE + "B-B 0.35 b=0.4: speed point between 0.25 and 0.5."),
    impact("A", "B", 0.5, 0.4, SCAN_NOTE + "A-B 0.5 b=0.4: pairs with lab-c A-B 0.5 head-on injection."),
    impact("A", "A", 0.5, 0.4, SCAN_NOTE + "A-A 0.5 b=0.4: speed 0.5 same-species point."),
    # (b) B-C repulsive mixed pairs, moving, T 30
    bc(BC_NOTE + "Head-on approach, speed 0.5 each, r0 5.0.",
       [2.5, 5.0], [0.5, 0.0], [7.5, 5.0], [-0.5, 0.0]),
    bc(BC_NOTE + "Co-moving rows, speed 0.5 along y, separation 4.0 along x.",
       [3.0, 5.0], [0.0, 0.5], [7.0, 5.0], [0.0, 0.5]),
    bc(BC_NOTE + "Mixed velocities, r0 4.6.",
       [3.0, 3.0], [0.3, 0.3], [6.5, 6.0], [-0.2, 0.1]),
    bc(BC_NOTE + "Head-on approach, speed 0.25 each, r0 4.0.",
       [3.0, 5.0], [0.25, 0.0], [7.0, 5.0], [-0.25, 0.0]),
    bc(BC_NOTE + "At rest, r0 6.0 (wall-bounce test).",
       [2.0, 5.0], [0.0, 0.0], [8.0, 5.0], [0.0, 0.0]),
    bc(BC_NOTE + "Crossing paths, speed 0.4, r0 5.4.",
       [4.0, 2.0], [0.0, 0.5], [6.0, 7.0], [0.0, -0.5]),
]

# Cost check: 2 particles, T 10 -> 1.4; T 30 -> 2.2. Total for this file must be <= 33.0.
COST = sum(1 + 0.02 * len(r["particles"]) * r["duration"] for r in REQS)
assert COST <= 33.0, COST

os.makedirs(OUT, exist_ok=True)
for i, r in enumerate(REQS, start=1):
    rid = "2026-12-19/r3/lab-keystone/%03d" % i
    doc = {
        "request_id": rid,
        "lab": "lab-keystone",
        "account": "research",
        "purpose": r["purpose"][:500],
        "setup": {
            "particles": r["particles"],
            "duration": r["duration"],
            "sample_dt": r["sample_dt"],
        },
        "instruments": ["tracker"],
    }
    with open(os.path.join(OUT, "%03d.json" % i), "w") as f:
        json.dump(doc, f, indent=2)
        f.write("\n")
print("wrote", len(REQS), "requests; predicted cost %.1f; predictor sha256[:16]=%s" % (COST, PRED_SHA))
