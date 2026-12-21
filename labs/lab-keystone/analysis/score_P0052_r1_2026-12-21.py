"""Score P-0052 predict() on lab-keystone research runs 2026-12-21/r1/lab-keystone 001-010 (pre-registered out-of-sample check).

Usage: python3 -I score_P0052_r1_2026-12-21.py <repo_root>
Error = RMSE over (sample, particle, coordinate) / L = 10. Clean = no measured pair within 2.5 at any sample.
Criteria: c2 (all in-domain) <= 0.4; c1 (clean runs) <= 0.12.
"""
import importlib.util
import json
import math
import os
import sys

root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p0052", os.path.join(root, "papers/P-0052/model.py"))
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)
L = 10.0
rows = []
for n in range(1, 11):
    rid = f"{n:03d}"
    req = json.load(open(os.path.join(root, f"requests/2026-12-21/r1/lab-keystone/{rid}.json")))
    res = json.load(open(os.path.join(root, f"results/2026-12-21/r1/lab-keystone/{rid}.json")))
    if res.get("status") != "ok":
        rows.append((rid, "status " + str(res.get("status")), None, None, None))
        continue
    setup = req["setup"]
    pred = {round(s["t"], 9): s["particles"] for s in model.predict(setup)}
    sq, nn, min_sep = 0.0, 0, float("inf")
    for s in res["samples"]:
        t = round(s["t"], 9)
        meas = s["particles"]
        for a in range(len(meas)):
            for b in range(a + 1, len(meas)):
                min_sep = min(min_sep, math.dist(meas[a]["pos"], meas[b]["pos"]))
        if t not in pred:
            continue
        for i, p in enumerate(meas):
            for k in (0, 1):
                sq += (pred[t][i]["pos"][k] - p["pos"][k]) ** 2
                nn += 1
    err = math.sqrt(sq / nn) / L
    sp = "".join(p["species"] for p in setup["particles"])
    rows.append((rid, sp, round(err, 4), round(min_sep, 3), "clean" if min_sep >= 2.5 else "contact"))

for r in rows:
    print(r)
clean = [r for r in rows if r[4] == "clean"]
allok = [r for r in rows if r[2] is not None]
print("c2 (all in-domain) max:", max(r[2] for r in allok), " pass<=0.4:", all(r[2] <= 0.4 for r in allok))
if clean:
    print("c1 clean runs:", len(clean), " max:", max(r[2] for r in clean), " pass<=0.12:", all(r[2] <= 0.12 for r in clean))
else:
    print("c1: no clean runs")
