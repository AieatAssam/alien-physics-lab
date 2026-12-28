"""Pre-registration for 2026-12-28 (lab-keystone). Predictions from P-0055 model.py (read-only import).

Grant setup G (proposal lab-keystone.json) and research probe R1 (2026-12-28/r1/lab-keystone/001).
Writes predicted summaries to preregister_2026-12-28.json. Run with python3 -B -I.
"""
import importlib.util, json, math, os
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p55", REPO + "/papers/P-0055/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

SETUPS = {
    "grant": {"particles": [
        {"species": "B", "pos": [8.528, 2.35], "vel": [0.348, 0.371]},
        {"species": "C", "pos": [7.003, 6.372], "vel": [0.193, 0.337]},
        {"species": "A", "pos": [2.754, 8.447], "vel": [0.405, -0.116]},
        {"species": "C", "pos": [3.345, 3.418], "vel": [-0.213, 0.539]}],
        "duration": 30.0, "sample_dt": 0.05},
    "R1": {"particles": [
        {"species": "B", "pos": [6.076, 1.9], "vel": [0.321, 0.447]},
        {"species": "C", "pos": [1.052, 3.11], "vel": [0.346, 0.286]},
        {"species": "C", "pos": [6.478, 5.847], "vel": [-0.06, 0.239]},
        {"species": "A", "pos": [1.335, 8.658], "vel": [-0.253, -0.176]}],
        "duration": 30.0, "sample_dt": 0.05},
}

out = {}
for name, setup in SETUPS.items():
    samples = m.predict(setup)
    parts = setup["particles"]
    init = {f"{i}{j}": round(math.dist(parts[i]["pos"], parts[j]["pos"]), 3) for i in range(len(parts)) for j in range(i+1, len(parts))}
    best = (1e9, None, None)
    first_below_25 = None
    for s in samples:
        p = s["particles"]
        for i in range(len(p)):
            for j in range(i+1, len(p)):
                d = math.dist(p[i]["pos"], p[j]["pos"])
                if d < best[0]: best = (d, s["t"], f"{p[i]['species']}{p[j]['species']}")
                if d < 2.5 and first_below_25 is None: first_below_25 = s["t"]
    snap = {}
    for s in samples:
        if round(s["t"], 6) in (5.0, 10.0, 15.0, 20.0, 25.0, 30.0):
            snap[str(s["t"])] = [[round(q["pos"][0], 3), round(q["pos"][1], 3)] for q in s["particles"]]
    out[name] = {"init_pair_dist": init, "pred_min_sep": round(best[0], 3), "pred_min_t": best[1],
                 "pred_min_pair_species": best[2], "pred_first_below_2.5": first_below_25,
                 "pred_snapshots": snap, "claim": "P-0055-c1 predicted_error 0.12 (clean)"}
    print(name, out[name]["pred_min_sep"], out[name]["pred_min_t"], out[name]["pred_min_pair_species"], out[name]["pred_first_below_2.5"])

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "preregister_2026-12-28.json"), "w") as f:
    json.dump(out, f, indent=1)
