"""Held-out test of H23 (B-B pair = A-A shape x one constant), scored 2026-11-30.

Pre-registered in labs/lab-b/analysis/prereg_BB_heldout_2026-11-29.json:
  - runs 2026-11-29/r3/lab-b/001 (B-B 45 deg, d0 6.0, T 12) and 002 (B-B 30 deg, d0 4.0, T 8);
  - each run fitted ALONE with one free rho (global across bands);
  - model d'' = -rho * S_AA(d) / d**2.5, S_AA = 2K(d), K from the P-0037 node table (flat outside 2.5..9);
  - pre-contact prefix only (samples before the first observed separation <= 2.0), t > 0;
  - d0 taken from the request, not the noisy first sample.
  Pass: |rho_hat - 0.3505| <= 0.015 for both runs AND RMS residual <= 0.10.
  Falsified otherwise.

Usage: python3 -I score_BB_heldout_2026-11-30.py <repo_root>   (needs numpy)
"""
import json, math, sys
import numpy as np

root = sys.argv[1]
R_NODES = np.array([2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0])
K_NODES = np.array([16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624])
RHO_PRE = 0.3505
H = 0.0025
SIG_SEP = math.sqrt(2) * 0.05


def S_AA(d):
    return 2.0 * np.interp(d, R_NODES, K_NODES)


def simulate(d0, rho, t_out):
    def rhs(d, v):
        return v, -rho * S_AA(d) / d ** 2.5
    d, v, t = d0, 0.0, 0.0
    out = []
    for T in t_out:
        while t < T - 1e-12:
            h = min(H, T - t)
            k1 = rhs(d, v)
            k2 = rhs(d + h / 2 * k1[0], v + h / 2 * k1[1])
            k3 = rhs(d + h / 2 * k2[0], v + h / 2 * k2[1])
            k4 = rhs(d + h * k3[0], v + h * k3[1])
            d += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
            v += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
            t += h
        out.append(d)
    return np.array(out)


def load(suf):
    req = json.load(open(f"{root}/requests/{suf}.json"))
    res = json.load(open(f"{root}/results/{suf}.json"))
    parts = req["setup"]["particles"]
    assert parts[0]["species"] == "B" and parts[1]["species"] == "B"
    p0, p1 = np.array(parts[0]["pos"]), np.array(parts[1]["pos"])
    u0 = (p1 - p0) / np.linalg.norm(p1 - p0)
    ts, ds = [], []
    for s in res["samples"]:
        p = s["particles"]
        ts.append(s["t"])
        ds.append(float(np.dot(np.array(p[1]["pos"]) - np.array(p[0]["pos"]), u0)))
    ts, ds = np.array(ts), np.array(ds)
    idx = np.where(ds <= 2.0)[0]
    stop = idx[0] if len(idx) else len(ds)
    mask = (ts > 0) & (np.arange(len(ts)) < stop)
    d0 = math.dist(parts[0]["pos"], parts[1]["pos"])
    return {"id": suf, "d0": float(d0), "t": ts[mask], "d": ds[mask],
            "t_contact": float(ts[stop]) if len(idx) else None, "n_total": len(ts)}


RUNS = sys.argv[2:] or ["2026-11-29/r3/lab-b/001", "2026-11-29/r3/lab-b/002"]
all_pass = True
for suf in RUNS:
    run = load(suf)
    d, t = run["d"], run["t"]

    def res(rho):
        return d - simulate(run["d0"], rho, t)

    # Gauss-Newton on one scalar rho, start at the pre-registered value
    x = RHO_PRE
    for _ in range(30):
        r0 = res(x)
        jac = (res(x + 1e-5) - r0) / 1e-5
        step = -float(jac @ r0) / float(jac @ jac)
        x += step
        if abs(step) < 1e-9:
            break
    r = res(x)
    jac = (res(x + 1e-5) - r) / 1e-5
    n = len(r)
    s2 = float(r @ r) / max(n - 1, 1)
    se = math.sqrt(s2 / float(jac @ jac))
    rms = math.sqrt(float(r @ r) / n)
    # rho-independent null: rho = 0 (free flight) for comparison
    rms_null = math.sqrt(float(np.sum((d - run["d0"]) ** 2)) / n) if n else float("nan")
    # RMS at the pre-registered rho
    rms_pre = math.sqrt(float(res(RHO_PRE) @ res(RHO_PRE)) / n)
    dev = abs(x - RHO_PRE)
    ok = dev <= 0.015 and rms <= 0.10
    all_pass &= ok
    print(f"{suf}: d0={run['d0']:.4f} T={run['t'][-1] if n else float('nan'):.3f} "
          f"contact_t={run['t_contact']} n_pre={n} of {run['n_total']} samples")
    print(f"  rho_hat = {x:.4f} +/- {se:.4f}   |rho_hat - 0.3505| = {dev:.4f} (limit 0.015)")
    print(f"  RMS resid (fit) = {rms:.4f}   RMS at pre-reg rho 0.3505 = {rms_pre:.4f}   "
          f"free-flight null RMS = {rms_null:.4f}   (tracker sep sd ~ {SIG_SEP:.3f})")
    print(f"  -> {'NOT FALSIFIED' if ok else 'FALSIFIED'} for this run")
print("HELD-OUT VERDICT:", "NOT FALSIFIED (both runs)" if all_pass else "FALSIFIED (at least one run)")
