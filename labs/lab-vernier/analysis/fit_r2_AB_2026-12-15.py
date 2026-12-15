"""Per-run power-law fit of the A-B pair law from 2026-12-15/r2/lab-vernier/001-006 (round 2 scan).
Same form as fit_AB_short_2026-12-15.py: a_A = (Q_A Q_B / M_A) K / r^p u, a_B = -(Q_A Q_B / M_B) K / r^p u.
Q_A=1.0, Q_B=0.5, M_A=1.0, M_B=0.72 (notebook values). For each run, scan K and p and report the best fit
and the RMSE/L over a window t <= T_FIT. Contact is excluded by the window.
Usage: python3 -I fit_r2_AB_2026-12-15.py <repo_root> [T_FIT]
"""
import json, math, sys

root = sys.argv[1]
T_FIT = float(sys.argv[2]) if len(sys.argv) > 2 else 1.5
L = 10.0
Q = {"A": 1.0, "B": 0.5}
M = {"A": 1.0, "B": 0.72}
RUNS = ["001", "002", "003", "004", "005", "006"]


def load(rid):
    res = json.load(open(f"{root}/results/2026-12-15/r2/lab-vernier/{rid}.json"))
    req = json.load(open(f"{root}/requests/2026-12-15/r2/lab-vernier/{rid}.json"))
    sp = [p["species"] for p in req["setup"]["particles"]]
    v0 = [p["vel"] for p in req["setup"]["particles"]]
    obs = [(s["t"], [p["pos"] for p in s["particles"]]) for s in res["samples"] if s["t"] <= T_FIT + 1e-9]
    # subsample: every 10th sample keeps the window information at noise-limited cost
    obs = obs[::10] + ([obs[-1]] if (len(obs) - 1) % 10 else [])
    return sp, v0, obs, req["setup"]["particles"][0]["pos"], req["setup"]["particles"][1]["pos"]


def run(sp, v0, p0, K, p, obs, dt=0.002):
    pos = [list(q) for q in p0]; vel = [list(q) for q in v0]
    cA = Q[sp[0]] * Q[sp[1]] / M[sp[0]]; cB = Q[sp[0]] * Q[sp[1]] / M[sp[1]]
    def acc(pp):
        dx = pp[1][0] - pp[0][0]; dy = pp[1][1] - pp[0][1]
        r = math.hypot(dx, dy); h = K / r ** p
        return [[cA * h * dx / r, cA * h * dy / r], [-cB * h * dx / r, -cB * h * dy / r]]
    t = 0.0; out = []
    for t_obs, _ in obs:
        while t + dt <= t_obs + 1e-12:
            a = acc(pos)
            for i in range(2):
                for k in range(2):
                    vel[i][k] += a[i][k] * dt; pos[i][k] += vel[i][k] * dt
            t += dt
        out.append([list(q) for q in pos])
    return out


def rmse(sp, v0, p0, K, p, obs):
    pr = run(sp, v0, p0, K, p, obs)
    se = 0.0; n = 0
    for k in range(1, len(obs)):
        for i in range(2):
            se += (obs[k][1][i][0] - pr[k][i][0]) ** 2 + (obs[k][1][i][1] - pr[k][i][1]) ** 2; n += 2
    return math.sqrt(se / n) / L


for rid in RUNS:
    sp, v0, obs, p0a, p0b = load(rid)
    p0 = [p0a, p0b]
    best = None
    for p in [1.5, 2.0, 2.5, 3.0]:
        bk = min(((rmse(sp, v0, p0, K * 0.5, p, obs), K * 0.5) for K in range(2, 81)))
        if best is None or bk[0] < best[0]:
            best = (bk[0], bk[1], p)
        print(f"  r2/{rid} p={p}: best K={bk[1]:.2f} RMSE/L={bk[0]:.4f}")
    r0 = math.hypot(p0a[0] - p0b[0], p0a[1] - p0b[1])
    print(f"r2/{rid} sep0={r0:.2f} species={''.join(sp)} v0={v0} overall best K={best[1]:.2f} p={best[2]} RMSE/L={best[0]:.4f} (t<={T_FIT}, {len(obs)} obs)")
