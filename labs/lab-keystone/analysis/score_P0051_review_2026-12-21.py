"""Score P-0051 predict() on lab-keystone review runs 2026-12-21/r1/lab-keystone 011-016.

Usage: python3 -I score_P0051_review_2026-12-21.py <repo_root>
Error = RMSE over (sample, particle, coordinate) between predict() and measured tracker positions, divided by L = 10.
Also reports the error before and after the first wall approach (within 0.5 of x or y in {0, 10}) and the min pair separation.
"""
import importlib.util
import json
import math
import os
import sys

root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p0051", os.path.join(root, "papers/P-0051/model.py"))
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)

L = 10.0
RUNS = ["011", "012", "013", "014", "015", "016"]
PRED_ERR = 0.03
BAR = 3 * PRED_ERR

out = {}
for rid in RUNS:
    req = json.load(open(os.path.join(root, f"requests/2026-12-21/r1/lab-keystone/{rid}.json")))
    res = json.load(open(os.path.join(root, f"results/2026-12-21/r1/lab-keystone/{rid}.json")))
    setup = req["setup"]
    sp = [p["species"] for p in setup["particles"]]
    init_sep = math.dist(setup["particles"][0]["pos"], setup["particles"][1]["pos"])
    pred = {round(s["t"], 9): s["particles"] for s in model.predict(setup)}

    sq_all, n_all = 0.0, 0
    sq_pre, n_pre = 0.0, 0
    sq_post, n_post = 0.0, 0
    first_wall_t = None
    min_sep = float("inf")
    for s in res["samples"]:
        t = round(s["t"], 9)
        meas = s["particles"]
        if t not in pred:
            continue
        pp = pred[t]
        near_wall = any(min(p["pos"][k], L - p["pos"][k]) < 0.5 for p in meas for k in (0, 1))
        if near_wall and first_wall_t is None:
            first_wall_t = t
        sep = math.dist(meas[0]["pos"], meas[1]["pos"])
        min_sep = min(min_sep, sep)
        for i in range(len(meas)):
            for k in (0, 1):
                d2 = (pp[i]["pos"][k] - meas[i]["pos"][k]) ** 2
                sq_all += d2
                n_all += 1
                if first_wall_t is None or t < first_wall_t:
                    sq_pre += d2
                    n_pre += 1
                else:
                    sq_post += d2
                    n_post += 1
    rmse_all = math.sqrt(sq_all / n_all) / L
    rmse_pre = math.sqrt(sq_pre / n_pre) / L if n_pre else float("nan")
    rmse_post = math.sqrt(sq_post / n_post) / L if n_post else float("nan")
    out[rid] = {
        "species": sp,
        "init_sep": round(init_sep, 3),
        "cost": res.get("cost"),
        "status": res.get("status"),
        "n_samples": len(res["samples"]),
        "rmse_over_L_full": round(rmse_all, 4),
        "rmse_over_L_pre_wall": round(rmse_pre, 4),
        "rmse_over_L_post_wall": round(rmse_post, 4),
        "first_wall_t": first_wall_t,
        "measured_min_sep": round(min_sep, 3),
        "within_bar_0.09": rmse_all <= BAR,
    }

print(json.dumps(out, indent=2))
n_in = sum(1 for r in out.values() if r["status"] == "ok")
n_ok = sum(1 for r in out.values() if r["rmse_over_L_full"] <= BAR)
n_fail = sum(1 for r in out.values() if r["rmse_over_L_full"] > BAR)
print(f"in-domain ok runs: {n_in}; error <= {BAR}: {n_ok}; error > {BAR}: {n_fail}")
