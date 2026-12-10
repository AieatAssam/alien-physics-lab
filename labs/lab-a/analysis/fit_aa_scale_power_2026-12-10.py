"""Fit an A-A coupling scale S and power P to the circular A-A T=30 runs (lab-a).

Model for an A-A pair only: a = S * K(r) / (m_A r^P) along the separation, attractive, with the
B-B-derived K table (piecewise linear, clamped). Other parameters as in score_generic_2026-12-10.py.
Run: python3 -I fit_aa_scale_power_2026-12-10.py
Reads measured runs from the lab's own results only.
"""
import json, math, os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
L = 10.0
R_TAB = [5, 6, 7, 8, 9]
K_TAB = [17.834, 16.617, 15.121, 13.432, 11.624]
M_A = 1.0
Q_A = 1.0
H = 0.01
RUNS = [
    "2026-12-08/r3/lab-a/007",
    "2026-12-09/r2/lab-a/007",
    "2026-12-09/r2/lab-a/009",
    "2026-12-10/r2/lab-a/001",
]


def K(r):
    if r <= R_TAB[0]:
        return K_TAB[0]
    if r >= R_TAB[-1]:
        return K_TAB[-1]
    for i in range(len(R_TAB) - 1):
        if R_TAB[i] <= r <= R_TAB[i + 1]:
            t = (r - R_TAB[i]) / (R_TAB[i + 1] - R_TAB[i])
            return K_TAB[i] + t * (K_TAB[i + 1] - K_TAB[i])


def accel2(p0, p1, S, P):
    dx = p1[0] - p0[0]; dy = p1[1] - p0[1]
    r = math.hypot(dx, dy)
    rr = max(r, 0.5)
    f = S * Q_A * Q_A * K(rr) / rr ** P / M_A
    ux, uy = dx / r, dy / r
    return (f * ux, f * uy), (-f * ux, -f * uy)


def sim(req, S, P):
    parts = req["setup"]["particles"]
    pos = [list(map(float, p["pos"])) for p in parts]
    vel = [list(map(float, p["vel"])) for p in parts]
    dur = req["setup"]["duration"]; dt = req["setup"]["sample_dt"]
    out = {0.0: [list(p) for p in pos]}
    t = 0.0
    ns = int(round(dur / dt))

    def acc(pp):
        a0, a1 = accel2(pp[0], pp[1], S, P)
        return [a0, a1]

    for i in range(1, ns + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            h = min(H, target - t)
            k1v = acc(pos); k1p = vel
            p2 = [[pos[j][k] + h / 2 * k1p[j][k] for k in range(2)] for j in range(2)]
            v2 = [[vel[j][k] + h / 2 * k1v[j][k] for k in range(2)] for j in range(2)]
            k2v = acc(p2); k2p = v2
            p3 = [[pos[j][k] + h / 2 * k2p[j][k] for k in range(2)] for j in range(2)]
            v3 = [[vel[j][k] + h / 2 * k2v[j][k] for k in range(2)] for j in range(2)]
            k3v = acc(p3); k3p = v3
            p4 = [[pos[j][k] + h * k3p[j][k] for k in range(2)] for j in range(2)]
            v4 = [[vel[j][k] + h * k3v[j][k] for k in range(2)] for j in range(2)]
            k4v = acc(p4); k4p = v4
            npos = []; nvel = []
            for j in range(2):
                pp = [0.0, 0.0]; vv = [0.0, 0.0]
                for k in range(2):
                    pp[k] = pos[j][k] + h / 6 * (k1p[j][k] + 2 * k2p[j][k] + 2 * k3p[j][k] + k4p[j][k])
                    vv[k] = vel[j][k] + h / 6 * (k1v[j][k] + 2 * k2v[j][k] + 2 * k3v[j][k] + k4v[j][k])
                    if pp[k] < 0: pp[k], vv[k] = -pp[k], -vv[k]
                    elif pp[k] > L: pp[k], vv[k] = 2 * L - pp[k], -vv[k]
                npos.append(pp); nvel.append(vv)
            pos, vel = npos, nvel
            t += h
        t = target
        out[target] = [list(p) for p in pos]
    return out


def rmse(pred, meas):
    s = c = 0.0
    for t, mm in meas.items():
        if t not in pred:
            continue
        for a, b in zip(pred[t], mm):
            s += (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2; c += 2
    return math.sqrt(s / c) / L


def load(rid):
    d, r, lab, n = rid.split("/")
    req = json.load(open(os.path.join(ROOT, f"requests/{d}/{r}/{lab}/{n}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/{d}/{r}/{lab}/{n}.json")))
    meas = {round(s["t"], 9): [p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])]
            for s in res["samples"]}
    return req, meas


def main():
    data = [load(r) for r in RUNS]
    best = []
    for S in [0.90 + 0.01 * i for i in range(0, 21)]:
        for P in [2.30 + 0.02 * j for j in range(0, 26)]:
            errs = [rmse(sim(req, S, P), meas) for req, meas in data]
            best.append((max(errs), S, P, errs))
    best.sort()
    print("worst-run RMSE/L, S, P, per-run errors (runs: %s)" % ", ".join(RUNS))
    for worst, S, P, errs in best[:12]:
        print(f"{worst:.4f} S={S:.2f} P={P:.2f} " + " ".join(f"{e:.4f}" for e in errs))
    base = [rmse(sim(req, 1.0, 2.5), meas) for req, meas in data]
    print("baseline S=1 P=2.5:", " ".join(f"{e:.4f}" for e in base))


if __name__ == "__main__":
    main()
