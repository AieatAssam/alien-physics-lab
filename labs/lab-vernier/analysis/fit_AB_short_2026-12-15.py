"""Fit the A-B short-range pair law from 2026-12-15/r1/lab-vernier/002 (A-B at rest, sep 2.5), t <= T_FIT only.
Model: a_i = (Q_i Q_j / M_i) * K / r**p * u_ij (attractive for positive product), Q_A=1.0, Q_B=0.5, M_A=1.0, M_B=0.72.
Scan (K, p) and report RMSE/L over the window. Usage: python3 -I fit_AB_short_2026-12-15.py <repo_root> [T_FIT]
Contact is excluded by the window. Noise sd on tracker is ~0.05 per coordinate, so RMSE/L floor is ~0.005.
"""
import json, math, sys

root = sys.argv[1]
T_FIT = float(sys.argv[2]) if len(sys.argv) > 2 else 1.5
res = json.load(open(f"{root}/results/2026-12-15/r1/lab-vernier/002.json"))
L = 10.0
Q = {"A": 1.0, "B": 0.5}
M = {"A": 1.0, "B": 0.72}
obs = [(s["t"], [p["pos"] for p in s["particles"]]) for s in res["samples"] if s["t"] <= T_FIT + 1e-9]
p0 = obs[0][1]
v0 = [[0.0, 0.0], [0.0, 0.0]]


def acc(pos, K, p):
    dx = pos[1][0] - pos[0][0]; dy = pos[1][1] - pos[0][1]
    r = math.hypot(dx, dy); ux, uy = dx / r, dy / r
    h = K / r ** p
    c0 = Q["A"] * Q["B"] / M["A"]; c1 = Q["A"] * Q["B"] / M["B"]
    return [[c0 * h * ux, c0 * h * uy], [-c1 * h * ux, -c1 * h * uy]]


def run(K, p, dt=0.001):
    pos = [list(q) for q in p0]; vel = [list(q) for q in v0]
    t = 0.0; out = {}
    tl = [o[0] for o in obs]
    for k, target in enumerate(tl):
        while t + dt <= target + 1e-12:
            a = acc(pos, K, p)
            for i in range(2):
                vel[i][0] += a[i][0] * dt; vel[i][1] += a[i][1] * dt
                pos[i][0] += vel[i][0] * dt; pos[i][1] += vel[i][1] * dt
            t += dt
        out[k] = [list(q) for q in pos]
    return out


def score(K, p):
    pr = run(K, p)
    se = 0.0; n = 0
    for k, (t, pts) in enumerate(obs):
        if k == 0:
            continue
        for i in range(2):
            se += (pts[i][0] - pr[k][i][0]) ** 2 + (pts[i][1] - pr[k][i][1]) ** 2; n += 2
    return math.sqrt(se / n) / L


best = None
for p in [1.5, 2.0, 2.5, 3.0]:
    row = []
    for K in [x * 0.5 for x in range(2, 121, 2)]:
        s = score(K, p)
        row.append((s, K))
        if best is None or s < best[0]:
            best = (s, K, p)
    bs, bk = min(row)
    print(f"p={p}: best K={bk:.2f} RMSE/L={bs:.4f}")
print(f"overall best: K={best[1]:.2f} p={best[2]} RMSE/L={best[0]:.4f} (window t<={T_FIT}, {len(obs)} samples)")
