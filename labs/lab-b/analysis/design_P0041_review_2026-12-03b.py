"""Second design pass for the P-0041 review (lab-b, 2026-12-03). Same method as design_P0041_review_2026-12-03.py.
Usage: python3 -I design_P0041_review_2026-12-03b.py <repo_root>
"""
import importlib.util, math, sys
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p0041", root + "/papers/P-0041/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L = 10.0

def run(name, pos, T, dt=0.0015):
    s = {"particles": [{"species": "B", "pos": p, "vel": [0.0, 0.0]} for p in pos], "duration": T, "sample_dt": dt}
    d0 = [math.dist(pos[i], pos[j]) for i in range(len(pos)) for j in range(i + 1, len(pos))]
    try:
        S = m.predict(s)
    except ValueError as e:
        print(f"{name}: REFUSED: {e}"); return
    ms = min(math.dist(sa["particles"][i]["pos"], sa["particles"][j]["pos"]) for sa in S for i in range(len(pos)) for j in range(i+1, len(pos)))
    sq = cnt = 0
    for sa in S[1:]:
        for k, p in enumerate(sa["particles"]):
            for c in range(2):
                sq += (p["pos"][c] - pos[k][c])**2; cnt += 1
    print(f"{name}: d0 [{min(d0):.2f},{max(d0):.2f}] T={T} min_pred_sep={ms:.3f} null_RMSE/L={math.sqrt(sq/cnt)/L:.4f}")

def scalene(a, b, c):
    # A=(2,2), B=(2+a,2), C with |AC|=c, |BC|=b
    xc = (c*c - b*b + a*a) / (2*a); yc = math.sqrt(c*c - xc*xc)
    return [[2.0, 2.0], [2.0 + a, 2.0], [2.0 + xc, 2.0 + yc]]

for (a, b, c) in [(4.5, 5.5, 6.5), (4.5, 5.0, 6.0), (5.0, 6.0, 6.5), (4.0, 5.5, 6.0), (4.5, 6.0, 6.5)]:
    run(f"scalene {a}/{b}/{c} T3", scalene(a, b, c), 3.0)

R = 7.1 / math.sqrt(3)
run("equilateral 7.1 T3", [[5 + R*math.cos(math.radians(t)), 5 + R*math.sin(math.radians(t))] for t in (90, 210, 330)], 3.0)
run("square side 5 T3", [[3, 2.5], [8, 2.5], [8, 7.5], [3, 7.5]], 3.0)
# rhombus side 4.5, diagonals 5.6 and 7.0 (all six pair separations in [4,7.1])
p_, q_ = 5.6, 7.0
rh = [[5 + q_/2, 5.0], [5.0, 5 + p_/2], [5 - q_/2, 5.0], [5.0, 5 - p_/2]]
run("rhombus diag 5.6/7.0 T3", rh, 3.0)
run("rhombus diag 5.6/7.0 T2", rh, 2.0)
# 4-point: isosceles trapezoid, all pairs in [4,7.1]
tz = [[2.5, 3.0], [7.5, 3.0], [6.0, 6.5], [4.0, 6.5]]
run("trapezoid 5/2.5... T3", tz, 3.0)
