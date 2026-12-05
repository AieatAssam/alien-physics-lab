"""Pre-registered prediction and power check for the moving mixed trio (lab-b, Icarus, 2026-12-05).

Law (charge-mass pair law, the one accepted for A-A, A-B, B-B, A-C, B-C at rest):
  acceleration of i from j = (g_ij / m_i) * K(r) / r^2.5, along the line of centres, toward j when g_ij > 0.
  g_ij = q_i q_j, q_A = 1, q_B = 0.5, q_C = -0.5 ; m_A = 1.00, m_B = 0.72, m_C = 0.42.
  K(r): piecewise-linear through the P-0037 nodes (flat outside [2.5, 9]).
  Velocity independent, pairwise additive, no three-body term. Walls specular at 0 and 10.

Checks in this script (pure math, python3 -I):
  1. Coefficient reconciliation against the at-rest tables (K_AC, K_CA at r 3; K_CB/K_BC ratio; K_B/K_A ratio).
  2. Primary prediction for the pitched setup (2026-12-05 grant pitch), pre-registered.
  3. Contact and wall check (minimum pair separation, wall reach) for the pitched setup.
  4. Power: judged RMSE/L of the primary prediction against sensitivity variants (zero force, K x0.9,
     K x1.1, m_B = 0.7085, and B-C/A-C coupling sign flips), with per-coordinate noise sd 0.05.
  5. Scale-fit SE: fit a global factor f on K (all pairs), SE from the Fisher information with sigma 0.05.

Output: printed to stdout; the notebook records the numbers.
"""
import math

R_T = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]
K_T = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
L = 10.0
NOISE_SD = 0.05
H = 0.001  # internal RK4 step (sample_dt 0.005 is a multiple)


def K(r, scale=1.0):
    if r <= R_T[0]:
        return scale * K_T[0]
    if r >= R_T[-1]:
        return scale * K_T[-1]
    for i in range(len(R_T) - 1):
        if R_T[i] <= r <= R_T[i + 1]:
            f = (r - R_T[i]) / (R_T[i + 1] - R_T[i])
            return scale * (K_T[i] + f * (K_T[i + 1] - K_T[i]))
    raise ValueError("K lookup")


def accel(x, species, masses, scale, gscale=1.0):
    n = len(x)
    a = [[0.0, 0.0] for _ in range(n)]
    minsep = float("inf")
    for i in range(n):
        for j in range(i + 1, n):
            dx = x[j][0] - x[i][0]
            dy = x[j][1] - x[i][1]
            r = math.hypot(dx, dy)
            minsep = min(minsep, r)
            g = Q[species[i]] * Q[species[j]] * gscale
            F = g * K(r, scale) / r ** 2.5
            ux, uy = dx / r, dy / r
            a[i][0] += F * ux / masses[species[i]]
            a[i][1] += F * uy / masses[species[i]]
            a[j][0] -= F * ux / masses[species[j]]
            a[j][1] -= F * uy / masses[species[j]]
    return a, minsep


def step(x, v, species, masses, h, scale, gscale):
    n = len(x)
    a1, _ = accel(x, species, masses, scale, gscale)
    x2 = [[x[i][k] + 0.5 * h * v[i][k] for k in range(2)] for i in range(n)]
    v2 = [[v[i][k] + 0.5 * h * a1[i][k] for k in range(2)] for i in range(n)]
    a2, _ = accel(x2, species, masses, scale, gscale)
    x3 = [[x[i][k] + 0.5 * h * v2[i][k] for k in range(2)] for i in range(n)]
    v3 = [[v[i][k] + 0.5 * h * a2[i][k] for k in range(2)] for i in range(n)]
    a3, _ = accel(x3, species, masses, scale, gscale)
    x4 = [[x[i][k] + h * v3[i][k] for k in range(2)] for i in range(n)]
    v4 = [[v[i][k] + h * a3[i][k] for k in range(2)] for i in range(n)]
    a4, _ = accel(x4, species, masses, scale, gscale)
    xn = [[x[i][k] + h / 6 * (v[i][k] + 2 * v2[i][k] + 2 * v3[i][k] + v4[i][k]) for k in range(2)] for i in range(n)]
    vn = [[v[i][k] + h / 6 * (a1[i][k] + 2 * a2[i][k] + 2 * a3[i][k] + a4[i][k]) for k in range(2)] for i in range(n)]
    for p, vv in zip(xn, vn):
        for k in range(2):
            if p[k] < 0.0:
                p[k] = -p[k]
                vv[k] = -vv[k]
            elif p[k] > L:
                p[k] = 2 * L - p[k]
                vv[k] = -vv[k]
    return xn, vn


