"""Score a charge-mass pair law on EVERY two-particle run we hold (all species pairs). No new experiments.

Law (P-0036 / lab-c form, species-pair product):
    a_i = (q_i q_j / m_i) * K(r) / r^2.5 * u_{i->j},   u_{i->j} = unit vector from i to j
    K(r): piecewise linear, nodes and values from unified_AC_params_2026-12-13.json (A-C fit, held fixed)
    q_A = 1, m_A = 1 (scale fixed by K); q_C, q_B, m_B, m_C from the B-C/A-C ratios (values below).
Walls elastic at 0 and 10. RK4, step H = 0.0025 (sample times are multiples of 0.0025 for every run here).

Usage: python3 -I score_charge_mass_all_pairs_2026-12-13.py <repo root> [params json]
Prints RMSE/L at t<=3, t<=5, t<=T for each run, grouped by species pair.
"""
import glob
import json
import math
import os
import sys

import numpy as np

ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
KP = json.load(open(os.path.join(HERE, "unified_AC_params_2026-12-13.json")))
NODES = np.array(KP["nodes"])
KVAL = np.array(KP["K"])
L = 10.0
H = 0.0025

# charge-mass values (from the A-C and B-C fits; q_A = m_A = 1)
Q = {"A": 1.0, "B": 0.512, "C": -0.503}
M = {"A": 1.0, "B": 0.768, "C": 0.422}


def load_all():
    runs = []
    for f in sorted(glob.glob(os.path.join(ROOT, "requests", "*", "*", "lab-vernier", "*.json"))):
        date_rnd = f.split(os.sep)[-4:-1]  # date, round, lab
        req = json.load(open(f))
        ps = req["setup"]["particles"]
        if len(ps) != 2:
            continue
        resf = f.replace(os.sep + "requests" + os.sep, os.sep + "results" + os.sep)
        if not os.path.exists(resf):
            continue
        res = json.load(open(resf))
        if not res.get("samples"):
            continue
        sp = [p["species"] for p in ps]
        p0 = np.array([p["pos"] for p in ps], float)
        v0 = np.array([p["vel"] for p in ps], float)
        ts = np.array([s["t"] for s in res["samples"]])
        obs = np.array([[pp["pos"] for pp in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]], float)
        runs.append({"id": f"{date_rnd[0]}/{date_rnd[1]}/{os.path.basename(f)[:-5]}", "sp": sp, "p0": p0, "v0": v0,
                     "ts": ts, "obs": obs})
    return runs


EPS = 0.0  # softening length: force = c K(r) dv / (r^2 + EPS^2)^1.75 ; EPS=0 gives K/r^2.5 * u


def simulate(runs, Q, M, K_nodes=NODES, K_vals=KVAL, eps=None):
    eps = EPS if eps is None else eps
    n = len(runs)
    T = max(r["ts"][-1] for r in runs)
    nsteps = int(round(T / H))
    pos = np.stack([r["p0"] for r in runs])
    vel = np.stack([r["v0"] for r in runs])
    qi = np.array([[Q[r["sp"][0]], Q[r["sp"][1]]] for r in runs])
    mi = np.array([[M[r["sp"][0]], M[r["sp"][1]]] for r in runs])
    # coefficient for particle i: q_i q_j / m_i
    cc = np.stack([qi[:, 0] * qi[:, 1] / mi[:, 0], qi[:, 0] * qi[:, 1] / mi[:, 1]], axis=1)
    traj = np.zeros((nsteps + 1, n, 2, 2))
    traj[0] = pos

    def acc(P):
        dv = P[:, 1, :] - P[:, 0, :]
        r2 = (dv ** 2).sum(-1)
        r = np.maximum(np.sqrt(r2), 1e-9)
        K = np.interp(r, K_nodes, K_vals)
        g = K / (r2 + eps ** 2) ** 1.75  # times dv gives K/r^2.5 * u when eps=0
        a0 = (cc[:, 0] * g)[:, None] * dv
        a1 = (cc[:, 1] * g)[:, None] * (-dv)
        return np.stack([a0, a1], axis=1)

    for s in range(1, nsteps + 1):
        k1v = vel
        k1a = acc(pos)
        p2 = pos + 0.5 * H * k1v
        v2 = vel + 0.5 * H * k1a
        k2v, k2a = v2, acc(p2)
        p3 = pos + 0.5 * H * k2v
        v3 = vel + 0.5 * H * k2a
        k3v, k3a = v3, acc(p3)
        p4 = pos + H * k3v
        v4 = vel + H * k3a
        k4v, k4a = v4, acc(p4)
        pos = pos + H / 6.0 * (k1v + 2 * k2v + 2 * k3v + k4v)
        vel = vel + H / 6.0 * (k1a + 2 * k2a + 2 * k3a + k4a)
        lo = pos < 0.0
        hi = pos > L
        pos = np.where(lo, -pos, pos)
        pos = np.where(hi, 2 * L - pos, pos)
        vel = np.where(lo | hi, -vel, vel)
        traj[s] = pos
    return traj


def report(runs, traj):
    rows = []
    for j, r in enumerate(runs):
        idx = np.rint(r["ts"] / H).astype(int)
        err = traj[idx, j] - r["obs"]
        T = r["ts"][-1]
        def rm(tm):
            m = r["ts"] <= tm + 1e-9
            return math.sqrt(np.mean(err[m] ** 2)) / L
        rows.append((r, rm(3.0), rm(5.0), rm(T), float(np.hypot(*(r["p0"][0] - r["p0"][1]))),
                     float(max(np.hypot(*v) for v in r["v0"]))))
    return rows


def main():
    runs = load_all()
    eps = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    traj = simulate(runs, Q, M, eps=eps)
    rows = report(runs, traj)
    print(f"{'run':>26} {'pair':>4} {'sep0':>5} {'T':>5} {'v0':>5} {'t<=3':>8} {'t<=5':>8} {'t<=T':>8}")
    for r, a, b, c, sep, vmax in sorted(rows, key=lambda x: ("".join(sorted(x[0]["sp"])), x[0]["id"])):
        print(f"{r['id']:>26} {''.join(sorted(r['sp'])):>4} {sep:5.2f} {r['ts'][-1]:5.1f} {vmax:5.2f} {a:8.4f} {b:8.4f} {c:8.4f}")


if __name__ == "__main__":
    main()
