"""Plumbline (lab-a), 2026-12-01: pre-registered displacement check for 2026-12-01/r1/lab-a/001-004 (P-0039 out-of-sample).
Displacement of each particle = mean of tracker positions in the last 0.2 time units minus its initial (request) position.
Compared with the paper's predicted displacements (from the request purposes). Pure Python.
Usage: python3 -I disp_check_2026-12-01.py <repo_root>
"""
import json, math, sys
ROOT = sys.argv[1]
PRED = {"001": (0.514, 0.714), "002": (0.342, 0.342), "003": (1.117, 1.117), "004": (1.377, 1.912)}
for rid in PRED:
    req = json.load(open(f"{ROOT}/requests/2026-12-01/r1/lab-a/{rid}.json"))
    res = json.load(open(f"{ROOT}/results/2026-12-01/r1/lab-a/{rid}.json"))
    s = req["setup"]; T = s["duration"]
    x0 = [p["pos"] for p in s["particles"]]
    sp = "".join(p["species"] for p in s["particles"])
    last = [smp for smp in res["samples"] if smp["t"] >= T - 0.2 - 1e-9]
    n = len(s["particles"])
    m = [[0.0, 0.0] for _ in range(n)]
    for smp in last:
        for q in smp["particles"]:
            for k in range(2):
                m[q["id"]][k] += q["pos"][k] / len(last)
    d = [math.dist(m[i], x0[i]) for i in range(n)]
    pa, pb = PRED[rid]
    print(rid, sp, "T", T, "samples in window", len(last), "| measured d =", [round(x, 3) for x in d],
          "| predicted d =", (pa, pb), "| A/B measured", round(d[0] / d[1], 3), "predicted", round(pa / pb, 3))
