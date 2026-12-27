"""Grant 2026-12-26 locality check (lab-b). Compares each pair baseline run (203-206 at T 4, 209-212 at T 30)
with the matching cell of the 8-body run (201 at T 4, 207 at T 30). Each baseline particle is matched to the
8-body particle with the nearest initial measured position; error is RMSE/L over matched samples (L = 10).
Run with: python3 -I grant_cells_2026-12-27.py
"""
import json
import math

R = "/home/runner/work/alien-physics-lab/alien-physics-lab/results/2026-12-26/r3/lab-b/%03d.json"


def load(i):
    return json.load(open(R % i))


def cell_cmp(big, base):
    b0 = base["samples"][0]["particles"]
    g0 = big["samples"][0]["particles"]
    match = {}
    for bp in b0:
        j = min(range(len(g0)), key=lambda k: math.dist(g0[k]["pos"], bp["pos"]))
        match[bp["id"]] = (j, math.dist(g0[j]["pos"], bp["pos"]))
    se, n = [], 0
    bt = {s["t"]: s for s in base["samples"]}
    for s in big["samples"]:
        if s["t"] not in bt:
            continue
        for bp in bt[s["t"]]["particles"]:
            j, _ = match[bp["id"]]
            gp = s["particles"][j]
            se.append(sum((gp["pos"][k] - bp["pos"][k]) ** 2 for k in range(2)))
            n += 1
    return math.sqrt(sum(se) / n) / 10.0, match


for big_i, bases, label in [(201, [203, 204, 205, 206], "T4"), (207, [209, 210, 211, 212], "T30")]:
    big = load(big_i)
    for b in bases:
        r, m = cell_cmp(big, load(b))
        print(label, "8body", big_i, "vs base", b, "cell RMSE/L=%.4f" % r,
              "match dists", [round(v[1], 3) for v in m.values()])
