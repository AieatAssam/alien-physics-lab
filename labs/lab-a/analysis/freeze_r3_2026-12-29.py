"""Freeze H1 (c_att 1, c_rep 1, RK4 H 0.001) predictions for the 2026-12-29 round-3 research runs.
Run 005: A-B attractive pair, moving, sep 3.6, T 30.   Run 008: A-C repulsive pair, moving, sep 3.0, T 30.
Runs 006/007 (A-A close pass, T 6) reuse labs/lab-a/analysis/preds_grant_AA_encounter_2026-12-29.json (frozen earlier).
"""
import sys, math, json
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis")
import sim2
OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-a/analysis/preds_r3_2026-12-29.json"
RUNS = {
    "005": {"particles": [{"species": "A", "pos": [3.5, 4.0], "vel": [0.5, 0.0]},
                          {"species": "B", "pos": [6.5, 6.0], "vel": [-0.3, 0.2]}], "T": 30.0, "dt": 0.02},
    "008": {"particles": [{"species": "A", "pos": [3.0, 3.0], "vel": [0.0, 0.4]},
                          {"species": "C", "pos": [6.0, 3.0], "vel": [0.0, -0.4]}], "T": 30.0, "dt": 0.02},
}
out = {}
for k, r in RUNS.items():
    samples = [{"t": round(i * r["dt"], 9)} for i in range(1, int(round(r["T"] / r["dt"])) + 1)]
    pred = sim2.predict({"particles": r["particles"], "_samples": samples}, {"mode": "H1", "c_att": 1.0, "c_rep": 1.0}, H=0.001)
    ts = sorted(pred)
    seps = {t: math.dist(pred[t][0], pred[t][1]) for t in ts}
    print(k, "initial sep", round(seps[ts[0]], 3), "min sep", round(min(seps.values()), 3), "at t", min(seps, key=seps.get),
          "sep at t=5,10,20,30:", [round(seps[round(x, 3)], 3) for x in (5.0, 10.0, 20.0, 30.0)])
    out[k] = {"setup": {"particles": r["particles"], "duration": r["T"], "sample_dt": r["dt"]},
              "pred": {f"{t:.2f}": pred[t] for t in ts}}
json.dump(out, open(OUT, "w"))
print("wrote", OUT)
