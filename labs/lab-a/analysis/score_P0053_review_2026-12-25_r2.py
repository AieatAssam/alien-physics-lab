"""Score lab-a review runs (2026-12-25 r2, 011-020) against P-0053 model.py.

Metric: RMSE over all coordinates of predicted vs measured tracker positions, / chamber side (10).
Usage: python3 -I score_P0053_review_2026-12-25_r2.py <repo_root>
"""
import importlib.util
import json
import math
import os
import sys

root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p0053", os.path.join(root, "papers/P-0053/model.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

L = 10.0
DOM_SP = {"A", "B", "C"}
DOM_RMAX = 2
DOM_R = (0.7, 2.5)
BAR = 3 * 0.012


def in_domain(req):
    parts = req["setup"]["particles"]
    if any(p["species"] not in DOM_SP for p in parts):
        return False, "species"
    if len(parts) > DOM_RMAX:
        return False, "count"
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            d = math.dist(parts[i]["pos"], parts[j]["pos"])
            if not (DOM_R[0] - 1e-9 <= d <= DOM_R[1] + 1e-9):
                return False, "r=%.3f" % d
    return True, "ok"


def score(req_path, res_path):
    req = json.load(open(req_path))
    res = json.load(open(res_path))
    pred = mod.predict(req["setup"])
    pmap = {round(s["t"], 9): s for s in pred}
    se, n = 0.0, 0
    for s in res["samples"]:
        t = round(s["t"], 9)
        if t not in pmap:
            continue
        for mp, pp in zip(s["particles"], pmap[t]["particles"]):
            for k in range(2):
                se += (mp["pos"][k] - pp["pos"][k]) ** 2
                n += 1
    return math.sqrt(se / n) / L, n, res["cost"]


if __name__ == "__main__":
    ids = ["011", "012", "013", "014", "015", "016", "017", "018", "019", "020"]
    base = os.path.join(root, "requests/2026-12-25/r2/lab-a")
    rbase = os.path.join(root, "results/2026-12-25/r2/lab-a")
    for i in ids:
        req = json.load(open(os.path.join(base, i + ".json")))
        ok, why = in_domain(req)
        err, n, cost = score(os.path.join(base, i + ".json"), os.path.join(rbase, i + ".json"))
        verdict = "below bar" if err <= BAR else "ABOVE bar"
        print(f"{i} in_domain={ok}({why}) RMSE/L={err:.4f} n={n} cost={cost} {verdict} "
              f"BAR={BAR:.3f} bar_for_falsify=0.036")
