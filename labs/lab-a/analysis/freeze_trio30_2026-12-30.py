"""Freeze H1 (c_att 1, c_rep 1, RK4 H 0.001) predictions for 2026-12-30 round-2 runs:
001 = 8-body grid crowd (grant design, T10); 002/003 = round-3 trio (2026-12-29 r3/005) at T30; 004 = A-B attractive pair (r3/001 setup) repeat at T30.
Frozen before any new result exists."""
import json, math, sys
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis")
import sim2
R = "/home/runner/work/alien-physics-lab/alien-physics-lab/requests/2026-12-29/r3/lab-a/"
OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-a/analysis/preds_r2_2026-12-30.json"
trio = json.load(open(R + "005.json"))["setup"]["particles"]
pair = json.load(open(R + "001.json"))["setup"]["particles"]
RUNS = {
    "trio30": {"particles": trio, "T": 30.0, "dt": 0.02},
    "ab30": {"particles": pair, "T": 30.0, "dt": 0.02},
}
def min_sep(pos):
    return min(math.dist(pos[i], pos[j]) for i in range(len(pos)) for j in range(i + 1, len(pos)))
out = {}
for k, r in RUNS.items():
    ts = [round(r["dt"] * i, 9) for i in range(1, int(round(r["T"] / r["dt"])) + 1)]
    pred = sim2.predict({"particles": r["particles"], "_samples": [{"t": t} for t in ts]},
                        {"mode": "H1", "c_att": 1.0, "c_rep": 1.0}, H=0.001)
    mins = {t: min_sep(pred[t]) for t in ts}
    tm = min(mins, key=mins.get)
    print(k, "min sep", round(mins[tm], 3), "at t", tm, "end min sep", round(mins[ts[-1]], 3))
    out[k] = {"setup": {"particles": r["particles"], "duration": r["T"], "sample_dt": r["dt"]},
              "pred": {f"{t:.2f}": pred[t] for t in ts[::50]}}
json.dump(out, open(OUT, "w"))