def run(setup, duration, sample_dt, scale=1.0, gscale=1.0, masses=None, charges=None):
    global Q
    masses = masses or M
    saved = Q
    if charges is not None:
        Q = charges
    species = [p[0] for p in setup]
    x = [list(p[1]) for p in setup]
    v = [list(p[2]) for p in setup]
    n_samp = int(round(duration / sample_dt))
    per = int(math.ceil(sample_dt / H - 1e-9))  # steps per sample; h = sample_dt / per exactly
    h = sample_dt / per
    out = [[list(p) for p in x]]
    minsep = float("inf")
    for s in range(1, n_samp + 1):
        for _ in range(per):
            x, v = step(x, v, species, masses, h, scale, gscale)
            for i in range(len(x)):
                for j in range(i + 1, len(x)):
                    minsep = min(minsep, math.dist(x[i], x[j]))
        out.append([list(p) for p in x])
    Q = saved
    return out, minsep


def rmse_over_L(pred, meas):
    """Judge-style RMSE over all samples, particles and coordinates, divided by chamber side."""
    s = 0.0
    m = 0
    for P, Mm in zip(pred, meas):
        for a, b in zip(P, Mm):
            for k in range(2):
                s += (a[k] - b[k]) ** 2
                m += 1
    return math.sqrt(s / m) / L


def main():
    setup = [
        ("A", (3.0, 3.0), (0.3, 0.0)),
        ("B", (7.0, 3.0), (0.0, 0.3)),
        ("C", (5.0, 6.5), (-0.3, -0.1)),
    ]
    T, dt = 5.0, 0.005

    # 1. coefficient reconciliation at r = 3 (per-particle K, charge-mass law vs at-rest tables)
    k3 = K(3.0)
    print("1. reconciliation at r=3, K(3) =", round(k3, 3))
    print("   on A from C  (-0.5 * K)        ", round(-0.5 * k3, 3), " at-rest P-0030 K_AC ~ -9.06")
    print("   on C from A  (-0.5/0.42 * K)   ", round(-0.5 / 0.42 * k3, 3), " at-rest P-0030 K_CA ~ -21.3")
    print("   on B from C  (-0.25 * K)       ", round(-0.25 * k3, 3))
    print("   on C from B  (-0.25/0.42 * K)  ", round(-0.25 / 0.42 * k3, 3))
    print("   ratio K_CB/K_BC (m_B/m_C)      ", round(0.72 / 0.42, 3), " P-0015 measured 1.69 at r=1")
    print("   ratio K_B/K_A (1/m_B, m_B=0.72)", round(1 / 0.72, 3), " H15/H20 measured 1.4115 (m_B 0.7085)")
    print("   B-B coefficient g_BB/m_B        ", round(0.25 / 0.72, 4), " pooled rho 0.3505 (P-0038)")

    # 2. primary prediction and contact check
    pred, minsep = run(setup, T, dt)
    print("\n2. primary prediction: T", T, "dt", dt, "samples", len(pred) - 1)
    print("   min pair separation over run:", round(minsep, 3))
    for idx in (200, 400, 600, 800, 1000):
        t = idx * dt
        print("   t", round(t, 2), [(round(p[0], 3), round(p[1], 3)) for p in pred[idx]])
    xs = [p[k] for frame in pred for p in frame for k in range(2)]
    print("   coordinate range (walls at 0, 10):", round(min(xs), 3), round(max(xs), 3))

    # 3. power against sensitivity variants (judge-style RMSE/L vs primary, noise floor 0.05/10 = 0.005)
    print("\n3. judged RMSE/L against the primary prediction (floor 0.005 from noise, bar 0.021):")
    variants = {
        "zero force": dict(scale=0.0),
        "K x0.9": dict(scale=0.9),
        "K x1.1": dict(scale=1.1),
        "K x0.97": dict(scale=0.97),
        "K x1.03": dict(scale=1.03),
        "m_B = 0.7085": dict(masses={"A": 1.0, "B": 0.7085, "C": 0.42}),
        "A-C and B-C sign flipped": dict(gscale=1.0, masses=None, _flip=True),
    }
    for name, kw in variants.items():
        if kw.pop("_flip", False):
            # C charge sign flipped: A-C and B-C attract instead of repel
            alt, _ = run(setup, T, dt, charges={"A": 1.0, "B": 0.5, "C": 0.5})
        else:
            alt, _ = run(setup, T, dt, **kw)
        print("   ", name.ljust(26), round(rmse_over_L(alt[1:], pred[1:]), 5))

    # 4. scale-fit SE: derivative of the predicted positions w.r.t. a global K factor, sigma = 0.05
    h = 0.01
    plus, _ = run(setup, T, dt, scale=1.0 + h)
    minus, _ = run(setup, T, dt, scale=1.0 - h)
    s2 = 0.0
    for a_frame, b_frame in zip(plus[1:], minus[1:]):
        for a, b in zip(a_frame, b_frame):
            for k in range(2):
                d = (a[k] - b[k]) / (2 * h)
                s2 += d * d
    se = NOISE_SD / math.sqrt(s2)
    print("\n4. global K-factor fit: SE(f) = sigma / sqrt(sum (dx/df)^2) =", round(se, 5))
    print("   a 10% change in K would be", round(0.1 / se, 1), "SE")
    print("   a 3-SE detection threshold on f:", round(3 * se, 4))


if __name__ == "__main__":
    main()
