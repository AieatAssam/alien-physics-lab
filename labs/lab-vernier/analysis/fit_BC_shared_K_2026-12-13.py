"""Test whether the unified A-C shape K(r) also describes B-C pairs. Fits only c_B and c_C with K fixed to the A-C fit.

    a_i = c_i * K(r) / r^2.5 * u_{i->j},  K from unified_AC_params_2026-12-13.json (held fixed)
Free: c_B, c_C (two numbers). Runs: B-C runs we hold (2026-12-13/r1/004 T5, 2026-12-12/r3/005-007 T1.5 at rest,
2026-12-10/r1/007 T30 at rest at separation 6.0). Reports RMSE/L at t<=3, t<=5, t<=T.

Usage: python3 fit_BC_shared_K_2026-12-13.py <repo root> [--write-params out.json]
"""
import importlib.util
import json
import math
import os
import sys

import numpy as np
from scipy.optimize import least_squares

ROOT = sys.argv[1]
WRITE = sys.argv[sys.argv.index("--write-params") + 1] if "--write-params" in sys.argv else None
HERE = os.path.dirname(os.path.abspath(__file__))
sys.argv = [sys.argv[0], ROOT]
spec = importlib.util.spec_from_file_location("fitmod", os.path.join(HERE, "fit_unified_AC_2026-12-13.py"))
fm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fm)

P = json.load(open(os.path.join(HERE, "unified_AC_params_2026-12-13.json")))
NODES = np.array(P["nodes"])
KVAL = np.array(P["K"])
L = 10.0
H = 0.005
TMAX = 30.0

RUNS = [("2026-12-13", "r1", 4), ("2026-12-12", "r3", 5), ("2026-12-12", "r3", 6), ("2026-12-12", "r3", 7),
        ("2026-12-10", "r1", 7)]


def simulate(data, cB, cC):
    """Vectorised over runs. Species B -> cB, C -> cC. Returns traj (nsteps+1, n, 2, 2)."""
    n = len(data)
    pos = np.stack([d[1] for d in data])
    vel = np.stack([d[2] for d in data])
    coef = lambda sp: cB if sp == "B" else cC
    c0 = np.array([coef(d[0][0]) for d in data])
    c1 = np.array([coef(d[0][1]) for d in data])
    nsteps = int(round(TMAX / H))
    traj = np.zeros((nsteps + 1, n, 2, 2))
    traj[0] = pos

    def acc(Pp):
        dv = Pp[:, 1, :] - Pp[:, 0, :]
        r = np.maximum(np.sqrt((dv ** 2).sum(-1)), 1e-9)
        u = dv / r[:, None]
        h = np.interp(r, NODES, KVAL) / r ** 2.5
        return np.stack([(c0 * h)[:, None] * u, -(c1 * h)[:, None] * u], axis=1)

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


def report(data, cB, cC):
    traj = simulate(data, cB, cC)
    rows = []
    for j, (sp, p0, v0, ts, obs) in enumerate(data):
        idx = np.rint(ts / H).astype(int)
        err = traj[idx, j] - obs
        r = {tm: math.sqrt(np.mean(err[ts <= tm + 1e-9] ** 2)) / L for tm in (3.0, 5.0, float(ts[-1]))}
        rows.append((sp, float(np.hypot(*(p0[0] - p0[1]))), float(ts[-1]), r))
    return rows


def main():
    data = [fm.load(*k) for k in RUNS]

    def resid(th):
        traj = simulate(data, th[0], th[1])
        out = []
        for j, (sp, p0, v0, ts, obs) in enumerate(data):
            idx = np.rint(ts / H).astype(int)
            out.append((traj[idx, j] - obs).ravel())
        return np.concatenate(out)

    best = None
    for start in ((-4.3, -7.2), (-1.0, -2.0), (-8.0, -15.0), (-0.3, -0.6)):
        sol = least_squares(resid, np.array(start, float), x_scale="jac", max_nfev=60, diff_step=1e-4)
        if best is None or sol.cost < best.cost:
            best = sol
    cB, cC = best.x
    print(f"fit (K shared with A-C): c_B = {cB:.4f}, c_C = {cC:.4f}, c_B/c_C = {cB / cC:.4f}  "
          f"(mass ratio m_C/m_B predicted 0.423/0.716 = {0.423 / 0.716:.4f} if c_i ~ 1/m_i-type)")
    print(f"{'pair':>4} {'sep0':>5} {'T':>5} {'t<=3':>8} {'t<=5':>8} {'t<=T':>8}")
    for sp, sep, T, r in report(data, cB, cC):
        print(f"{''.join(sorted(sp)):>4} {sep:5.2f} {T:5.1f} {r[3.0]:8.4f} {r[5.0]:8.4f} {r[T]:8.4f}")
    if WRITE:
        json.dump({"c_B": cB, "c_C": cC, "K_shared_from": "unified_AC_params_2026-12-13.json"}, open(WRITE, "w"), indent=2)
        print("wrote", WRITE)


if __name__ == "__main__":
    main()
