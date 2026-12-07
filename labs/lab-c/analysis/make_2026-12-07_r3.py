"""Round 3, 2026-12-07 (lab-c): post-contact energy test. Requests + PRE-REGISTERED predictions.

Observation (round 1, results 004): A-A pair from rest at separation 3.0 reaches separation ~9
after first contact (sep 0.2 at t 1.24, 9.0 at t 2.04). A conservative attractive potential
cannot do this (the pair would need energy above its starting value), so something injects
energy at contact. This batch tests whether the overshoot is systematic across replicates,
species and placement.

Pre-registered predictions (written before data):
  - Pre-contact window: clamped-K law RMSE/L <= 0.010 (same rule as round 1).
  - Post-contact: max measured separation AFTER first contact exceeds the initial separation.
    Falsifier: a run whose post-contact max separation is <= initial separation + 0.2 (noise).

Usage: python3 -I make_2026-12-07_r3.py <repo_root>
"""
import json
import os
import sys

ROOT = sys.argv[1]
DATE, RND, LAB = "2026-12-07", "r3", "lab-c"
OUT_REQ = os.path.join(ROOT, "out/requests", DATE, RND, LAB)
OUT_PRED = os.path.join(ROOT, "out/labs/lab-c/analysis/predictions_r3_2026-12-07.json")


def P(species, pos, vel):
    return {"species": species, "pos": pos, "vel": vel}


# (nnn, purpose, particles, duration, dt, initial_sep, predicted_min_post_contact_max_sep)
REQS = [
    ("001", "A-A at rest, sep 3.0, dt 0.01, T 3. Dense replicate of round-1 004 (A-A, sep 3, overshoot to sep ~9 after contact). Post-contact max sep vs initial 3.0.",
     [P("A", [3.0, 5.0], [0.0, 0.0]), P("A", [6.0, 5.0], [0.0, 0.0])], 3.0, 0.01, 3.0, 4.5),
    ("002", "A-A at rest, sep 3.0, dt 0.01, T 3, at y=3. Second replicate (position check) of the A-A post-contact overshoot.",
     [P("A", [3.0, 3.0], [0.0, 0.0]), P("A", [6.0, 3.0], [0.0, 0.0])], 3.0, 0.01, 3.0, 4.5),
    ("003", "A-A at rest, sep 3.0, dt 0.01, T 3, at y=7. Third replicate: spread of the post-contact outcome.",
     [P("A", [3.0, 7.0], [0.0, 0.0]), P("A", [6.0, 7.0], [0.0, 0.0])], 3.0, 0.01, 3.0, 4.5),
    ("004", "B-B at rest, sep 2.5, dt 0.01, T 3. Does B-B overshoot its initial separation after contact (round-1 005 reached ~4 at T 3 from sep 3)?",
     [P("B", [3.0, 5.0], [0.0, 0.0]), P("B", [5.5, 5.0], [0.0, 0.0])], 3.0, 0.01, 2.5, 2.8),
    ("005", "A-B at rest, sep 3.0, dt 0.01, T 3. Mixed-species overshoot test (round-1 001 reached 2.3 at T 1.6 from sep 2.5, still rising).",
     [P("A", [3.0, 5.0], [0.0, 0.0]), P("B", [6.0, 5.0], [0.0, 0.0])], 3.0, 0.01, 3.0, 3.2),
    ("006", "A-B at rest, sep 3.0, dt 0.01, T 3, at y=3. Replicate of 005.",
     [P("A", [3.0, 3.0], [0.0, 0.0]), P("B", [6.0, 3.0], [0.0, 0.0])], 3.0, 0.01, 3.0, 3.2),
]


def main():
    os.makedirs(OUT_REQ, exist_ok=True)
    preds = {}
    total = 0.0
    for nnn, purpose, parts, dur, dt, sep0, pred_max in REQS:
        rid = f"{DATE}/{RND}/{LAB}/{nnn}"
        req = {
            "request_id": rid,
            "lab": LAB,
            "account": "research",
            "purpose": purpose,
            "setup": {"particles": parts, "duration": dur, "sample_dt": dt},
            "instruments": ["tracker"],
        }
        json.dump(req, open(os.path.join(OUT_REQ, nnn + ".json"), "w"), indent=2)
        cost = 1 + 0.02 * len(parts) * dur
        total += cost
        preds[nnn] = {"initial_sep": sep0, "pred_post_contact_max_sep_at_least": pred_max,
                      "pred_pre_contact_rmse_over_L_at_most": 0.010, "cost": round(cost, 3)}
    preds["total_cost"] = round(total, 3)
    json.dump(preds, open(OUT_PRED, "w"), indent=2)
    print(json.dumps(preds, indent=1))


if __name__ == "__main__":
    main()
