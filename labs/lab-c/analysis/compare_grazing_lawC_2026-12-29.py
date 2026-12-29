"""Compare observed grazing sweep separation (requests 2026-12-29/r2/lab-c/001-009) with law C.

Law C is re-simulated from the request's initial state (same integrator as make_requests_2026-12-29.py).
Prints observed vs predicted separation at t = 0.5, 1, 1.5, 2, 3, 4 and the observed first-pass
minimum (time before separation first exceeds 1.0 after the minimum).
Usage: python3 -I compare_grazing_lawC_2026-12-29.py <repo_root>
"""
import json
import math
import os
import sys

root = sys.argv[1]
src = open(os.path.join(root, "labs", "lab-c", "analysis", "make_requests_2026-12-29.py")).read()
ns = {}
exec(src[:src.index("def law_c_min_sep")].replace("ROOT = sys.argv[1]", "ROOT = '.'"), ns)
step = ns["step"]
TS = [0.5, 1.0, 1.5, 2.0, 3.0, 4.0]

for i in range(1, 10):
    r = f"{i:03d}"
    req = json.load(open(os.path.join(root, "requests", "2026-12-29", "r2", "lab-c", f"{r}.json")))
    res = json.load(open(os.path.join(root, "results", "2026-12-29", "r2", "lab-c", f"{r}.json")))
    parts = req["setup"]["particles"]
    sp = [p["species"] for p in parts]
    pos = [list(p["pos"]) for p in parts]
    vel = [list(p["vel"]) for p in parts]
    obs = {round(s["t"], 2): math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]) for s in res["samples"]}
    pred = {}
    k = 0
    best = (9, 0)
    while k < 4000:
        pos, vel = step(pos, vel, sp, 0.001)
        k += 1
        t = round(k * 0.001, 3)
        d = math.dist(pos[0], pos[1])
        if d < best[0]:
            best = (d, t)
        if k % 10 == 0:
            pred[round(t, 2)] = d
    row = []
    for t in TS:
        row.append(f"t{t}:obs {obs[round(t,2)]:.2f}/law {pred[round(t,2)]:.2f}")
    # observed first pass: min over t <= 2, time of min
    tmin_obs = min((t for t in obs if t <= 2.0), key=lambda t: obs[t])
    print(f"{r} {''.join(sp)} | obs first-pass min {obs[tmin_obs]:.3f} @t{tmin_obs} | "
          f"law C global min {best[0]:.3f} @t{best[1]} | " + "; ".join(row))
