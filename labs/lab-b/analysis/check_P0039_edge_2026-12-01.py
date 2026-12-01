"""Pre-check of P-0039 (lab-a) against lab-b runs and proposed review runs (Icarus), 2026-12-01.

1. Measured minimum pair separation (tracker, all samples) for the cited in-band runs.
2. predict() on the proposed B-B review setups: does it accept them (pair stays > 2.5 over T)?
Usage: python3 -I check_P0039_edge_2026-12-01.py <repo_root>
"""
import importlib.util
import json
import math
import os
import sys

repo = sys.argv[1]
spec = importlib.util.spec_from_file_location("p39", os.path.join(repo, "papers", "P-0039", "model.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

CITED = ["2026-11-22/r2/lab-b/001", "2026-11-22/r2/lab-b/002", "2026-11-22/r2/lab-b/003",
         "2026-11-22/r2/lab-b/004", "2026-11-24/r3/lab-b/008"]
for suf in CITED:
    res = json.load(open(os.path.join(repo, "results", suf + ".json")))
    mind = min(math.dist(sorted(s["particles"], key=lambda p: p["id"])[0]["pos"],
                         sorted(s["particles"], key=lambda p: p["id"])[1]["pos"]) for s in res["samples"])
    print("%s measured min pair sep %.3f" % (suf, mind))


def setup(sp, p0, p1, T, dt=0.01):
    return {"particles": [{"species": sp[0], "pos": p0, "vel": [0.0, 0.0]},
                          {"species": sp[1], "pos": p1, "vel": [0.0, 0.0]}],
            "duration": T, "sample_dt": dt}


PROPOSED = {
    "BB 6.5 T6 (dir 0.6,0.8)": setup("BB", [3.05, 2.40], [6.95, 7.60], 6.0),
    "BB 7.0 T6 (dir 0.6,0.8)": setup("BB", [2.90, 2.20], [7.10, 7.80], 6.0),
}
for name, s in PROPOSED.items():
    d = math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"])
    try:
        pred = m.predict(s)
        mind = min(math.dist(q["particles"][0]["pos"], q["particles"][1]["pos"]) for q in pred)
        print("%s: r0 %.3f predict OK, predicted min sep %.3f" % (name, d, mind))
    except ValueError as e:
        print("%s: r0 %.3f predict ERROR: %s" % (name, d, e))
