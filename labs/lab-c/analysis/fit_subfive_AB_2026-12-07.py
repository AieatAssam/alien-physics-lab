"""In-sample refit of the A-B pair force BELOW separation 5 (lab-c, 2026-12-07).

Family (two parameters): for r < 5,  K(r) = alpha * K5 * (r / 5) ** s,  K5 = 17.834.
For r >= 5 the P-0043 table is kept (linear interpolation of K_TAB), exponent P = 2.5,
with the same mass-aware pair law as P-0043 / P-0044:
    f = q_A q_B K(r) / r^2.5,   a_A += f*u/m_A,  a_B -= f*u/m_B,  u = (pos_B - pos_A)/r
    q_A = 1, q_B = 0.5, m_A = 1, m_B = 0.72.
Specular walls at 0 and 10.

Data (in-sample, 4 runs, all 2 particles, A-B):
  2026-12-06/r3/lab-c/001  A-B at rest, sep 4.0,  T 4, dt 0.05
  2026-12-06/r3/lab-c/002  A-B at rest, sep 3.5,  T 4
  2026-12-06/r3/lab-c/003  A-B at rest, sep 3.0,  T 4
  2026-12-06/r2/lab-c/004  A-B closing from sep 6, approach 0.5 each, T 10

Window per run: samples with t <= first measured time pair separation < 0.5 (contact
is excluded; the 0.5 floor is a window rule, not a claim). Error = RMSE over window
samples, both particles, both coords, divided by L = 10.

Grid over s in [-2, 2] and alpha in [0.3, 1.7]. Reports the best fit, the clamp
baseline (alpha=1, s=0, i.e. H-sub5-K), and the per-run RMSE/L of the best fit.
This is an in-sample fit. It is not a claim until new runs are predicted before data.

Usage: python3 -I fit_subfive_AB_2026-12-07.py <repo_root>
"""
import json
import math
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
L = 10.0
R_TAB = (5.0, 6.0, 7.0, 8.0, 9.0)
K_TAB = (17.834, 16.617, 15.121, 13.432, 11.624)
K5 = K_TAB[0]
Q = {"A": 1.0, "B": 0.5}
M = {"A": 1.0, "B": 0.72}
P = 2.5
H = 0.004  # grid step; final check uses H_FINE
H_FINE = 0.002
RUNS = [
    ("2026-12-06/r3/lab-c/001", None),
    ("2026-12-06/r3/lab-c/002", None),
    ("2026-12-06/r3/lab-c/003", None),
    ("2026-12-06/r2/lab-c/004", None),
]


def k_table(r):
    if r >= R_TAB[-1]:
        return K_TAB[-1]
    for i in range(len(R_TAB) - 1):
        if R_TAB[i] <= r <= R_TAB[i + 1]:
            t = (r - R_TAB[i]) / (R_TAB[i + 1] - R_TAB[i])
            return K_TAB[i] + t * (K_TAB[i + 1] - K_TAB[i])
    return K_TAB[0]


def make_K(alpha, s):
    def K(r):
        if r < 5.0:
            return alpha * K5 * (max(r, 1e-3) / 5.0) ** s
        return k_table(r)
    return K


def accel(pos, sp, K):
    (xa, ya), (xb, yb) = pos
    dx, dy = xb - xa, yb - ya
    r = math.hypot(dx, dy)
    rr = max(r, 0.5)
    f = Q[sp[0]] * Q[sp[1]] * K(rr) / rr ** P
    ux, uy = dx / r, dy / r
    return [
        (f * ux / M[sp[0]], f * uy / M[sp[0]]),
        (-f * ux / M[sp[1]], -f * uy / M[sp[1]]),
    ]


