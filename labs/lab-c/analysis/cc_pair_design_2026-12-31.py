"""Pre-registration for C-C pair-only tests and a triangle time series check.
Law C (pair-sum, s(r)K(r)/r^2.5, floor 0.5). Usage: python3 -I <this> <repo_root>"""
import json, math, os, sys
root = sys.argv[1]
src = open(os.path.join(root, "out/labs/lab-c/analysis/nbody_pairlaw_stdlib.py")).read().replace("\nmain()\n", "\n")
ns = {}; exec(compile(src, "nb", "exec"), ns)
K0 = ns["K"]; ns["K"] = lambda r: min(1.0, 0.39 + 0.30 * r) * K0(r)
simulate = ns["simulate"]
res = json.load(open(os.path.join(root, "results/2026-12-31/r2/lab-c/001.json")))
pred = json.load(open(os.path.join(root, "out/labs/lab-c/analysis/predict_triangle_ACC_2026-12-31.json")))
# triangle C-C separation: measured vs pre-registered prediction
pm = {round(s["t"], 4): s["pos"] for s in pred["samples"]}
print("triangle C-C sep, t: meas / pred")
for s in res["samples"]:
    t = round(s["t"], 4)
    if abs(t * 10 - round(t * 10)) < 1e-6 and t <= 2.0 + 1e-9 and t in pm:
        mc = math.dist(s["particles"][1]["pos"], s["particles"][2]["pos"])
        pc = math.dist(pm[t][1], pm[t][2])
        print(f"  {t:.1f}: {mc:.3f} / {pc:.3f}")
# pair-only C-C predictions under law C
designs = {"CC_rest_2.5": (2.5, 0.0), "CC_rest_3.5": (3.5, 0.0), "CC_tang_2.5_v0.3": (2.5, 0.3)}
out = {}
for name, (d, v) in designs.items():
    if v == 0.0:
        parts = [{"species": "C", "pos": [5 - d/2, 5], "vel": [0, 0]}, {"species": "C", "pos": [5 + d/2, 5], "vel": [0, 0]}]
    else:
        parts = [{"species": "C", "pos": [5 - d/2, 5], "vel": [0, v]}, {"species": "C", "pos": [5 + d/2, 5], "vel": [0, -v]}]
    traj = simulate(parts, 2.0, 0.02, h=0.001)
    seps = [(round(i * 0.02, 3), math.dist(p[0], p[1])) for i, p in enumerate(traj)]
    tmin, dmin = min(seps, key=lambda q: q[1])
    print(name, "pred min C-C sep", round(dmin, 3), "at t", tmin, " sep t=0.5,1.0,1.5:",
          [round(min(seps, key=lambda q: abs(q[0]-x))[1], 3) for x in (0.5, 1.0, 1.5)])
    out[name] = {"parts": parts, "pred_sep": seps}
json.dump(out, open(os.path.join(root, "out/labs/lab-c/analysis/cc_pair_prediction_2026-12-31.json"), "w"))
