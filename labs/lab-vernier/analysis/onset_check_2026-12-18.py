"""Onset check: does the frozen charge-mass model's first miss (RMSE/L > 0.02) follow the first
pair approach inside separation 1.0?  Runs over every 2026-12-15/r3 and 2026-12-16/r3 result of lab-vernier
that has a stored request. Read-only: writes nothing.
"""
import importlib.util
import json
import math
import os

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
MODEL_PATH = os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py")
L = 10.0
BAR = 0.02

spec = importlib.util.spec_from_file_location("cm", MODEL_PATH)
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)


def onset(day, rnd):
    res_dir = os.path.join(REPO, f"results/{day}/{rnd}/lab-vernier")
    req_dir = os.path.join(REPO, f"requests/{day}/{rnd}/lab-vernier")
    for fn in sorted(os.listdir(res_dir)):
        rq = os.path.join(req_dir, fn)
        if not os.path.exists(rq):
            continue
        req = json.load(open(rq))
        res = json.load(open(os.path.join(res_dir, fn)))
        if res.get("status") != "ok":
            continue
        pred = cm.predict(req["setup"])
        k = len(req["setup"]["particles"])
        first_sub1 = None
        first_miss = None
        for p, m in zip(pred, res["samples"]):
            ps = m["particles"]
            if k > 1:
                ms = min(math.dist(ps[i]["pos"], ps[j]["pos"]) for i in range(k) for j in range(i + 1, k))
                if ms < 1.0 and first_sub1 is None:
                    first_sub1 = m["t"]
            se, c = 0.0, 0
            for a, b in zip(p["particles"], ps):
                for d in range(2):
                    se += (a["pos"][d] - b["pos"][d]) ** 2
                    c += 1
            if first_miss is None and math.sqrt(se / c) / L > BAR:
                first_miss = m["t"]
        species = "".join(p["species"] for p in req["setup"]["particles"])
        print(f"{day}/{rnd}/{fn[:-5]} n={k} {species} T={req['setup']['duration']} "
              f"first_sub1={first_sub1} first_miss={first_miss}")


if __name__ == "__main__":
    onset("2026-12-15", "r3")
    onset("2026-12-16", "r3")
