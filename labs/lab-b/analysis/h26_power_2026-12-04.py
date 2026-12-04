"""H26 power check (lab-b, Icarus), 2026-12-04. Pure math, run with python3 -I.

Layout: 4x4 checkerboard of A and B, spacing 3.0, origin 0.5, at rest, T = 1.
Reference law: P-0039 charge-mass pair law extended to N = 16 (same K table, g_AA 1.0, g_AB 0.5,
g_BB 0.25, m_A 1.0, m_B 0.72, F = g K(r)/r^2.5 along the line of centres, a_i = F/m_i).
Alternatives scored against the reference (the trajectory the judge would see if the reference were wrong):
  null  : zero pair force (no coupling)
  gAB+30: g_AB = 0.65 (a 30 per cent change in the A-B coupling only)
  gBB+30: g_BB = 0.325 (30 per cent change in B-B only)
Judge metric: RMSE over samples 0 < t <= T of (model - data) per coordinate, divided by L = 10.
Measured data are simulated as the alternative trajectory plus tracker noise sd 0.05 (expected value
of the judged metric is sqrt(noise^2 + true_rms^2) / L, computed analytically from the true displacement).
Bar = 3 x predicted_error = 0.021 (predicted_error 0.007).
"""
import math

K_T = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]
R_T = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]
L = 10.0
T = 1.0
DT_SAMP = 0.01
H_MAX = 0.005
NOISE = 0.05
BAR = 0.021


def K(r):
    if r <= R_T[0]:
        return K_T[0]
    if r >= R_T[-1]:
        return K_T[-1]
    for i in range(len(R_T) - 1):
        if R_T[i] <= r <= R_T[i + 1]:
            f = (r - R_T[i]) / (R_T[i + 1] - R_T[i])
            return K_T[i] + f * (K_T[i + 1] - K_T[i])
    raise ValueError


def layout():
    sp, pos = [], []
    for i in range(4):
        for j in range(4):
            sp.append("A" if (i + j) % 2 == 0 else "B")
            pos.append([0.5 + 3.0 * i, 0.5 + 3.0 * j])
    return sp, pos


def run(sp, x0, g, mass=None, T=T, dt=DT_SAMP):
    mass = mass or {"A": 1.0, "B": 0.72}
    n = len(x0)
    def key(a, b):
        return a + b if a + b in g else b + a

    def acc(x):
        a = [[0.0, 0.0] for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                dx = x[j][0] - x[i][0]; dy = x[j][1] - x[i][1]
                r = math.hypot(dx, dy)
                F = g[key(sp[i], sp[j])] * K(r) / r ** 2.5
                a[i][0] += F * dx / r / mass[sp[i]]; a[i][1] += F * dy / r / mass[sp[i]]
                a[j][0] -= F * dx / r / mass[sp[j]]; a[j][1] -= F * dy / r / mass[sp[j]]
        return a

    def step(x, v, h):
        a1 = acc(x)
        x2 = [[x[i][k] + .5*h*v[i][k] for k in range(2)] for i in range(n)]
        v2 = [[v[i][k] + .5*h*a1[i][k] for k in range(2)] for i in range(n)]
        a2 = acc(x2)
        x3 = [[x[i][k] + .5*h*v2[i][k] for k in range(2)] for i in range(n)]
        v3 = [[v[i][k] + .5*h*a2[i][k] for k in range(2)] for i in range(n)]
        a3 = acc(x3)
        x4 = [[x[i][k] + h*v3[i][k] for k in range(2)] for i in range(n)]
        v4 = [[v[i][k] + h*a3[i][k] for k in range(2)] for i in range(n)]
        a4 = acc(x4)
        xn = [[x[i][k] + h/6*(v[i][k]+2*v2[i][k]+2*v3[i][k]+v4[i][k]) for k in range(2)] for i in range(n)]
        vn = [[v[i][k] + h/6*(a1[i][k]+2*a2[i][k]+2*a3[i][k]+a4[i][k]) for k in range(2)] for i in range(n)]
        for i in range(n):
            for k in range(2):
                if xn[i][k] < 0: xn[i][k] = -xn[i][k]; vn[i][k] = -vn[i][k]
                elif xn[i][k] > L: xn[i][k] = 2*L - xn[i][k]; vn[i][k] = -vn[i][k]
        return xn, vn

    x = [list(p) for p in x0]
    v = [[0.0, 0.0] for _ in range(n)]
    nsub = max(1, int(math.ceil(dt / H_MAX - 1e-9)))
    h = dt / nsub
    out, mind = [], float("inf")
    for s in range(1, int(round(T / dt)) + 1):
        for _ in range(nsub):
            x, v = step(x, v, h)
            for i in range(n):
                for j in range(i+1, n):
                    mind = min(mind, math.dist(x[i], x[j]))
        out.append([list(p) for p in x])
    return out, mind


def judged(model, data):
    s = 0.0; c = 0
    for ms, ds in zip(model, data):
        for p, q in zip(ms, ds):
            for k in range(2):
                s += (p[k] - q[k]) ** 2; c += 1
    return math.sqrt(s / c) / L


def main():
    sp, x0 = layout()
    d0 = [math.dist(x0[i], x0[j]) for i in range(16) for j in range(i+1, 16)]
    print("initial min separation", round(min(d0), 4), "max", round(max(d0), 3))
    ref_g = {"AA": 1.0, "AB": 0.5, "BB": 0.25}
    ref, mind_ref = run(sp, x0, ref_g)
    print("reference min separation over T", round(mind_ref, 3))
    alts = {
        "null (zero force)": {"AA": 0.0, "AB": 0.0, "BB": 0.0},
        "gAB +30%": {"AA": 1.0, "AB": 0.65, "BB": 0.25},
        "gAB -30%": {"AA": 1.0, "AB": 0.35, "BB": 0.25},
        "gBB +30%": {"AA": 1.0, "AB": 0.5, "BB": 0.325},
        "gBB -30%": {"AA": 1.0, "AB": 0.5, "BB": 0.175},
    }
    # Stand-in measurement: the alternative trajectory, sampled against the reference.
    for name, g in alts.items():
        alt, mind_alt = run(sp, x0, g)
        # judged metric of the reference model against a noise-free alternative truth, plus tracker noise
        rms_true = judged(ref, alt) * L
        expect = math.sqrt(rms_true ** 2 + NOISE ** 2) / L
        print(f"{name:20s} true RMS/L (ref vs alt) {judged(ref, alt):.5f}  expected judged {expect:.5f}  "
              f"bar {BAR}  {'DISTINGUISHABLE' if expect > BAR else 'below bar'}  min sep {mind_alt:.2f}")
    # Null of the reference against itself (noise only), the floor the judge sees for a correct model
    print("correct-model floor (noise only):", round(NOISE / L, 5))


if __name__ == "__main__":
    main()
