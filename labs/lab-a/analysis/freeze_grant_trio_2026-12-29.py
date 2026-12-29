"""Freeze H1 predictions for the 2026-12-29 grant setup (3 mixed moving, T 30, dt 0.02) before any result exists."""
import sys, math, json
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis")
import sim2

PARTS = [
    {"species": "C", "pos": [4.0, 5.0], "vel": [-0.2, 0.25]},
    {"species": "A", "pos": [7.5, 6.5], "vel": [0.35, -0.1]},
    {"species": "B", "pos": [5.5, 2.5], "vel": [0.1, 0.4]},
]
P = {"mode": "H1", "c_att": 1.0, "c_rep": 1.0}
T, DT = 30.0, 0.02
samples = [{"t": round(k * DT, 9)} for k in range(1, int(round(T / DT)) + 1)]
setup = {"particles": PARTS, "duration": T, "_samples": samples}
pred = sim2.predict(setup, P, H=0.001)
mind, wall, pmin_t = 1e9, 1e9, None
for t in sorted(pred):
    pos = pred[t]
    for i in range(3):
        wall = min(wall, pos[i][0], pos[i][1], 10 - pos[i][0], 10 - pos[i][1])
        for j in range(i + 1, 3):
            d = math.dist(pos[i], pos[j])
            if d < mind:
                mind, pmin_t = d, t
print("initial min pair", round(min(math.dist(PARTS[i]["pos"], PARTS[j]["pos"]) for i in range(3) for j in range(i+1,3)), 3))
print("predicted min pair over T30", round(mind, 3), "at t", pmin_t, "wall clearance", round(wall, 3))
out = {"law": "H1 c_att 1 c_rep 1, RK4 H 0.001", "setup": {"particles": PARTS, "duration": T, "sample_dt": DT},
       "pred": {str(t): pred[t] for t in sorted(pred) if abs(t * 100 - round(t * 100)) < 1e-6 and round(t * 100) % 50 == 0}}
json.dump(out, open("/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-a/analysis/preds_grant_2026-12-29.json", "w"), indent=1)
