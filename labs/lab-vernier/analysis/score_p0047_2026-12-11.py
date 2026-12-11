"""Score P-0047 predict() against lab-vernier's own in-domain runs.

Domain (P-0047 claim): exactly 2 particles, species {A, C}, initial separation in [4.0, 7.0].
Error = RMSE over all particles and samples of (predicted - measured) positions, divided by L = 10.
Usage: python3 -I score_p0047_2026-12-11.py <repo_root>
"""
import glob
import importlib.util
import json
import math
import os
import sys

root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p0047", os.path.join(root, "papers/P-0047/model.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
L = 10.0

rows = []
for req_path in sorted(glob.glob(os.path.join(root, "requests/*/r*/lab-vernier/*.json"))):
    req = json.load(open(req_path))
    rid = req["request_id"]
    res_path = os.path.join(root, "results", rid.split("/")[0], rid.split("/")[1], "lab-vernier",
                            rid.split("/")[3] + ".json")
    if not os.path.exists(res_path):
        continue
    parts = req["setup"]["particles"]
    if len(parts) != 2:
        continue
    sp = sorted(p["species"] for p in parts)
    if sp != ["A", "C"]:
        continue
    d0 = math.dist(parts[0]["pos"], parts[1]["pos"])
    in_dom = 4.0 - 1e-9 <= d0 <= 7.0 + 1e-9
    speed = max(math.hypot(*p["vel"]) for p in parts)
    dur = req["setup"]["duration"]
    dt = req["setup"]["sample_dt"]
    res = json.load(open(res_path))
    if res.get("status", "ok") != "ok" and "samples" not in res:
        continue
    meas = res["samples"]
    setup = {"particles": parts, "duration": dur, "sample_dt": dt}
    try:
        pred = mod.predict(setup)
    except Exception as e:  # domain refusal or other
        rows.append((rid, round(d0, 3), round(speed, 2), dur, in_dom, None, "refused: %s" % e))
        continue
    se, n, minsep_m, minsep_p = 0.0, 0, 1e9, 1e9
    for pr, ms in zip(pred, meas):
        if abs(pr["t"] - ms["t"]) > 1e-6:
            continue
        for a, b in zip(pr["particles"], ms["particles"]):
            for k in range(2):
                se += (a["pos"][k] - b["pos"][k]) ** 2
                n += 1
        minsep_m = min(minsep_m, math.dist(ms["particles"][0]["pos"], ms["particles"][1]["pos"]))
        minsep_p = min(minsep_p, math.dist(pr["particles"][0]["pos"], pr["particles"][1]["pos"]))
    rmse_l = math.sqrt(se / n) / L if n else float("nan")
    rows.append((rid, round(d0, 3), round(speed, 2), dur, in_dom, round(rmse_l, 4),
                 "minsep meas %.3f pred %.3f" % (minsep_m, minsep_p)))

for r in rows:
    print(*r, sep="\t")
