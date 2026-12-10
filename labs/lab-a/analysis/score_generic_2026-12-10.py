"""Score lab-a pair law vs measured runs. Run: python3 -I score_generic_2026-12-10.py <rid> [<rid> ...]
rid like 2026-12-09/r3/lab-a/001. Law: central pair force q_i q_j K(r)/r^2.5 / m_i, K table (P-0044 nodes).
Reports law RMSE/L, null (K=0) RMSE/L, measured min pair separation, species, initial r.
"""
import json, math, os, sys
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
L = 10.0
P = 2.5
R_TAB = [5, 6, 7, 8, 9]
K_TAB = [17.834, 16.617, 15.121, 13.432, 11.624]
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
H = 0.002

def K(r, null=False):
    if null:
        return 0.0
    if r <= R_TAB[0]:
        return K_TAB[0]
    if r >= R_TAB[-1]:
        return K_TAB[-1]
    for i in range(len(R_TAB) - 1):
        if R_TAB[i] <= r <= R_TAB[i + 1]:
            t = (r - R_TAB[i]) / (R_TAB[i + 1] - R_TAB[i])
            return K_TAB[i] + t * (K_TAB[i + 1] - K_TAB[i])

def accel(pos, sp, null):
    n = len(pos); a = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = pos[j][0] - pos[i][0]; dy = pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy); rr = max(r, 0.5)
            f = Q[sp[i]] * Q[sp[j]] * K(rr, null) / rr ** P
            ux, uy = dx / r, dy / r
            a[i][0] += f * ux / M[sp[i]]; a[i][1] += f * uy / M[sp[i]]
            a[j][0] -= f * ux / M[sp[j]]; a[j][1] -= f * uy / M[sp[j]]
    return a

def step(pos, vel, sp, h, null):
    n = len(pos)
    sh = lambda p, v, s: [[p[i][k] + s * v[i][k] for k in range(2)] for i in range(n)]
    k1v = accel(pos, sp, null); k1p = vel
    k2v = accel(sh(pos, k1p, h / 2), sp, null); k2p = sh(vel, k1v, h / 2)
    k3v = accel(sh(pos, k2p, h / 2), sp, null); k3p = sh(vel, k2v, h / 2)
    k4v = accel(sh(pos, k3p, h), sp, null); k4p = sh(vel, k3v, h)
    np_, nv = [], []
    for i in range(n):
        pp, vv = [0.0, 0.0], [0.0, 0.0]
        for k in range(2):
            pp[k] = pos[i][k] + h / 6 * (k1p[i][k] + 2 * k2p[i][k] + 2 * k3p[i][k] + k4p[i][k])
            vv[k] = vel[i][k] + h / 6 * (k1v[i][k] + 2 * k2v[i][k] + 2 * k3v[i][k] + k4v[i][k])
            if pp[k] < 0: pp[k], vv[k] = -pp[k], -vv[k]
            elif pp[k] > L: pp[k], vv[k] = 2 * L - pp[k], -vv[k]
        np_.append(pp); nv.append(vv)
    return np_, nv

def simulate(req, null):
    parts = req["setup"]["particles"]
    sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]
    vel = [list(map(float, p["vel"])) for p in parts]
    dur = req["setup"]["duration"]; dt = req["setup"]["sample_dt"]
    out = {0.0: [list(p) for p in pos]}
    t = 0.0; ns = int(round(dur / dt))
    for i in range(1, ns + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            h = min(H, target - t)
            pos, vel = step(pos, vel, sp, h, null); t += h
        t = target
        out[round(target, 9)] = [list(p) for p in pos]
    return out

def score(rid):
    d, r, lab, n = rid.split("/")
    req = json.load(open(os.path.join(ROOT, f"requests/{d}/{r}/{lab}/{n}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/{d}/{r}/{lab}/{n}.json")))
    meas = {round(s["t"], 9): [p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]}
    def rmse(pred):
        s = c = 0.0; worst_t = 0
        for t, mm in meas.items():
            if t not in pred: continue
            for a, b in zip(pred[t], mm):
                s += (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2; c += 2
        return math.sqrt(s / c) / L
    law = simulate(req, False); nul = simulate(req, True)
    minsep = min(math.dist(a, b) for mm in meas.values() for i, a in enumerate(mm) for b in mm[i + 1:])
    parts = req["setup"]["particles"]
    init = [round(math.dist(a["pos"], b["pos"]), 3) for i, a in enumerate(parts) for b in parts[i + 1:]]
    sps = "".join(p["species"] for p in req["setup"]["particles"])
    print(f"{rid} sp={sps} N={len(parts)} T={req['setup']['duration']} r0={init} law={rmse(law):.4f} null={rmse(nul):.4f} measmin={minsep:.2f}")

for rid in sys.argv[1:]:
    score(rid)
