"""Score the at-rest-fitted power pair law (fit_twobody_2026-12-13 / score_moving_pairs_2026-12-13) on
every lab-vernier two-particle A-C and B-C run, at all separations, to see how far the law extends.

Law (k > 0 attraction, a_i = k_i * u_{i->j} / r^p, elastic walls at 0 and L):
  A-C: k_A -6.9, k_C -16.5, p 2.3     B-C: k_B -4.3, k_C -7.2, p 2.1

Also scores the P-0049 model (papers/P-0049/model.py) on the same runs, so the two laws can be compared run by run.
Error = RMSE over (sample, particle, coordinate) / L. Reported at t <= 5 and at full duration.

Usage: python3 -I score_powerlaw_pairs_2026-12-14.py <repo root>
"""
import glob
import json
import math
import os
import sys

ROOT = sys.argv[1]
L = 10.0
DT = 0.002
LAWS = {"AC": {"A": -6.9, "C": -16.5, "p": 2.3}, "BC": {"B": -4.3, "C": -7.2, "p": 2.1}}

ns = {}
exec(compile(open(os.path.join(ROOT, "papers", "P-0049", "model.py")).read(), "model.py", "exec"), ns)
p49 = ns["predict"]


def accel(pos, sp, law):
    (x1, y1), (x2, y2) = pos
    dx, dy = x2 - x1, y2 - y1
    r = max(math.hypot(dx, dy), 1e-9)
    ux, uy = dx / r, dy / r
    f = 1.0 / r ** law["p"]
    k1, k2 = law[sp[0]], law[sp[1]]
    return [(k1 * f * ux, k1 * f * uy), (-k2 * f * ux, -k2 * f * uy)]


def simulate(p0, v0, sp, law, t_obs):
    pos = [list(p) for p in p0]
    vel = [list(v) for v in v0]
    out, t = [], 0.0
    for tt in t_obs:
        while t + 1e-12 < tt:
            h = min(DT, tt - t)
            a1 = accel(pos, sp, law)
            p2 = [[pos[i][c] + 0.5 * h * vel[i][c] for c in range(2)] for i in range(2)]
            v2 = [[vel[i][c] + 0.5 * h * a1[i][c] for c in range(2)] for i in range(2)]
            a2 = accel(p2, sp, law)
            p3 = [[pos[i][c] + 0.5 * h * v2[i][c] for c in range(2)] for i in range(2)]
            v3 = [[vel[i][c] + 0.5 * h * a2[i][c] for c in range(2)] for i in range(2)]
            a3 = accel(p3, sp, law)
            p4 = [[pos[i][c] + h * v3[i][c] for c in range(2)] for i in range(2)]
            v4 = [[vel[i][c] + h * a3[i][c] for c in range(2)] for i in range(2)]
            a4 = accel(p4, sp, law)
            for i in range(2):
                for c in range(2):
                    pos[i][c] += h / 6 * (vel[i][c] + 2 * v2[i][c] + 2 * v3[i][c] + v4[i][c])
                    vel[i][c] += h / 6 * (a1[i][c] + 2 * a2[i][c] + 2 * a3[i][c] + a4[i][c])
                    if pos[i][c] < 0:
                        pos[i][c], vel[i][c] = -pos[i][c], -vel[i][c]
                    elif pos[i][c] > L:
                        pos[i][c], vel[i][c] = 2 * L - pos[i][c], -vel[i][c]
            t += h
        out.append([list(p) for p in pos])
    return out


def rmse(pairs, tmax):
    e2 = n = 0
    for t, pred, obs in pairs:
        if t > tmax + 1e-9:
            continue
        for i in range(2):
            e2 += (pred[i][0] - obs[i][0]) ** 2 + (pred[i][1] - obs[i][1]) ** 2
            n += 2
    return math.sqrt(e2 / n) / L if n else float("nan")


rows = []
for rq in sorted(glob.glob(os.path.join(ROOT, "requests", "*", "*", "lab-vernier", "*.json"))):
    req = json.load(open(rq))
    ps = req["setup"]["particles"]
    if len(ps) != 2:
        continue
    sp = "".join(p["species"] for p in ps)
    key = "AC" if set(sp) == {"A", "C"} else ("BC" if set(sp) == {"B", "C"} else None)
    if key is None:
        continue
    rs = rq.replace(os.path.join(ROOT, "requests"), os.path.join(ROOT, "results"))
    if not os.path.exists(rs):
        continue
    res = json.load(open(rs))
    if res.get("status") != "ok" or not res.get("samples"):
        continue
    law = LAWS[key]
    order = [sp[0], sp[1]]
    obs_t = [round(s["t"], 9) for s in res["samples"]]
    p0 = [ps[0]["pos"], ps[1]["pos"]]
    v0 = [ps[0]["vel"], ps[1]["vel"]]
    traj = simulate(p0, v0, order, law, obs_t)
    pairs_pw, pairs_49 = [], []
    try:
        pred49 = p49(req["setup"])
        m49 = {round(s["t"], 9): s for s in pred49}
    except Exception:
        m49 = None
    for s, pw in zip(res["samples"], traj):
        t = round(s["t"], 9)
        obs = {q["id"]: q["pos"] for q in s["particles"]}
        if 0 not in obs or 1 not in obs:
            continue
        ob = [obs[0], obs[1]]
        pairs_pw.append((t, pw, ob))
        if m49 is not None and t in m49:
            pm = [m49[t]["particles"][0]["pos"], m49[t]["particles"][1]["pos"]]
            pairs_49.append((t, pm, ob))
    r0 = math.dist(p0[0], p0[1])
    dur = req["setup"]["duration"]
    rows.append((req["request_id"], sp, r0, dur,
                 rmse(pairs_pw, 5), rmse(pairs_pw, dur),
                 rmse(pairs_49, 5) if m49 is not None else float("nan"),
                 rmse(pairs_49, dur) if m49 is not None else float("nan")))

print("%-27s %-4s %6s %5s | %8s %8s | %8s %8s" % ("request", "sp", "r0", "T", "PL t<=5", "PL full",
                                                 "P49 t<=5", "P49 full"))
for r in rows:
    print("%-27s %-4s %6.2f %5.1f | %8.4f %8.4f | %8.4f %8.4f" % r)
