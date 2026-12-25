"""Pre-registration for round 3 (2026-12-25): does P-0052's pair law hold below separation 5?

Writes:
  - out/requests/2026-12-25/r3/lab-keystone/NNN.json  (research account, 10 two-body runs)
  - out/labs/lab-keystone/analysis/prereg_lowr_2026-12-25.json  (model predictions, written BEFORE results)

Model: papers/P-0052/model.py, imported by file path with its domain guard lifted
(DOM_LO=2.0, DOM_HI=20.0) so it can predict r0 = 3.5 and 4.5. Nothing else is changed.
Run with: python3 -B -I prereg_lowr_2026-12-25.py
"""
import importlib.util
import json
import math
import os

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
MODEL = os.path.join(REPO, "papers", "P-0052", "model.py")
OUT_REQ = os.path.join(REPO, "out", "requests", "2026-12-25", "r3", "lab-keystone")
OUT_PRE = os.path.join(REPO, "out", "labs", "lab-keystone", "analysis", "prereg_lowr_2026-12-25.json")

spec = importlib.util.spec_from_file_location("p0052", MODEL)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.DOM_LO, m.DOM_HI, m.N_MAX = 2.0, 20.0, 8  # guard lift for the probe only

PAIRS = [("A", "A"), ("A", "B"), ("A", "C"), ("B", "C"), ("C", "C")]
SEPS = [3.5, 4.5]
DURATION = 10.0
SAMPLE_DT = 0.05
Y = 5.0


def setup_for(sa, sb, r0):
    x0 = 5.0 - r0 / 2
    return {
        "particles": [
            {"species": sa, "pos": [x0, Y], "vel": [0.0, 0.0]},
            {"species": sb, "pos": [x0 + r0, Y], "vel": [0.0, 0.0]},
        ],
        "duration": DURATION,
        "sample_dt": SAMPLE_DT,
    }


def main():
    runs = []
    for r0 in SEPS:
        for sa, sb in PAIRS:
            runs.append((sa, sb, r0, setup_for(sa, sb, r0)))

    os.makedirs(OUT_REQ, exist_ok=True)
    os.makedirs(os.path.dirname(OUT_PRE), exist_ok=True)

    pre = []
    for idx, (sa, sb, r0, setup) in enumerate(runs, start=1):
        req_id = f"2026-12-25/r3/lab-keystone/{idx:03d}"
        purpose = (
            f"P-0052 low-r probe (pre-registered): {sa}-{sb} pair at rest, initial separation {r0}, "
            f"T {DURATION:g}. Tests whether the pair law holds below the claim's r_range floor of 5."
        )
        req = {
            "request_id": req_id,
            "lab": "lab-keystone",
            "account": "research",
            "purpose": purpose,
            "setup": setup,
            "instruments": ["tracker", "census"],
        }
        with open(os.path.join(OUT_REQ, f"{idx:03d}.json"), "w") as f:
            json.dump(req, f, indent=2)
            f.write("\n")

        samples = m.predict(setup)
        seps = []
        for s in samples:
            p0, p1 = s["particles"][0]["pos"], s["particles"][1]["pos"]
            seps.append(math.dist(p0, p1))
        min_sep = min(seps)
        t_first_25 = next((s["t"] for s, d in zip(samples, seps) if d < 2.5), None)
        t_first_20 = next((s["t"] for s, d in zip(samples, seps) if d < 2.0), None)
        pre.append({
            "request_id": req_id,
            "pair": f"{sa}-{sb}",
            "r0": r0,
            "duration": DURATION,
            "pred_min_sep": round(min_sep, 4),
            "pred_first_t_below_2.5": t_first_25,
            "pred_first_t_below_2.0": t_first_20,
            "pred_sep_t1": round(seps[int(round(1.0 / SAMPLE_DT))], 4),
            "pred_sep_t2": round(seps[int(round(2.0 / SAMPLE_DT))], 4),
        })

    with open(OUT_PRE, "w") as f:
        json.dump({
            "date": "2026-12-25",
            "round": 3,
            "model": "papers/P-0052/model.py with DOM_LO=2.0, DOM_HI=20.0, N_MAX=8 (probe only)",
            "rule": {
                "bar_t_le_2": "3 x 0.012 = 0.036 RMSE/L over t <= 2 for the pair to be 'holds below 5'",
                "bar_clean_full": "0.12 RMSE/L over the full run for a run whose measured min sep stays >= 2.5",
                "contact": "runs with measured min sep < 2.5 are reported as contact; no bar is set",
            },
            "predictions": pre,
        }, f, indent=2)
        f.write("\n")

    for row in pre:
        print(row)


if __name__ == "__main__":
    main()
