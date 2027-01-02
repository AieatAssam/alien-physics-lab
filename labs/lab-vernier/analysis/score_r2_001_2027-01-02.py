"""Score research run 2027-01-02/r2/lab-vernier/001 (grant layout, 8 mixed, T 12) against the pre-registered bars.
Predictor: charge-mass law (labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py, frozen).
Window = samples before the model's predicted minimum pair separation first drops below 1.0 (proxy for the
'fitted separation' in the pre-registration; disclosed). Metric = pre-registered per-coordinate pooled RMSE / L.
Also reports the official 2-D definition for comparison.
Usage: python3 -I score_r2_001_2027-01-02.py <repo_root>
"""
import importlib.util, itertools, json, math, os, sys
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("cm", os.path.join(root, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
req = json.load(open(os.path.join(root, "requests/2027-01-02/r2/lab-vernier/001.json")))
res = json.load(open(os.path.join(root, "results/2027-01-02/r2/lab-vernier/001.json")))
pred = mod.predict(req["setup"])
table = {round(s["t"], 9): {p["id"]: p["pos"] for p in s["particles"]} for s in pred}
def minsep(s):
    return min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"]) for i, j in itertools.combinations(range(len(s["particles"])), 2))
t_cut = None
for s in pred:
    if minsep(s) < 1.0:
        t_cut = s["t"]; break
print("predicted first sub-1 approach t =", t_cut)
sq_c = cnt_c = sq_2d = cnt_2d = 0.0
sq_all = cnt_all = 0.0
t_last = None
for s in res["samples"]:
    t = round(s["t"], 9)
    if t_cut is not None and t >= t_cut - 1e-9:
        continue
    t_last = t
    for p in s["particles"]:
        q = table[t][p["id"]]
        dx, dy = q[0] - p["pos"][0], q[1] - p["pos"][1]
        sq_c += dx * dx + dy * dy; cnt_c += 2
        sq_2d += dx * dx + dy * dy; cnt_2d += 1
print("window t in [0,", t_last, "], samples", cnt_2d)
print("per-coordinate pooled RMSE/L (pre-reg metric):", round(math.sqrt(sq_c / cnt_c) / 10, 4))
print("official 2-D RMSE/L:", round(math.sqrt(sq_2d / cnt_2d) / 10, 4))
# full run for context (no window)
sq = n = 0.0
for s in res["samples"]:
    t = round(s["t"], 9)
    for p in s["particles"]:
        q = table[t][p["id"]]
        sq += (q[0] - p["pos"][0]) ** 2 + (q[1] - p["pos"][1]) ** 2; n += 1
print("full-run 2-D RMSE/L (context):", round(math.sqrt(sq / n) / 10, 4))
