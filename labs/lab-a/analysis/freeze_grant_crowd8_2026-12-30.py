"""Freeze H1 (c_att 1, c_rep 1, RK4 H 0.001) prediction for the 2026-12-30 grant:
8 mixed particles (A,B,C,A,B,C,A,B) on a 3-spaced grid, small alternating velocities, T 10, dt 0.02."""
import json, math, sys
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis")
import sim2

SPEC = ["A", "B", "C", "A", "B", "C", "A", "B"]
POS = [[1.0, 2.0], [4.0, 2.0], [7.0, 2.0], [1.0, 5.0], [4.0, 5.0], [7.0, 5.0], [1.0, 8.0], [4.0, 8.0]]
VEL = [[0.3, 0.0], [-0.3, 0.0], [0.0, 0.3], [0.0, -0.3], [0.3, 0.0], [-0.3, 0.0], [0.0, 0.3], [0.0, -0.3]]
T, DT = 10.0, 0.02
parts = [{"species": s, "pos": p, "vel": v} for s, p, v in zip(SPEC, POS, VEL)]
n_samp = int(round(T / DT))
ts = [round(DT * k, 9) for k in range(1, n_samp + 1)]
setup = {"particles": parts, "duration": T, "_samples": [{"t": t} for t in ts]}
pred = sim2.predict(setup, {"mode": "H1", "c_att": 1.0, "c_rep": 1.0}, H=0.001)

def min_sep(pos):
    best = 1e9
    for i in range(len(pos)):
        for j in range(i + 1, len(pos)):
            best = min(best, math.dist(pos[i], pos[j]))
    return best

mins = {t: min_sep(pred[t]) for t in ts}
t_min = min(mins, key=mins.get)
out = {
    "law": "H1 c_att 1 c_rep 1, RK4 H 0.001 (frozen 2026-12-30)",
    "setup": {"particles": parts, "duration": T, "sample_dt": DT},
    "min_pair_sep_T10": round(mins[ts[-1]], 4),
    "global_min_pair_sep": round(mins[t_min], 4), "global_min_t": t_min,
    "min_sep_at_t": {str(t): round(mins[t], 4) for t in [1, 2, 3, 5, 7, 10]},
    "pred_positions_t10": [[round(x, 4) for x in p] for p in pred[ts[-1]]],
}
print(json.dumps(out, indent=1))
json.dump(out, open("/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-a/analysis/preds_grant_crowd8_2026-12-30.json", "w"), indent=1)