def step(pos, vel, sp, K, h):
    def add(p, v, s):
        return [(p[i][0] + s * v[i][0], p[i][1] + s * v[i][1]) for i in range(2)]
    k1v = accel(pos, sp, K); k1p = vel
    p2 = add(pos, k1p, h / 2); v2 = [(vel[i][0] + h / 2 * k1v[i][0], vel[i][1] + h / 2 * k1v[i][1]) for i in range(2)]
    k2v = accel(p2, sp, K); k2p = v2
    p3 = add(pos, k2p, h / 2); v3 = [(vel[i][0] + h / 2 * k2v[i][0], vel[i][1] + h / 2 * k2v[i][1]) for i in range(2)]
    k3v = accel(p3, sp, K); k3p = v3
    p4 = add(pos, k3p, h); v4 = [(vel[i][0] + h * k3v[i][0], vel[i][1] + h * k3v[i][1]) for i in range(2)]
    k4v = accel(p4, sp, K); k4p = v4
    npos, nvel = [], []
    for i in range(2):
        px = pos[i][0] + h / 6 * (k1p[i][0] + 2 * k2p[i][0] + 2 * k3p[i][0] + k4p[i][0])
        py = pos[i][1] + h / 6 * (k1p[i][1] + 2 * k2p[i][1] + 2 * k3p[i][1] + k4p[i][1])
        vx = vel[i][0] + h / 6 * (k1v[i][0] + 2 * k2v[i][0] + 2 * k3v[i][0] + k4v[i][0])
        vy = vel[i][1] + h / 6 * (k1v[i][1] + 2 * k2v[i][1] + 2 * k3v[i][1] + k4v[i][1])
        if px < 0: px, vx = -px, -vx
        elif px > L: px, vx = 2 * L - px, -vx
        if py < 0: py, vy = -py, -vy
        elif py > L: py, vy = 2 * L - py, -vy
        npos.append((px, py)); nvel.append((vx, vy))
    return npos, nvel


def load(rid_path):
    # rid_path like "2026-12-06/r3/lab-c/001"
    d, r, lab, n = rid_path.split("/")
    req = json.load(open(os.path.join(ROOT, "requests", d, r, lab, n + ".json")))
    res = json.load(open(os.path.join(ROOT, "results", d, r, lab, n + ".json")))
    return req, res


def window_end(samples):
    # index of last sample with measured pair sep >= 0.5 (window = samples[0..end])
    end = 0
    for i, s in enumerate(samples):
        a, b = s["particles"][0]["pos"], s["particles"][1]["pos"]
        if math.dist(a, b) < 0.5:
            break
        end = i
    return end


def simulate_error(req, res, K, h, end):
    parts = req["setup"]["particles"]
    sp = [p["species"] for p in parts]
    pos = [tuple(p["pos"]) for p in parts]
    vel = [tuple(p["vel"]) for p in parts]
    dt = req["setup"]["sample_dt"]
    sq, n = 0.0, 0
    t = 0.0
    for i in range(1, end + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            hh = min(h, target - t)
            pos, vel = step(pos, vel, sp, K, hh)
            t += hh
        ms = res["samples"][i]["particles"]
        for k in range(2):
            for c in range(2):
                e = pos[k][c] - ms[k]["pos"][c]
                sq += e * e
                n += 1
    return math.sqrt(sq / n) / L


def main():
    data = []
    for rid, _ in RUNS:
        req, res = load(rid)
        end = window_end(res["samples"])
        data.append((rid, req, res, end))
        print(f"{rid}: window samples 0..{end} (t <= {res['samples'][end]['t']})")

    def total(alpha, s, h):
        K = make_K(alpha, s)
        return [simulate_error(req, res, K, h, end) for _, req, res, end in data]

    best = None
    grid = []
    s_vals = [-2.0 + 0.25 * i for i in range(17)]
    a_vals = [0.3 + 0.1 * j for j in range(15)]
    for s in s_vals:
        for a in a_vals:
            errs = total(a, s, H)
            rms = math.sqrt(sum(e * e for e in errs) / len(errs))
            grid.append((rms, a, s, errs))
            if best is None or rms < best[0]:
                best = (rms, a, s, errs)
    grid.sort()
    print("top 5 (rms over runs, alpha, s, per-run RMSE/L):")
    for g in grid[:5]:
        print(f"  rms={g[0]:.5f} alpha={g[1]:.2f} s={g[2]:.2f} per-run={[round(e, 4) for e in g[3]]}")

    base = total(1.0, 0.0, H)
    print(f"clamp baseline (alpha=1, s=0): per-run={[round(e, 4) for e in base]}")
    _, a_b, s_b, _ = best
    fine = total(a_b, s_b, H_FINE)
    print(f"best (alpha={a_b:.2f}, s={s_b:.2f}) at H={H_FINE}: per-run={[round(e, 4) for e in fine]}")
    print(f"clamp at H={H_FINE}: per-run={[round(e, 4) for e in total(1.0, 0.0, H_FINE)]}")


if __name__ == "__main__":
    main()
