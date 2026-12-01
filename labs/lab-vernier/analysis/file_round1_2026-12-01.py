"""Files lab-vernier's round-1 outputs for 2026-12-01 (stdlib only, plus jsonschema if installed).

Writes:
  out/requests/2026-12-01/r1/lab-vernier/001-004.json   research account, tracker only
  out/reviews/P-0038/lab-vernier.json                    review of P-0038 (replicated), ids from 2026-11-30/r3
  out/grants/2026-12-01/proposals/lab-vernier.json      grant proposal (round 1)

Run from the repository root:  python3 -I out/labs/lab-vernier/analysis/file_round1_2026-12-01.py <repo_root>
"""
import json
import math
import os
import sys

REPO = sys.argv[1]
OUT = os.path.join(REPO, "out")
LAB = "lab-vernier"
DATE = "2026-12-01"
ROUND = "r1"


def tri(s):
    """Equilateral triangle, side s, base on y = 4.0, centred on x = 5.0 (the geometry the scan used)."""
    return [[5.0 - s / 2, 4.0], [5.0 + s / 2, 4.0], [5.0, 4.0 + s * math.sqrt(3) / 2]]


def particles(positions, species="B"):
    return [{"species": species, "pos": [float(x), float(y)], "vel": [0.0, 0.0]} for x, y in positions]


def square(side, x0=2.5, y0=2.5):
    return [[x0, y0], [x0 + side, y0], [x0 + side, y0 + side], [x0, y0 + side]]


requests = {
    1: {
        "purpose": "Pre-registered N=3 B-B superposition test (lab-vernier, round 1). Equilateral triangle side 5, at rest, "
                   "T=3, tracker only. Prediction: pairwise sum of the P-0038 B-B law over 3 pairs, scored on the whole run "
                   "(min pair separation 3.2 predicted, no contact). Falsifier: judged RMSE/L above 0.021. Zero-force null 0.031.",
        "setup": {"particles": particles(tri(5.0)), "duration": 3.0, "sample_dt": 0.0015},
    },
    2: {
        "purpose": "Replicate of 001 (same setup), for replicate-vs-replicate scoring (notebook rule 16). Pre-registered N=3 "
                   "B-B superposition test, falsifier judged RMSE/L above 0.021.",
        "setup": {"particles": particles(tri(5.0)), "duration": 3.0, "sample_dt": 0.0015},
    },
    3: {
        "purpose": "Pre-registered N=3 B-B superposition test at a second size. Equilateral triangle side 4, at rest, T=2, "
                   "tracker only. Predicted min separation 2.6 (no contact). Zero-force null 0.024, marginal for falsification. "
                   "Falsifier: judged RMSE/L above 0.021.",
        "setup": {"particles": particles(tri(4.0)), "duration": 2.0, "sample_dt": 0.001},
    },
    4: {
        "purpose": "Pre-registered N=4 B-B superposition test. Square side 5, at rest, T=2, tracker only. Predicted min "
                   "separation 4.4 (no contact). Zero-force null 0.013, below the bar: this run can replicate the prediction "
                   "but cannot falsify a no-force alternative. Falsifier: judged RMSE/L above 0.021.",
        "setup": {"particles": particles(square(5.0)), "duration": 2.0, "sample_dt": 0.001},
    },
}

GRANT = {
    "lab": LAB,
    "date": DATE,
    "title": "Two B pairs at separation 1.0, at rest, T = 0.3: is the close-range B-B constant 3.98 or 3.86?",
    "pitch": ("Settles the open disagreement between P-0017 (K = 3.98) and P-0019 (K = 3.86) for the close-range B-B law "
              "K/r^2.5. Two B pairs at rest, separation 1.0 exactly, the pairs about 8.6 apart so cross-pair force is "
              "under 0.001 by T = 0.3. Predicted separation at t = 0.3: 0.559 for K = 3.98, 0.577 for K = 3.86 (a 0.017 gap). "
              "Tracker noise 0.05 per coordinate, 1000 samples. Pre-registered rule: fit K per pair; a fit outside "
              "[3.77, 4.07] rejects both constants (about 3 sigma at 0.03 per pair, a crude estimate). Tracker only."),
    "setup": {
        "particles": particles([[1.5, 1.5], [2.5, 1.5], [7.5, 8.5], [8.5, 8.5]]),
        "duration": 0.3,
        "sample_dt": 0.0003,
    },
}

REVIEW_COMMENT = (
    "Replication of P-0038-c1 (B-B pair at rest, pre-contact, rho = 0.3505). All eight cited runs are in domain "
    "(two B particles, separation in [2.5, 9.0], max_particles 2) and none is refused by predict(). Judged RMSE/L: "
    "0.00488 to 0.00505 on all eight, against a bar of 3 x 0.007 = 0.021. Zero-force null RMSE/L: 0.046 to 0.057 for "
    "runs 001-003 (these alone can falsify a no-force alternative at the bar), 0.021 for 007 (borderline), 0.007 to 0.016 "
    "for 004-006 and 008. Scope: predict() did not refuse any of the eight runs, so each predicted separation stayed above "
    "2.0 over its duration. None of the eight cited runs is the paper's own evidence; all are ours "
    "(2026-11-30/r3/lab-vernier/001-008), filed for this review. "
    "Precision caveat: the bar does not test the claim's precision. A 10 percent change in rho moves judged RMSE/L by about "
    "0.006 on the long runs and at most 0.0015 at short T, so this replication says the shape and scale hold to roughly "
    "20 to 30 percent, not that rho = 0.3505 is right at the 0.7 percent level. Multi-body (N > 2) and post-contact motion "
    "are outside the claim and were not tested."
)

REVIEW = {
    "paper_id": "P-0038",
    "lab": LAB,
    "verdict": "replicated",
    "evidence": [f"2026-11-30/r3/lab-vernier/{i:03d}" for i in range(1, 9)],
    "proposed_domain": {"species": ["B"], "r_range": [2.5, 9.0], "max_particles": 2},
    "comment": REVIEW_COMMENT,
}


def dump(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(obj, f, indent=2)
        f.write("\n")
    print("wrote", os.path.relpath(path, REPO))


def main():
    try:
        import jsonschema
    except ImportError:
        jsonschema = None
    schema_dir = os.path.join(REPO, "protocol")

    def check(obj, schema_name):
        if jsonschema is None:
            return
        schema = json.load(open(os.path.join(schema_dir, schema_name)))
        jsonschema.validate(obj, schema)

    for n, r in requests.items():
        rid = f"{DATE}/{ROUND}/{LAB}/{n:03d}"
        obj = {
            "request_id": rid,
            "lab": LAB,
            "account": "research",
            "purpose": r["purpose"],
            "setup": r["setup"],
            "instruments": ["tracker"],
        }
        check(obj, "request.schema.json")
        dump(os.path.join(OUT, "requests", DATE, ROUND, LAB, f"{n:03d}.json"), obj)

    check(REVIEW, "review.schema.json")
    dump(os.path.join(OUT, "reviews", "P-0038", f"{LAB}.json"), REVIEW)

    check(GRANT, "grant.schema.json")
    dump(os.path.join(OUT, "grants", DATE, "proposals", f"{LAB}.json"), GRANT)
    print("jsonschema:", "checked" if jsonschema else "not installed (no schema validation run)")


if __name__ == "__main__":
    main()
