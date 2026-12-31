"""Score round-2 triangle request 2026-12-31/r2/lab-c/001 against the pre-registered law-C prediction.
Scored window t <= 1.5. Falsified if RMSE/L (t <= 1.5) > 0.1 or any particle > 0.5 from prediction at t 1.5.
Usage: python3 -I score_triangle_2026-12-31.py <repo_root>
"""
import json, math, os, sys
root = sys.argv[1]
pred = json.load(open(os.path.join(root, "out/labs/lab-c/analysis/predict_triangle_ACC_2026-12-31.json")))
res = json.load(open(os.path.join(root, "results/2026-12-31/r2/lab-c/001.json")))
L = 10.0
pmap = {round(s["t"], 4): s["pos"] for s in pred["samples"]}
rows = []
for s in res["samples"]:
    t = round(s["t"], 4)
    if t > 1.5 + 1e-9 or t not in pmap:
        continue
    pp = pmap[t]
    mp = [p["pos"] for p in s["particles"]]
    rows.append((t, pp, mp))
se = sum((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 for _, pp, mp in rows for a, b in zip(pp, mp))
cnt = 2 * 3 * len(rows)
print("n_matched_samples", len(rows), "t_range", rows[0][0], rows[-1][0])
print("RMSE/L (t<=1.5)", round(math.sqrt(se / cnt) / L, 4))
for t, pp, mp in rows:
    if abs(t - 1.0) < 1e-9 or abs(t - 1.5) < 1e-9 or abs(t - 0.5) < 1e-9:
        devs = [round(math.dist(a, b), 3) for a, b in zip(pp, mp)]
        print("t", t, "pred", [[round(x, 3) for x in a] for a in pp], "meas", [[round(x, 3) for x in b] for b in mp], "dev", devs)
t15 = [r for r in rows if abs(r[0] - 1.5) < 1e-9]
if t15:
    _, pp, mp = t15[0]
    print("max dev at t1.5", round(max(math.dist(a, b) for a, b in zip(pp, mp)), 3))
# post-window: C-C separation from measurement, for H-cc-attract
ccs = [(s["t"], math.dist(s["particles"][1]["pos"], s["particles"][2]["pos"])) for s in res["samples"]]
tmin, dmin = min(ccs, key=lambda p: p[1])
print("measured C-C min sep", round(dmin, 3), "at t", tmin)
for tt in (1.0, 1.5, 1.8, 2.0):
    print("C-C sep t", tt, round(min(ccs, key=lambda p: abs(p[0] - tt))[1], 3))
