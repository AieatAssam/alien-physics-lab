"""Freeze H1 (c_att 1, c_rep 1, RK4 H 0.001) predictions for the 2026-12-29 grant: A-A, sep 3.0, tangential 0.3 each, T 6, dt 0.01."""
import sys, math, json
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis")
import sim2
PARTS = [{"species": "A", "pos": [3.5, 5.0], "vel": [0.0, 0.3]},
         {"species": "A", "pos": [6.5, 5.0], "vel": [0.0, -0.3]}]
T, DT = 6.0, 0.01
samples = [{"t": round(k * DT, 9)} for k in range(1, int(round(T / DT)) + 1)]
pred = sim2.predict({"particles": PARTS, "duration": T, "_samples": samples}, {"mode": "H1", "c_att": 1.0, "c_rep": 1.0}, H=0.001)
ts = sorted(pred)
sep = {round(t, 3): math.dist(pred[t][0], pred[t][1]) for t in ts}
print("first sep<1.0:", next((t for t in ts if math.dist(pred[t][0], pred[t][1]) < 1.0), None))
print("min sep:", round(min(sep.values()), 3), "at t", min(sep, key=sep.get))
print("sep at t=1,2,3,4,5,6:", [round(sep[round(float(k), 3)], 3) for k in range(1, 7)])
out = {"law": "H1 c_att 1 c_rep 1, RK4 H 0.001", "setup": {"particles": PARTS, "duration": T, "sample_dt": DT},
       "pred": {f"{t:.2f}": pred[t] for t in ts if round(t * 100) % 10 == 0}}
json.dump(out, open("/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-a/analysis/preds_grant_AA_encounter_2026-12-29.json", "w"), indent=1)
