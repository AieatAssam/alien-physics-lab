"""Score candidate two-particle laws against every existing two-body run of ours (no new experiments).

Model family (pair, walls elastic at 0 and L=10, RK4):
    a_i = c_i * h(r) * u_{i->j},   u_{i->j} unit vector from i to j, r = |x_j - x_i|
    c_i = species coefficient (negative = repulsive). h(r) = shared pair shape.

Laws scored:
  VER  (ours, pre-registered 2026-12-13): h = r^-2.3, c_A -6.9, c_C -16.5 (A-C); c_B -4.3, c_C -7.2 (B-C, p 2.1)
  LC   (lab-c P-0047 P-0036 form): c_A = q_A q_C / m_A, c_C = q_A q_C / m_C, q_A 1.0, q_C -0.5, m_A 1.0, m_C 0.42,
       h(r) = K(r)/r^2.5 with K the P-0029 table (clamped below 5).

Usage: python3 -I score_pairs_all_2026-12-13.py <repo root>
Reports RMSE/L (over all samples and both particles) at t<=3, t<=5, and t<=duration.
"""
import json
import math
import os
import sys

ROOT = sys.argv[1]
L = 10.0
H = 0.002

R_TAB = (5.0, 6.0, 7.0, 8.0, 9.0)
K_TAB = (17.834, 16.617, 15.121, 13.432, 11.624)


def K_lc(r):
    if r <= R_TAB[0]:
        return K_TAB[0]
    if r >= R_TAB[-1]:
        return K_TAB[-1]
    for i in range(len(R_TAB) - 1):
        if R_TAB[i] <= r <= R_TAB[i + 1]:
            t = (r - R_TAB[i]) / (R_TAB[i + 1] - R_TAB[i])
            return K_TAB[i] + t * (K_TAB[i + 1] - K_TAB[i])
    return K_TAB[-1]


def make_law(name):
    if name == "VER":
        # pair-specific c and shared power law; B-C handled by its own exponent
        def coeffs(sp):
            return {"AC": (-6.9, -16.5, 2.3), "BC": (-4.3, -7.2, 2.1)}["".join(sorted(sp))]
        return coeffs
    if name == "LC":
        qA, qC, mA, mC = 1.0, -0.5, 1.0, 0.42
        def coeffs(sp):
            # only A-C is defined for LC; B-C has no LC constants
            if "".join(sorted(sp)) != "AC":
                return None
            return (qA * qC / mA, qA * qC / mC, None)
        return coeffs
    raise ValueError(name)


def accel(pos, sp, law_name, coeffs):
    (x1, y1), (x2, y2) = pos
    dx, dy = x2 - x1, y2 - y1
    r = max(math.hypot(dx, dy), 1e-9)
    ux, uy = dx / r, dy / r
    c = coeffs(sp)
    if law_name == "VER":
        c1, c2, p = c
        h = 1.0 / r ** p
    else:
        c1, c2, _ = c
        h = K_lc(r) / r ** 2.5
    # particle 1 accelerates along u (toward 2) with c1*h; particle 2 along -u with c2*h
    return [(c1 * h * ux, c1 * h * uy), (-c2 * h * ux, -c2 * h * uy)]


def simulate(p0, v0, sp, law_name, t_obs, walls=True):
    coeffs = make_law(law_name)
    pos = [list(p) for p in p0]
    vel = [list(v) for v in v0]
    out = []
    t = 0.0

    def acc(P):
        return accel(P, sp, law_name, coeffs)

    for tt in t_obs:
        while t + 1e-12 < tt:
            h = min(H, tt - t)
            k1v = vel
            k1a = acc(pos)
            p2 = [[pos[i][c] + 0.5 * h * k1v[i][c] for c in range(2)] for i in range(2)]
            v2 = [[vel[i][c] + 0.5 * h * k1a[i][c] for c in range(2)] for i in range(2)]
            k2v, k2a = v2, acc(p2)
            p3 = [[pos[i][c] + 0.5 * h * k2v[i][c] for c in range(2)] for i in range(2)]
            v3 = [[vel[i][c] + 0.5 * h * k2a[i][c] for c in range(2)] for i in range(2)]
            k3v, k3a = v3, acc(p3)
            p4 = [[pos[i][c] + h * k3v[i][c] for c in range(2)] for i in range(2)]
            v4 = [[vel[i][c] + h * k3a[i][c] for c in range(2)] for i in range(2)]
            k4v, k4a = v4, acc(p4)
            for i in range(2):
                for c in range(2):
                    pos[i][c] += h / 6.0 * (k1v[i][c] + 2 * k2v[i][c] + 2 * k3v[i][c] + k4v[i][c])
                    vel[i][c] += h / 6.0 * (k1a[i][c] + 2 * k2a[i][c] + 2 * k3a[i][c] + k4a[i][c])
                    if walls:
                        if pos[i][c] < 0.0:
                            pos[i][c] = -pos[i][c]
                            vel[i][c] = -vel[i][c]
                        elif pos[i][c] > L:
                            pos[i][c] = 2 * L - pos[i][c]
                            vel[i][c] = -vel[i][c]
            t += h
        out.append([list(pos[0]), list(pos[1])])
    return out


