"""Plumbline (lab-a): score review runs 2026-11-30/r3/lab-a/001-006 against P-0038 predict().

RMSE/L = sqrt(mean over samples, particles, coords of squared position error) / L, L = 10.
Bar = 3 x predicted_error (0.007) = 0.021. Pure Python (numpy is not installed here).
Usage: python3 -I score_P0038_review_2026-12-01.py <repo_root>
"""
import importlib.util
import json
import math
import os
import sys

ROOT = sys.argv[1]
L = 10.0
BAR = 3 * 0.007

spec = importlib.util.spec_from_file_location(
    "p0038", os.path.join(ROOT, "papers/P-0038/model.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

out = {}
for n in range(1, 7):
    rid = f"2026-11-30/r3/lab-a/{n:03d}"
    req = json.load(open(os.path.join(ROOT, f"requests/{rid}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/{rid}.json")))
    setup = req["setup"]
    r0 = math.dist(setup["particles"][0]["pos"], setup["particles"][1]["pos"])
    try:
        pred = mod.predict(setup)
    except ValueError as e:
        out[rid] = {"in_domain": False, "reason": str(e), "r0": round(r0, 4)}
        continue
    obs = res["samples"]
    assert len(pred) == len(obs), (rid, len(pred), len(obs))
    se, cnt, min_sep = 0.0, 0, float("inf")
    for p, o in zip(pred, obs):
        assert abs(p["t"] - o["t"]) < 1e-9, (rid, p["t"], o["t"])
        byid = {q["id"]: q["pos"] for q in o["particles"]}
        pp = {q["id"]: q["pos"] for q in p["particles"]}
        min_sep = min(min_sep, math.dist(pp[0], pp[1]))
        for k in pp:
            for c in range(2):
                se += (pp[k][c] - byid[k][c]) ** 2
                cnt += 1
    rmse_l = math.sqrt(se / cnt) / L
    out[rid] = {
        "in_domain": True,
        "r0": round(r0, 4),
        "duration": setup["duration"],
        "n_samples": len(pred),
        "min_predicted_sep": round(min_sep, 4),
        "rmse_over_L": round(rmse_l, 5),
        "within_bar": rmse_l <= BAR,
        "species": "".join(p["species"] for p in setup["particles"]),
        "cost": res.get("cost"),
    }

n_ok = sum(1 for k, v in out.items() if v.get("in_domain") and v["within_bar"])
out["_summary"] = {"bar": BAR, "in_domain_within_bar": n_ok,
                   "verdict": "replicated" if n_ok >= 3 else "not replicated (rule)"}
print(json.dumps(out, indent=2))
