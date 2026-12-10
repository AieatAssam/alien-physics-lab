"""Per-run diagnostics for P-0046 on lab-vernier B-B runs: min observed separation, error onset.
Run: python3 -I diag_p0046_2026-12-10.py"""
import importlib.util, json, math
import numpy as np

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p46", f"{ROOT}/papers/P-0046/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
RIDS = (["2026-11-30/r3/lab-vernier/002", "2026-11-30/r3/lab-vernier/007"]
        + [f"2026-12-10/r1/lab-vernier/{i:03d}" for i in range(11, 17)])
for rid in RIDS:
    rq = json.load(open(f"{ROOT}/requests/{rid}.json")); rs = json.load(open(f"{ROOT}/results/{rid}.json"))
    setup = rq["setup"]; pred = m.predict(setup); obs = rs["samples"]
    t = np.array([s["t"] for s in obs])
    so = np.array([math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]) for s in obs])
    sp = np.array([math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]) for s in pred])
    err = np.array([math.sqrt(np.mean((np.array([q["pos"] for q in pred[i]["particles"]])
                                       - np.array([q["pos"] for q in obs[i]["particles"]])) ** 2)) / 10
                    for i in range(len(obs))])
    bad = t[err > 0.021]
    print(rid, f"min_obs_sep={so.min():.2f}@t{t[so.argmin()]:.2f} max_obs_sep={so.max():.2f} "
               f"min_pred_sep={sp.min():.2f} max_err={err.max():.3f}@t{t[err.argmax()]:.2f} "
               f"first_err>bar_t={bad[0] if len(bad) else None}")
