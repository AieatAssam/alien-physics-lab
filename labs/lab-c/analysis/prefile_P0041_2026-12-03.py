"""Pre-filing check for the P-0041 review (lab-c). No measured data is used.
For each candidate layout (in P-0041's domain by setup: species B, N in {3,4}, all pair separations
in [4.0, 7.1], at rest, T <= 3.0):
  - predict() accepted? (a refused run cannot be judged)
  - predicted minimum pair separation over the run (must stay above 2.5)
  - predicted discriminability: RMSE/L between predict() and the zero-force null (particles held
    still). The judged bar is 0.021, so a run needs this above 0.021 to tell the law from no interaction.
Run with python3 -I.
"""
import importlib.util, math, os, json

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p0041", os.path.join(REPO, "papers/P-0041/model.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
L = 10.0

def mk(points, T, dt):
    return {"particles": [{"species": "B", "pos": list(p), "vel": [0.0, 0.0]} for p in points],
            "duration": T, "sample_dt": dt}

# Scalene triangle: P0=(2,2), P1=(6,2) (side 4.0), P2 with |P2-P0|=5.5, |P2-P1|=7.0.
x0, y0 = 2.0, 2.0
d01, d02, d12 = 4.0, 5.5, 7.0
x2 = (d02**2 - d12**2 + d01**2) / (2 * d01) + x0 - 0  # distance from P0 along x
# Solve: P2 = (x, y) with (x-2)^2+(y-2)^2=5.5^2 and (x-6)^2+(y-2)^2=7^2
xs = (5.5**2 - 7.0**2 + 4.0**2 + 2.0**2 - 6.0**2 + 0) # placeholder, recomputed below
# Direct: subtract: (x-2)^2-(x-6)^2 = 30.25-49 -> 8x-32 = -18.75 -> x = 1.65625 + ... compute exactly
x = (30.25 - 49.0 + 36.0 - 4.0) / 8.0
y = 2.0 + math.sqrt(30.25 - (x - 2.0) ** 2)
tri_scalene = [(2.0, 2.0), (6.0, 2.0), (x, y)]

rh_c = (5.0, 5.0)
b = math.sqrt(16 - 4.0)  # half short diagonal 2.0; half long diagonal sqrt(12)
rhombus = [(rh_c[0] - 2.0, rh_c[1]), (rh_c[0] + 2.0, rh_c[1]),
           (rh_c[0], rh_c[1] + b), (rh_c[0], rh_c[1] - b)]

h = 7.1 * math.sqrt(3) / 2
tri71 = [(1.5, 1.5), (1.5 + 7.1, 1.5), (1.5 + 3.55, 1.5 + h)]
sq4 = [(3.0, 3.0), (7.0, 3.0), (7.0, 7.0), (3.0, 7.0)]
tri4 = [(3.0, 3.0), (7.0, 3.0), (5.0, 3.0 + 2 * math.sqrt(3))]  # side 4, top y = 6.46

CANDS = {
    "tri_side7.1": tri71,
    "rhombus_4.0_diag6.93": rhombus,
    "scalene_4.0_5.5_7.0": tri_scalene,
    "square_side4.0": sq4,
    "tri_side4.0": tri4,
}

for name, pts in CANDS.items():
    dists = [math.dist(pts[i], pts[j]) for i in range(len(pts)) for j in range(i + 1, len(pts))]
    inside = all(0 <= c <= L for p in pts for c in p)
    print("%s: pair range %.3f..%.3f, inside chamber %s" % (name, min(dists), max(dists), inside))
    for T in (3.0,):
        setup = mk(pts, T, 0.01)
        try:
            pred = m.predict(setup)
        except ValueError as e:
            print("   T=%.1f predict REFUSED: %s" % (T, e))
            continue
        mind = min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"])
                   for s in pred for i in range(len(pts)) for j in range(i + 1, len(pts)))
        se, cnt = 0.0, 0
        for s in pred:
            for k, p in enumerate(s["particles"]):
                dx = p["pos"][0] - pts[k][0]; dy = p["pos"][1] - pts[k][1]
                se += dx * dx + dy * dy; cnt += 2
        null_rmse_L = math.sqrt(se / cnt) / L
        cost = 1 + 0.02 * len(pts) * T
        print("   T=%.1f accepted; predicted min pair sep %.3f; null-vs-law RMSE/L %.4f (bar 0.021); cost %.2f" % (
            T, mind, null_rmse_L, cost))
