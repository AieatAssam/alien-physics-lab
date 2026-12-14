"""Score lab-b review runs (r2/002..008) against P-0049 predict(), as the paper's own code would predict.

Usage: python3 -I score_P0049_review_2026-12-14.py <repo_root>
RMSE/L = sqrt(mean over samples and particles of squared position error) / L, L = 10.
"""
import importlib.util
import json
import math
import os
import sys

root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p0049", os.path.join(root, "papers/P-0049/model.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
L = 10.0
REQ_DIR = os.path.join(root, "requests/2026-12-14/r2/lab-b")
RES_DIR = os.path.join(root, "results/2026-12-14/r2/lab-b")

for n in range(2, 9):
    name = "%03d.json" % n
    req = json.load(open(os.path.join(REQ_DIR, name)))
    res = json.load(open(os.path.join(RES_DIR, name)))
    setup = req["setup"]
    parts = setup["particles"]
    r0 = math.dist(parts[0]["pos"], parts[1]["pos"])
    in_dom = (
        all(p["species"] in ("A", "C") for p in parts)
        and len(parts) <= 2
        and 4.0 - 1e-3 <= r0 <= 7.0 + 1e-3
    )
    pred = mod.predict(setup)
    pred_by_t = {round(s["t"], 9): s for s in pred}
    se, cnt = 0.0, 0
    per_t = []
    mind, tmin = float("inf"), None
    for s in res["samples"]:
        ps = s["particles"]
        d = math.dist(ps[0]["pos"], ps[1]["pos"])
        if d < mind:
            mind, tmin = d, s["t"]
        p = pred_by_t.get(round(s["t"], 9))
        if p is None:
            continue
        e2 = 0.0
        for obs in ps:
            i = obs["id"]
            q = p["particles"][i]["pos"]
            e2 += (q[0] - obs["pos"][0]) ** 2 + (q[1] - obs["pos"][1]) ** 2
        se += e2
        cnt += 2 * len(ps)
        per_t.append((s["t"], math.sqrt(e2 / (2 * len(ps))) / L))
    rmse = math.sqrt(se / cnt) / L
    bar = 3 * 0.35
    print(
        "%s sp=%s r0=%.3f T=%g in_dom=%s RMSE/L=%.4f  (bar<=%.2f: %s)  minsep=%.3f at t=%.2f"
        % (
            req["request_id"],
            "".join(p["species"] for p in parts),
            r0,
            setup["duration"],
            in_dom,
            rmse,
            bar,
            "PASS" if rmse <= bar else "FAIL",
            mind,
            tmin,
        )
    )
    for t_probe in (1.0, 2.0, 5.0, 10.0, 15.0, 20.0, 25.0, 30.0):
        near = min(per_t, key=lambda x: abs(x[0] - t_probe)) if per_t else None
        if near and abs(near[0] - t_probe) < 0.02:
            print("    t=%5.2f  err/L=%.4f" % (near[0], near[1]))
