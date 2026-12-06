"""Predictions recorded BEFORE the round-3 sub-5 A-B runs (2026-12-06/r3/lab-c/001-003) exist.

Uses P-0043's integrator and K table with K held at its r=5 value below 5 (its own clamp). P-0043's
predict() would refuse these inputs (initial separation outside [5,9]), so its internals are called directly.
Records predicted min separation and the time it occurs. Usage: python3 -I predict_sub5_AB_2026-12-06.py <repo_root>
"""
import importlib.util, json, math, os, sys
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p0043", os.path.join(root, "papers/P-0043/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
out = {}
for rid, d in [("001", 4.0), ("002", 3.5), ("003", 3.0)]:
    req = json.load(open(os.path.join(root, "out/requests/2026-12-06/r3/lab-c", rid + ".json")))
    pos = [p["pos"][:] for p in req["setup"]["particles"]]
    vel = [p["vel"][:] for p in req["setup"]["particles"]]
    sp = [p["species"] for p in req["setup"]["particles"]]
    h = 0.002; t = 0.0; best = (1e9, 0.0)
    for i in range(int(round(4.0 / 0.05))):
        target = round((i + 1) * 0.05, 9)
        while t < target - 1e-12:
            step = min(h, target - t)
            pos, vel = m._step(pos, vel, sp, step); t += step
        s = math.dist(pos[0], pos[1])
        if s < best[0]:
            best = (s, target)
    out[rid] = {"sep": d, "pred_min_sep": round(best[0], 3), "t_of_min": best[1]}
    print(rid, out[rid])
json.dump(out, open(os.path.join(root, "out/labs/lab-c/analysis/predictions_sub5_AB_2026-12-06.json"), "w"), indent=2)
