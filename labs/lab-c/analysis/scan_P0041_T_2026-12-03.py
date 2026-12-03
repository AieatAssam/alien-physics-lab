"""Pre-filing scan (no measured data): for each edge layout, the largest duration on a 0.25 grid at
which P-0041 predict() accepts the run, and the null-vs-law RMSE/L there (must exceed 0.021 to be powered).
Run with python3 -I."""
import importlib.util, math, os, sys
sys.argv = [sys.argv[0]]
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p0041", os.path.join(REPO, "papers/P-0041/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L = 10.0
h = 7.1 * math.sqrt(3) / 2
x = (30.25 - 49.0 + 36.0 - 4.0) / 8.0
y = 2.0 + math.sqrt(30.25 - (x - 2.0) ** 2)
c = (5.0, 5.0); b = math.sqrt(12.0)
CANDS = {
    "tri_side7.1": [(1.5, 1.5), (8.6, 1.5), (5.05, 1.5 + h)],
    "rhombus_4.0_diag6.93": [(3, 5), (7, 5), (5, 5 + b), (5, 5 - b)],
    "scalene_4.0_5.5_7.0": [(2, 2), (6, 2), (x, y)],
    "square_side4.0": [(3, 3), (7, 3), (7, 7), (3, 7)],
    "tri_side4.0": [(3, 3), (7, 3), (5, 3 + 2 * math.sqrt(3))],
    "tri_side5.0": [(2.5, 2.5), (7.5, 2.5), (5.0, 2.5 + 2.5 * math.sqrt(3))],
    "square_side5.0": [(2.5, 2.5), (7.5, 2.5), (7.5, 7.5), (2.5, 7.5)],
}
for name, pts in CANDS.items():
    best = None
    for k in range(1, 13):
        T = 0.25 * k
        setup = {"particles": [{"species": "B", "pos": list(p), "vel": [0.0, 0.0]} for p in pts],
                 "duration": T, "sample_dt": 0.01}
        try:
            pred = m.predict(setup)
        except ValueError:
            break
        se, cnt = 0.0, 0
        for s in pred:
            for kk, p in enumerate(s["particles"]):
                dx = p["pos"][0] - pts[kk][0]; dy = p["pos"][1] - pts[kk][1]
                se += dx * dx + dy * dy; cnt += 2
        best = (T, math.sqrt(se / cnt) / L, min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"]) for s in pred for i in range(len(pts)) for j in range(i + 1, len(pts))))
    if best is None:
        print("%-22s refused even at T=0.25" % name)
    else:
        print("%-22s max accepted T %.2f  null-vs-law RMSE/L %.4f  min pred sep %.3f" % (name, best[0], best[1], best[2]))
