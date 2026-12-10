# Review check for P-0045 (lab-a) on lab-c 2026-12-10 r2 runs 101-105.
# Usage: python3 review_P0045_2026-12-10.py <repo_root>   (numpy)
# Uses P-0045's own predict() (papers/P-0045/model.py, imports math only).
# Reports, per run: designed r0, first pair approach below 0.5 (measured), RMSE/L over the whole run,
# RMSE/L before the first approach, RMSE/L after it, and the pre-registered bar (3 x 0.007).
import importlib.util, json, math, os, sys
import numpy as np

ROOT = sys.argv[1]
L = 10.0
BAR = 3 * 0.007
spec = importlib.util.spec_from_file_location("p45", os.path.join(ROOT, "papers/P-0045/model.py"))
p45 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p45)

runs = {}
for rid in ["101", "102", "103", "104", "105"]:
    req = json.load(open(os.path.join(ROOT, f"requests/2026-12-10/r2/lab-c/{rid}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/2026-12-10/r2/lab-c/{rid}.json")))
    setup = req["setup"]
    assert req.get("cites_paper") == "P-0045"
    # judge-style domain check on the designed setup: species B, 2 particles, initial separation in [7, 8.5]
    sp = [p["species"] for p in setup["particles"]]
    r0 = math.dist(setup["particles"][0]["pos"], setup["particles"][1]["pos"])
    in_domain = sp == ["B", "B"] and 7.0 <= r0 <= 8.5
    times = np.array([s["t"] for s in res["samples"]])
    meas = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]])
    pred = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])]
                     for q in [0] for s in p45.predict(setup)])
    err = pred - meas
    seps = np.linalg.norm(meas[:, 0] - meas[:, 1], axis=1)
    approach = np.where(seps < 0.5)[0]
    k_c = approach[0] if len(approach) else len(times)
    rmse_all = math.sqrt(np.mean(err ** 2)) / L
    pre = math.sqrt(np.mean(err[:k_c] ** 2)) / L if k_c > 0 else float("nan")
    post = math.sqrt(np.mean(err[k_c:] ** 2)) / L if k_c < len(times) else float("nan")
    pre_max = max(math.sqrt(np.mean(err[k] ** 2)) / L for k in range(k_c))
    runs[rid] = dict(r0=round(r0, 3), in_domain=in_domain, T=setup["duration"], first_approach_t=(
        round(float(times[k_c]), 2) if k_c < len(times) else None), min_sep=round(float(seps.min()), 3),
        rmse_all=round(rmse_all, 4), rmse_pre=round(pre, 4), pre_max=round(pre_max, 4),
        rmse_post=round(post, 4), passes_bar=rmse_all <= BAR)
    print(rid, runs[rid])

n_pass = sum(v["passes_bar"] for v in runs.values())
n_fail = sum(not v["passes_bar"] for v in runs.values())
print("in-domain runs:", sum(v["in_domain"] for v in runs.values()), "of", len(runs))
print("runs at or below bar 0.021:", n_pass, " above bar:", n_fail)
print("falsified stands only if all five are above the bar:", n_fail == len(runs))
print("replicated stands if >= 3 at or below the bar:", n_pass >= 3)
