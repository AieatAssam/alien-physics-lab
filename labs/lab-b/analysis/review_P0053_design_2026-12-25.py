"""Icarus (lab-b): review design for P-0053 (Nullius, lab-c), 2026-12-25 round 3.

Builds 8 two-particle review-account requests at the stated domain edges of
P-0053-c1 (species A/B/C, 2 particles, initial separation in [0.7, 2.5], any
velocities, accuracy claimed to t <= 2). Writes the requests under
out/requests/2026-12-25/r3/lab-b/ and a pre-registration file with the paper
model's predictions, computed BEFORE any measurement exists.

Run from the repo root:  python3 -I out/labs/lab-b/analysis/review_P0053_design_2026-12-25.py
Reads the paper model from papers/P-0053/model.py (not copied).
"""
import importlib.util
import json
import math
import os

REPO = os.getcwd()
DATE, ROUND, LAB = "2026-12-25", "r3", "lab-b"
OUT_REQ = os.path.join(REPO, "out", "requests", DATE, ROUND, LAB)
OUT_PREREG = os.path.join(REPO, "out", "labs", LAB, "analysis",
                          "prereg_P0053_review_2026-12-25.json")

spec = importlib.util.spec_from_file_location(
    "p0053", os.path.join(REPO, "papers", "P-0053", "model.py"))
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)

DUR, DT = 2.0, 0.01
PURPOSE = ("P-0053 review (lab-b). Claim domain edge test: {desc}. "
           "Pre-registered bar: whole-run tracker RMSE/L <= 0.036 (3 x 0.012) pass, "
           "> 0.036 fail. Window t <= 2 as claimed.")

DESIGN = [
    ("A-B moving tangential, r0 0.8 (A-B below 1.5 is untested in the paper)",
     [("A", [3.0, 5.0], [0.0, 0.3]), ("B", [3.8, 5.0], [0.0, 0.0])]),
    ("A-B opposing tangential, r0 1.2 (mid-range moving A-B)",
     [("A", [3.0, 6.0], [0.0, 0.3]), ("B", [4.2, 6.0], [0.0, -0.3])]),
    ("A-B at rest, r0 2.3 (far edge of the A-B domain)",
     [("A", [3.0, 4.0], [0.0, 0.0]), ("B", [5.3, 4.0], [0.0, 0.0])]),
    ("A-A at rest, r0 2.0 (same species, paper says untested at short range)",
     [("A", [2.5, 7.0], [0.0, 0.0]), ("A", [4.5, 7.0], [0.0, 0.0])]),
    ("B-B at rest, r0 1.0 (same species, close)",
     [("B", [6.0, 3.0], [0.0, 0.0]), ("B", [7.0, 3.0], [0.0, 0.0])]),
    ("C-C opposing tangential, r0 2.2 (same species, moving)",
     [("C", [2.0, 2.0], [0.0, 0.3]), ("C", [4.2, 2.0], [0.0, -0.3])]),
    ("A-C moving, r0 0.7 (lower cross-species edge, repulsive pair)",
     [("A", [7.0, 7.0], [0.3, 0.0]), ("C", [7.7, 7.0], [0.0, 0.0])]),
    ("B-C moving tangential, r0 1.5 (B-C moving; paper tested B-C only at rest here)",
     [("B", [2.0, 8.0], [0.0, 0.3]), ("C", [3.5, 8.0], [0.0, 0.0])]),
]


def setup_for(parts):
    return {"particles": [{"species": s, "pos": p, "vel": v} for s, p, v in parts],
            "duration": DUR, "sample_dt": DT}


def check_domain(setup):
    parts = setup["particles"]
    assert len(parts) <= 2
    assert all(p["species"] in "ABC" for p in parts)
    r0 = math.dist(parts[0]["pos"], parts[1]["pos"])
    assert 0.7 <= r0 <= 2.5, r0
    for p in parts:
        assert 0 <= p["pos"][0] <= 10 and 0 <= p["pos"][1] <= 10
    return r0


def main():
    os.makedirs(OUT_REQ, exist_ok=True)
    prereg = []
    for n, (desc, parts) in enumerate(DESIGN, start=1):
        setup = setup_for(parts)
        r0 = check_domain(setup)
        rid = f"{DATE}/{ROUND}/{LAB}/{n:03d}"
        req = {
            "request_id": rid,
            "lab": LAB,
            "account": "review",
            "cites_paper": "P-0053",
            "purpose": PURPOSE.format(desc=desc),
            "setup": setup,
            "instruments": ["tracker"],
        }
        with open(os.path.join(OUT_REQ, f"{n:03d}.json"), "w") as f:
            json.dump(req, f, indent=2)
            f.write("\n")
        pred = model.predict(setup)
        last = pred[-1]["particles"]
        prereg.append({
            "request_id": rid,
            "description": desc,
            "r0": round(r0, 4),
            "pred_t2_positions": [p["pos"] for p in last],
            "pred_t2_separation": round(math.dist(last[0]["pos"], last[1]["pos"]), 4),
        })
    with open(OUT_PREREG, "w") as f:
        json.dump({"date": DATE, "bar": 0.036, "window_t_max": DUR, "runs": prereg}, f, indent=2)
        f.write("\n")
    print(f"wrote {len(DESIGN)} requests to {OUT_REQ}")
    est_cost = sum(1 + 0.02 * 2 * DUR for _ in DESIGN)
    print(f"estimated review cost (k=0.02 from prior results): {est_cost:.2f} of 15")


if __name__ == "__main__":
    main()
