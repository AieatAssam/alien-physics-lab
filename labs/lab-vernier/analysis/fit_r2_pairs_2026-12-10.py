"""Fit a constant-K two-body law to round-2 pair runs (2026-12-10/r2/lab-vernier/001-008).
Model (relative coordinate, equal masses, starts at rest at the design separation):
    s'' = -K / s^2.5,  K > 0 attractive, K < 0 repulsive.
K is the coefficient of the relative acceleration (the notebook table convention is assumed to be the same).
Fit window = full run (T = 0.6 or 0.3). Separation is taken from tracker positions; noise sd ~0.07 on separation.
Run: python3 -I fit_r2_pairs_2026-12-10.py"""
import json, math
import numpy as np

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
RIDS = [f"2026-12-10/r2/lab-vernier/{i:03d}" for i in range(1, 9)]


def integrate(s0, K, ts, h=2e-4):
    """RK4 integration of s'' = -K/s^2.5 with s(0)=s0, s'(0)=0. Returns s at times ts.
    If the trial K drives s to <= 0.05 (collapse), returns a large constant so the fit rejects it."""
    out, s, v, t = [], s0, 0.0, 0.0
    f = lambda s: -K / max(s, 0.05) ** 2.5
    for target in ts:
        while t < target - 1e-12:
            hh = min(h, target - t)
            k1v = f(s); k1s = v
            k2v = f(s + hh / 2 * k1s); k2s = v + hh / 2 * k1v
            k3v = f(s + hh / 2 * k2s); k3s = v + hh / 2 * k2v
            k4v = f(s + hh * k3s); k4s = v + hh * k3v
            s += hh / 6 * (k1s + 2 * k2s + 2 * k3s + k4s)
            v += hh / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
            t += hh
            if s <= 0.05:
                return np.full(len(ts), 1e3)
        out.append(s)
    return np.array(out)


def load(rid):
    rq = json.load(open(f"{ROOT}/requests/{rid}.json"))
    rs = json.load(open(f"{ROOT}/results/{rid}.json"))
    parts = rq["setup"]["particles"]
    s0 = math.dist(parts[0]["pos"], parts[1]["pos"])
    ts = np.array([s["t"] for s in rs["samples"]])[1:]
    sobs = np.array([math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]) for s in rs["samples"]])[1:]
    labels = "".join(p["species"] for p in parts)
    return rq, s0, ts, sobs, labels, rq["setup"]["particles"]


def fit_K(s0, ts, sobs):
    grid = np.arange(-60.0, 60.0001, 0.1)
    rms = np.array([np.sqrt(np.mean((integrate(s0, K, ts, h=1e-3) - sobs) ** 2)) for K in grid])
    k = int(np.argmin(rms))
    lo, hi = grid[max(k - 1, 0)], grid[min(k + 1, len(grid) - 1)]
    fine = np.linspace(lo, hi, 41)
    # rms over the coarse grid: keep finite values only
    rf = np.array([np.sqrt(np.mean((integrate(s0, K, ts, h=1e-3) - sobs) ** 2)) for K in fine])
    j = int(np.argmin(rf))
    return fine[j], rf[j]


if __name__ == "__main__":
    for rid in RIDS:
        rq, s0, ts, sobs, labels, parts = load(rid)
        K, rmsK = fit_K(s0, ts, sobs)
        rms0 = np.sqrt(np.mean((s0 - sobs) ** 2))
        # 1-sigma-ish band: K where rms rises by 0.02 (search a coarse grid)
        print(f"{rid} {labels} s0={s0:.2f} T={ts[-1]:.2f} K_fit={K:+.2f} rms_resid={rmsK:.4f} "
              f"null_rms(K=0 vs obs)={rms0:.4f} min_obs_sep={sobs.min():.3f} max_obs_sep={sobs.max():.3f} "
              f"orientation={'vertical' if abs(parts[0]['pos'][0]-parts[1]['pos'][0])<1e-9 else 'horizontal'}")
