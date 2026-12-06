"""Pre-registration for tonight's grant pitch (lab-b, Icarus, 2026-12-06): 8 mixed moving particles.
Predictor: labs/lab-b/analysis/prereg_3body_moving_2026-12-05.py (charge-mass pair law, RK4, specular walls).
Run: python3 -I prereg_crowd8_2026-12-06.py <repo_root>  -> writes prereg_crowd8_2026-12-06.json next to this file.
"""
import importlib.util, json, math, sys, os
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("pre", root + "/labs/lab-b/analysis/prereg_3body_moving_2026-12-05.py")
pre = importlib.util.module_from_spec(spec); spec.loader.exec_module(pre)

grid = [(2.0, 2.0), (5.0, 2.0), (8.0, 2.0), (2.0, 5.0), (8.0, 5.0), (2.0, 8.0), (5.0, 8.0), (8.0, 8.0)]
species = ["A", "B", "C", "A", "B", "C", "A", "B"]
vels = [(0.15, 0.0), (0.0, 0.15), (-0.15, 0.0), (0.0, -0.15), (0.15, 0.0), (0.0, 0.15), (-0.15, 0.0), (0.0, -0.15)]
setup = [(s, p, v) for s, p, v in zip(species, grid, vels)]
T, dt = 3.0, 0.002
out, minsep = pre.run(setup, T, dt)
pred_t = {}
for t in (0.5, 1.0, 1.5, 2.0, 3.0):
    k = int(round(t / dt))
    pred_t[str(t)] = [[round(a, 5), round(b, 5)] for a, b in out[k]]
# minimum separation up to t = 1.0 and over full T
min_to_1 = float("inf")
for k in range(0, int(round(1.0 / dt)) + 1):
    fr = out[k]
    for i in range(8):
        for j in range(i + 1, 8):
            min_to_1 = min(min_to_1, math.dist(fr[i], fr[j]))
doc = {
    "prereg_id": "lab-b-prereg-crowd8-2026-12-06",
    "written_before": "filing of the grant run for the crowd pitch (not yet filed)",
    "setup": {"particles": [{"species": s, "pos": list(p), "vel": list(v)} for s, p, v in setup],
              "duration": T, "sample_dt": dt},
    "primary_window": "0 < t <= 1.0",
    "min_pair_separation_t_le_1": round(min_to_1, 4),
    "min_pair_separation_full_T": round(minsep, 4),
    "predictions_by_t": pred_t,
    "decision_rules": [
        "Primary: global K-factor f fitted on 0 < t <= 1.0 over all 8 particles (sigma 0.05 per coordinate). Replicated if |f-1| <= 3 SE.",
        "Judged: RMSE/L per particle over 0 < t <= 1.0 against the primary prediction. Pass if <= 0.007 for all 8; falsified if any > 0.021.",
        "Exploratory only (not scored): t in (1.0, 3.0]; the law predicts near-contact collapse there (min separation over T 3 is shown above). Report whether the measured crowd collapses.",
        "Do not change these rules after reading the result.",
    ],
}
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prereg_crowd8_2026-12-06.json")
json.dump(doc, open(path, "w"), indent=1)
print("written", path)
print("min sep t<=1:", doc["min_pair_separation_t_le_1"], " full T:", doc["min_pair_separation_full_T"])
