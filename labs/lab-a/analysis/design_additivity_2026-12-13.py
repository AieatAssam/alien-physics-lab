"""Pre-registration (lab-a, 2026-12-13), written BEFORE data of requests 2026-12-13/r3/lab-a/005-008.
005-006: mixed triple A,B,C at the lab-c r1/003 layout (2026-12-12/r1/lab-c/003 positions/velocities),
         duration 10, dt 0.02. Pre-registered law: N-body K-table pair sum (triple_additivity_2026-12-13.py).
         Predicted RMSE/L over t<=10 from the law applied to lab-c's own data: 0.0062 (computed by that script).
         Reading: both repeats <= 0.010 -> pairwise summation holds for a mixed N=3 triple to t=10.
                  both repeats > 0.030 -> pairwise summation fails for mixed N=3 at short time (unresolved, not a claim).
007-008: isolated A-B pair, the lab-c r3/009 layout (duration 10, dt 0.02).
         Predicted RMSE/L over t<=10 from the K-table pair law applied to lab-c's data: 0.0882 (close approach, min sep ~0.10).
         Reading: both repeats >= 0.05 -> close-approach A-B failure replicates (the law is wrong at sep ~0.1-3).
                  both repeats <= 0.02 -> lab-c's isolated run is not reproduced; treat as one-off.
Run: python3 -I design_additivity_2026-12-13.py"""
import json, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
def load(p): return json.load(open(os.path.join(ROOT, p)))
tri = load("requests/2026-12-12/r1/lab-c/003.json")["setup"]["particles"]
ab = load("requests/2026-12-12/r3/lab-c/009.json")["setup"]["particles"]
def rq(parts, dur, dt, purpose):
    return {"setup": {"particles": parts, "duration": dur, "sample_dt": dt}, "purpose": purpose}
out = {
 "005": rq(tri, 10.0, 0.02, "Pairwise-additivity test (lab-a): mixed triple A,B,C at lab-c's r1/003 layout, T10, tracker. K-table pair sum predicts RMSE/L 0.006 over t<=10 (pre-registered reading in design_additivity_2026-12-13.py)."),
 "006": rq(tri, 10.0, 0.02, "Repeat of 005 (mixed triple A,B,C, lab-c r1/003 layout, T10)."),
 "007": rq(ab, 10.0, 0.02, "Isolated-pair replicate (lab-a): A-B pair from lab-c's r3/009 layout, T10, tracker. Law predicts RMSE/L 0.088 over t<=10 with a close approach to ~0.1."),
 "008": rq(ab, 10.0, 0.02, "Repeat of 007 (isolated A-B, lab-c r3/009 layout, T10)."),
}
d = os.path.join(ROOT, "out/requests/2026-12-13/r3/lab-a")
os.makedirs(d, exist_ok=True)
for n, body in out.items():
    req = {"request_id": f"2026-12-13/r3/lab-a/{n}", "lab": "lab-a", "account": "research",
           "purpose": body["purpose"], "setup": body["setup"], "instruments": ["tracker"]}
    cost = 1 + 0.02 * len(body["setup"]["particles"]) * body["setup"]["duration"]
    json.dump(req, open(os.path.join(d, f"{n}.json"), "w"), indent=1)
    print(n, "N", len(body["setup"]["particles"]), "cost", round(cost, 2))