def run_paths(date, rnd, nnn):
    res = os.path.join(ROOT, "results", date, rnd, "lab-vernier", f"{nnn:03d}.json")
    req = os.path.join(ROOT, "requests", date, rnd, "lab-vernier", f"{nnn:03d}.json")
    return res, req


def load(date, rnd, nnn):
    res_p, req_p = run_paths(date, rnd, nnn)
    req = json.load(open(req_p))
    res = json.load(open(res_p))
    ps = req["setup"]["particles"]
    sp = [p["species"] for p in ps]
    p0 = [p["pos"] for p in ps]
    v0 = [p["vel"] for p in ps]
    t, obs = [], []
    for s in res["samples"]:
        t.append(s["t"])
        pts = sorted(s["particles"], key=lambda q: q["id"])
        obs.append([pp["pos"] for pp in pts])
    return sp, p0, v0, t, obs


def rmse(pred, obs, t, tmax):
    sq, n = 0.0, 0
    for tt, pr, ob in zip(t, pred, obs):
        if tt > tmax + 1e-9:
            continue
        for i in range(2):
            for c in range(2):
                d = pr[i][c] - ob[i][c]
                sq += d * d
                n += 1
    return math.sqrt(sq / n) / L


# (date, round, number)
RUNS = []
for k in range(1, 7):
    RUNS.append(("2026-12-11", "r2", k))            # A-C T30 (T10 for 006), sep 4-7, lab-c P-0047 review
for k in range(1, 5):
    RUNS.append(("2026-12-13", "r1", k))            # moving A-C/B-C, sep 1.5-2.5, T5
for k in range(1, 15):
    RUNS.append(("2026-12-12", "r3", k))            # at-rest pair runs, T1.5
RUNS.append(("2026-12-10", "r1", 7))                 # B-C at rest, sep 6, T30


def main():
    laws = ["VER", "LC"]
    print(f"{'date':>10} {'run':>3} {'pair':>4} {'sep0':>5} {'T':>5} {'v0max':>6} | " +
          " | ".join(f"{l:>4} t<=3  t<=5  t<=T" for l in laws))
    for date, rnd, k in RUNS:
        sp, p0, v0, t, obs = load(date, rnd, k)
        pair = "".join(sorted(sp))
        if pair not in ("AC", "BC"):
            continue  # no law for AA, BB, CC, AB here
        sep0 = math.dist(p0[0], p0[1])
        vmax = max(math.hypot(*v) for v in v0)
        T = t[-1]
        cells = []
        for l in laws:
            if l == "LC" and pair != "AC":
                cells.append(f"{'n/a':>4}")
                cells.append("")
                cells.append("")
                continue
            pred = simulate(p0, v0, sp, l, t)
            cells.append(f"{rmse(pred, obs, t, 3.0):.4f}")
            cells.append(f"{rmse(pred, obs, t, 5.0):.4f}")
            cells.append(f"{rmse(pred, obs, t, T):.4f}")
        print(f"{date:>10} {k:>3} {pair:>4} {sep0:5.2f} {T:5.1f} {vmax:6.2f} | " +
              f"VER {cells[0]} {cells[1]} {cells[2]}  |  LC {cells[3]} {cells[4]} {cells[5]}")


if __name__ == "__main__":
    main()
