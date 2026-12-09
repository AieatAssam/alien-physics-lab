"""Pre-registered check: pair-sum (constant-K, 1/r^2.5) model at side 1.0 for the
moving A/B/C triangle, 2026-12-09/r2/lab-vernier/001. Stdlib + numpy only.

Pair-sum law (notebook convention, positive K attractive):
  a_i += K_ij * (x_j - x_i) / r^3.5, K_ij from the 1.0-separation table:
  AA 10.7, BB 3.86, CC 9.2, AB 6.5, AC -9.7, BC -5.5.
Pre-registered bar: RMSE/L < 0.02 over T 10 (RMSE over all particles and samples).
Null: zero force (straight-line motion).
"""
import math
import sys
import os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load_results import load  # noqa: E402

K1 = {("A", "A"): 10.7, ("B", "B"): 3.86, ("C", "C"): 9.2,
      ("A", "B"): 6.5, ("A", "C"): -9.7, ("B", "C"): -5.5}
L = 10.0
RES = "/home/runner/work/alien-physics-lab/alien-physics-lab/results/2026-12-09/r2/lab-vernier/001.json"


def kij(s1, s2):
    return K1.get((s1, s2), K1.get((s2, s1)))


def simulate(species, pos0, vel0, T, dt, K, H=0.001):
    n = len(species)
    Kmat = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j:
                Kmat[i, j] = K(species[i], species[j])

    def acc(p):
        a = np.zeros_like(p)
        for i in range(n):
            for j in range(i + 1, n):
                d = p[j] - p[i]
                r = math.hypot(d[0], d[1])
                g = Kmat[i, j] / r ** 3.5
                a[i] += g * d
                a[j] -= g * d
        return a

    def step(p, v, h):
        a1 = acc(p)
        p2, v2 = p + v * h / 2, v + a1 * h / 2
        a2 = acc(p2)
        p3, v3 = p + v2 * h / 2, v + a2 * h / 2
        a3 = acc(p3)
        p4, v4 = p + v3 * h, v + a3 * h
        a4 = acc(p4)
        return (p + h / 6 * (v + 2 * v2 + 2 * v3 + v4),
                v + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4))

    p = np.array(pos0, float)
    v = np.array(vel0, float)
    nsub = int(math.ceil(dt / H - 1e-9))
    h = dt / nsub
    out = [p.copy()]
    for _ in range(int(round(T / dt))):
        for _ in range(nsub):
            p, v = step(p, v, h)
        out.append(p.copy())
    return np.array(out)


def rmse_over_L(pred, meas):
    d = pred - meas
    return math.sqrt(np.mean(np.sum(d ** 2, axis=2) / 2.0)) / L


def main():
    r = load(RES)
    species = ["A", "B", "C"]  # from request 001 (samples carry no species)
    t = r["t"]
    meas = np.stack([np.stack([r["pos"][i][k] for i in sorted(r["pos"])]) for k in range(len(t))])
    # design initial conditions (not noisy first sample)
    pos0 = [[4.5, 4.6], [5.5, 4.6], [5.0, 4.6 + math.sqrt(3) / 2]]
    vel0 = [[0.1, 0.0]] * 3
    dt = 0.005
    T = 10.0
    pair = simulate(species, pos0, vel0, T, dt, kij)
    null = simulate(species, pos0, vel0, T, dt, lambda a, b: 0.0)
    print("species", species, "samples", len(t))
    print("pair-sum RMSE/L over T10:", round(rmse_over_L(pair, meas), 5))
    print("zero-force null RMSE/L over T10:", round(rmse_over_L(null, meas), 5))
    for tc in [1, 2, 3, 5, 7, 10]:
        k = int(round(tc / dt))
        print(f"t={tc:>4}: pair-sum RMSE/L {rmse_over_L(pair[:k+1], meas[:k+1]):.5f}  "
              f"null {rmse_over_L(null[:k+1], meas[:k+1]):.5f}")
    # per-particle end-point error and min separation
    dmin = min(np.min([math.dist(pair[s][i], pair[s][j]) for i in range(3) for j in range(i+1, 3)]) for s in range(len(pair)))
    print("pair-sum min separation over run:", round(dmin, 3))
    print("end positions meas:", np.round(meas[-1], 3).tolist())
    print("end positions pair:", np.round(pair[-1], 3).tolist())


if __name__ == "__main__":
    main()
