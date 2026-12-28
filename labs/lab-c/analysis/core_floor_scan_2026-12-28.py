"""Core scan: does the r-floor of the pair law (currently 0.5) explain post-contact error?
Runs: existing two-particle attractive-pair results with dt 0.01 that pass through contact.
For each floor value f, the pair force uses r_eff = max(r, f) in the power law (bounded scale and K table as in law C).
Metric: RMSE/L over t <= T_win (cumulative), reported at T_win = 1.0, 1.5, 2.5.
Usage: python3 -I core_floor_scan_2026-12-28.py <repo_root>"""
import json, math, os, sys
root = sys.argv[1]
L = 10.0
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
RT = [5.0, 6.0, 7.0, 8.0, 9.0]
KT = [17.834, 16.617, 15.121, 13.432, 11.624]

def K0(r):
    if r <= RT[0]: return KT[0]
    if r >= RT[-1]: return KT[-1]
    for i in range(len(RT) - 1):
        if RT[i] <= r <= RT[i + 1]:
            f = (r - RT[i]) / (RT[i + 1] - RT[i]); return KT[i] + f * (KT[i + 1] - KT[i])

def make_accel(floor):
    def accel(pos, sp):
        n = len(pos); acc = [[0.0, 0.0] for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                dx = pos[j][0] - pos[i][0]; dy = pos[j][1] - pos[i][1]
                r = math.hypot(dx, dy); rr = max(r, floor)
                qq = Q[sp[i]] * Q[sp[j]]
                f = qq * min(1.0, 0.39 + 0.30 * rr) * K0(rr) / rr ** 2.5
                ux, uy = dx / r, dy / r
                acc[i][0] += f * ux / M[sp[i]]; acc[i][1] += f * uy / M[sp[i]]
                acc[j][0] -= f * ux / M[sp[j]]; acc[j][1] -= f * uy / M[sp[j]]
        return acc
    return accel

def step(accel, pos, vel, h, sp):
    def add(a, b, s): return [[a[k][c] + s * b[k][c] for c in range(2)] for k in range(len(a))]
    a1 = accel(pos, sp)
    p2 = add(pos, vel, h / 2); v2 = add(vel, a1, h / 2); a2 = accel(p2, sp)
    p3 = add(pos, v2, h / 2); v3 = add(vel, a2, h / 2); a3 = accel(p3, sp)
    p4 = add(pos, v3, h); v4 = add(vel, a3, h); a4 = accel(p4, sp)
    pos = [[pos[k][c] + h / 6 * (vel[k][c] + 2 * v2[k][c] + 2 * v3[k][c] + v4[k][c]) for c in range(2)] for k in range(len(pos))]
    vel = [[vel[k][c] + h / 6 * (a1[k][c] + 2 * a2[k][c] + 2 * a3[k][c] + a4[k][c]) for c in range(2)] for k in range(len(pos))]
    for k in range(len(pos)):
        for c in range(2):
            if pos[k][c] < 0: pos[k][c] = -pos[k][c]; vel[k][c] = -vel[k][c]
            elif pos[k][c] > L: pos[k][c] = 2 * L - pos[k][c]; vel[k][c] = -vel[k][c]
    return pos, vel

def sim(parts, dur, dt, floor, h=0.001):
    acc = make_accel(floor)
    sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]; vel = [list(map(float, p["vel"])) for p in parts]
    out = [pos]; t = 0.0
    for i in range(1, int(round(dur / dt)) + 1):
        tg = i * dt
        while t < tg - 1e-12:
            hh = min(h, tg - t); pos, vel = step(acc, pos, vel, hh, sp); t += hh
        out.append([list(p) for p in pos])
    return out

def cum_err(samples, pred, tmax):
    se = 0.0; n = 0
    for k, s in enumerate(samples):
        if s["t"] > tmax + 1e-9 or k >= len(pred): break
        for p in s["particles"]:
            q = pred[k][p["id"]]; se += (p["pos"][0]-q[0])**2 + (p["pos"][1]-q[1])**2; n += 1
    return math.sqrt(se / (2 * n)) / L if n else float("nan")

RUNS = [
    "2026-12-28/r1/lab-c/001", "2026-12-28/r1/lab-c/002",
    "2026-12-28/r2/lab-c/001", "2026-12-28/r2/lab-c/002", "2026-12-28/r2/lab-c/003",
]
FLOORS = [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8]

def load(rid):
    rnd = rid.split("/")[1]; lab = rid.split("/")[2]; n = rid.split("/")[3]
    req = json.load(open(os.path.join(root, f"requests/2026-12-28/{rnd}/{lab}/{n}.json")))
    res = json.load(open(os.path.join(root, f"results/2026-12-28/{rnd}/{lab}/{n}.json")))
    return req, res

loaded = {rid: load(rid) for rid in RUNS}
print("floor " + " ".join(f"{rid.split('/')[1]}/{rid.split('/')[3]}:T1/T2.5" for rid in RUNS))
for f in FLOORS:
    cells = []
    for rid in RUNS:
        req, res = loaded[rid]; st = req["setup"]
        pred = sim(st["particles"], st["duration"], st["sample_dt"], f)
        cells.append(f"{cum_err(res['samples'], pred, 1.0):.4f}/{cum_err(res['samples'], pred, 2.5):.4f}")
    print(f"{f:5.2f} " + "  ".join(cells))
