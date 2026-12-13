"""Score the pre-registered at-rest pair laws against moving-pair runs 2026-12-13/r1/lab-vernier/001-004.

Pre-registered (fixed before results, see NOTEBOOK.md):
  A-C: k_A = -6.9, k_C = -16.5, p = 2.3   (a_i = k_i * u_{i->j} / r^p ; negative = repulsive)
  B-C: k_B = -4.3, k_C = -7.2,  p = 2.1
Falsifier: RMSE/L above 0.02 at t <= 3 -> at-rest law does not extend to motion.
           RMSE/L <= 0.01 for t <= 5 -> supports the extension.

Also reports the zero-force null (straight-line motion) so the force is shown to be detected.
Pure python (no numpy). Usage: python3 -I score_moving_pairs_2026-12-13.py <repo root>
"""
import json
import math
import os
import sys

ROOT = sys.argv[1]
L = 10.0
DT = 0.001  # fine RK4 step; samples are at 0.01 multiples
WALLS = True  # chamber walls reflect (elastic); set False to see the wall-free prediction
RES = os.path.join(ROOT, "results", "2026-12-13", "r1", "lab-vernier")
REQ = os.path.join(ROOT, "requests", "2026-12-13", "r1", "lab-vernier")

LAWS = {
    "AC": {"A": -6.9, "C": -16.5, "p": 2.3},
    "BC": {"B": -4.3, "C": -7.2, "p": 2.1},
}


def accel(pos, species, law):
    # two particles; each accelerates along u_{i->j} with coefficient k_i / r^p
    (x1, y1), (x2, y2) = pos
    dx, dy = x2 - x1, y2 - y1
    r = max(math.hypot(dx, dy), 1e-9)
    ux, uy = dx / r, dy / r
    f = 1.0 / r ** law["p"]
    k1 = law[species[0]]
    k2 = law[species[1]]
    return [(k1 * f * ux, k1 * f * uy), (-k2 * f * ux, -k2 * f * uy)]


def simulate(p0, v0, species, law, t_obs):
    if law is None:
        acc = lambda pos: [(0.0, 0.0), (0.0, 0.0)]
    else:
        acc = lambda pos: accel(pos, species, law)
    pos = [list(p) for p in p0]
    vel = [list(v) for v in v0]
    out = []
    t = 0.0
    for tt in t_obs:
        while t + 1e-12 < tt:
            h = min(DT, tt - t)

            def deriv(P, V):
                A = acc(P)
                return V, A

            k1v, k1a = deriv(pos, vel)
            p2 = [[pos[i][c] + 0.5 * h * k1v[i][c] for c in range(2)] for i in range(2)]
            v2 = [[vel[i][c] + 0.5 * h * k1a[i][c] for c in range(2)] for i in range(2)]
            k2v, k2a = deriv(p2, v2)
            p3 = [[pos[i][c] + 0.5 * h * k2v[i][c] for c in range(2)] for i in range(2)]
            v3 = [[vel[i][c] + 0.5 * h * k2a[i][c] for c in range(2)] for i in range(2)]
            k3v, k3a = deriv(p3, v3)
            p4 = [[pos[i][c] + h * k3v[i][c] for c in range(2)] for i in range(2)]
            v4 = [[vel[i][c] + h * k3a[i][c] for c in range(2)] for i in range(2)]
            k4v, k4a = deriv(p4, v4)
            for i in range(2):
                for c in range(2):
                    pos[i][c] += h / 6.0 * (k1v[i][c] + 2 * k2v[i][c] + 2 * k3v[i][c] + k4v[i][c])
                    vel[i][c] += h / 6.0 * (k1a[i][c] + 2 * k2a[i][c] + 2 * k3a[i][c] + k4a[i][c])
            if WALLS:
                # elastic reflection at the chamber walls [0, L]^2 (particles stay in the chamber)
                for i in range(2):
                    for c in range(2):
                        if pos[i][c] < 0.0:
                            pos[i][c] = -pos[i][c]
                            vel[i][c] = -vel[i][c]
                        elif pos[i][c] > L:
                            pos[i][c] = 2 * L - pos[i][c]
                            vel[i][c] = -vel[i][c]
            t += h
        out.append([list(pos[0]), list(pos[1])])
    return out


def load(k):
    req = json.load(open(os.path.join(REQ, f"{k:03d}.json")))
    res = json.load(open(os.path.join(RES, f"{k:03d}.json")))
    ps = req["setup"]["particles"]
    species = [p["species"] for p in ps]
    p0 = [p["pos"] for p in ps]
    v0 = [p["vel"] for p in ps]
    t, obs = [], []
    for s in res["samples"]:
        t.append(s["t"])
        pts = sorted(s["particles"], key=lambda q: q["id"])
        obs.append([pp["pos"] for pp in pts])
    return species, p0, v0, t, obs


def rmse_over(pred, obs, t, tmax):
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


def bias_over(pred, obs, t, tmax):
    # mean signed residual of the model vs data (x and y, both particles)
    s, n = 0.0, 0
    for tt, pr, ob in zip(t, pred, obs):
        if tt > tmax + 1e-9:
            continue
        for i in range(2):
            for c in range(2):
                s += pr[i][c] - ob[i][c]
                n += 1
    return s / n


def main():
    print(f"{'run':>3} {'pair':>4} {'law':>10} {'RMSE/L t<=3':>12} {'RMSE/L t<=5':>12} {'null t<=3':>10} {'null t<=5':>10} {'bias t<=5':>10} {'verdict(t<=3)':>14}")
    for k in range(1, 5):
        species, p0, v0, t, obs = load(k)
        pair = "".join(sorted(species))
        law = LAWS.get(pair)
        pred = simulate(p0, v0, species, law, t)
        null = simulate(p0, v0, species, None, t)
        r3 = rmse_over(pred, obs, t, 3.0)
        r5 = rmse_over(pred, obs, t, 5.0)
        n3 = rmse_over(null, obs, t, 3.0)
        n5 = rmse_over(null, obs, t, 5.0)
        b5 = bias_over(pred, obs, t, 5.0)
        verdict = "FAIL (>0.02)" if r3 > 0.02 else ("supports (<=0.01)" if r5 <= 0.01 else "inconclusive")
        print(f"{k:>3} {pair:>4} {str(law and {kk: vv for kk, vv in law.items()}):>10} {r3:12.4f} {r5:12.4f} {n3:10.4f} {n5:10.4f} {b5:10.4f} {verdict:>14}")
    print()
    print("Samples per run: t from", t[0], "to", t[-1], "n =", len(t))


if __name__ == "__main__":
    main()
