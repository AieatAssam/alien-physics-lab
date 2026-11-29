"""Score B-B pair runs against the A-A reference shape, per separation band (H23), 2026-11-29.

Pre-registered in labs/lab-b/analysis/prereg_BB_long_2026-11-28.json:
  - use only the pre-contact prefix (samples before the first observed separation <= 2.0);
  - reference S_AA(r) = 2 K(r), K from the P-0037 node table (flat outside 2.5..9);
  - model: relative coordinate d'' = -rho(d) * S_AA(d) / d**2.5 (equal masses, both at rest),
    rho piecewise constant on bands [8,9.5), [6,8), [4,6), [2,4), fitted jointly across runs;
  - tracker noise taken as 0.05 per coordinate, so separation sd ~ 0.071 (used for SEs only).

Runs: 2026-11-28/r2/lab-b/007 (B-B horizontal, T 40), 008 (B-B vertical, T 40),
      2026-11-27/r3/lab-b/001 (B-B horizontal, T 12), 003 (B-B vertical, T 12).
Usage: python3 -I score_BB_long_2026-11-29.py <repo_root>   (needs numpy)
"""
import json, math, sys, os
import numpy as np

root = sys.argv[1]
R_NODES = np.array([2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0])
K_NODES = np.array([16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624])
BANDS = [(8.0, 9.5), (6.0, 8.0), (4.0, 6.0), (2.0, 4.0)]
H = 0.0025
SIG_SEP = math.sqrt(2) * 0.05

def S_AA(d):
    return 2.0 * np.interp(d, R_NODES, K_NODES)

def band_index(d):
    for k, (lo, hi) in enumerate(BANDS):
        if lo <= d < hi:
            return k
    return 0 if d >= 9.5 else 3

def rhs(d, v, rho):
    return v, -rho[band_index(d)] * S_AA(d) / d ** 2.5

def simulate(d0, rho, t_out):
    """Integrate from rest at d0; return separation at times t_out (sorted, t_out[0] > 0)."""
    d, v, t = d0, 0.0, 0.0
    out = []
    for T in t_out:
        while t < T - 1e-12:
            h = min(H, T - t)
            k1 = rhs(d, v, rho)
            k2 = rhs(d + h / 2 * k1[0], v + h / 2 * k1[1], rho)
            k3 = rhs(d + h / 2 * k2[0], v + h / 2 * k2[1], rho)
            k4 = rhs(d + h * k3[0], v + h * k3[1], rho)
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
    # central pair from rest: the line of centres is fixed, so project onto the initial unit vector
    p0, p1 = np.array(parts[0]["pos"]), np.array(parts[1]["pos"])
    u0 = (p1 - p0) / np.linalg.norm(p1 - p0)
    ts, ds = [], []
    for s in res["samples"]:
        p = s["particles"]
        d = float(np.dot(np.array(p[1]["pos"]) - np.array(p[0]["pos"]), u0))
        ts.append(s["t"]); ds.append(d)
    ts, ds = np.array(ts), np.array(ds)
    # pre-contact prefix: stop before first observed separation <= 2.0
    idx = np.where(ds <= 2.0)[0]
    stop = idx[0] if len(idx) else len(ds)
    mask = (ts > 0) & (np.arange(len(ts)) < stop)
    # d0 from the setup (true initial separation), not the noisy first sample
    d0 = math.dist(parts[0]["pos"], parts[1]["pos"])
    return {"id": suf, "d0": float(d0), "t": ts[mask], "d": ds[mask], "t_contact": float(ts[stop]) if len(idx) else None}

RUNS = sys.argv[2:] or ["2026-11-28/r2/lab-b/007", "2026-11-28/r2/lab-b/008",
        "2026-11-27/r3/lab-b/001", "2026-11-27/r3/lab-b/003"]
data = [load(s) for s in RUNS]

def residuals(theta):
    rho = np.array(theta)
    r = []
    for run in data:
        pred = simulate(run["d0"], rho, run["t"])
        r.append(run["d"] - pred)
    return np.concatenate(r)

# Gauss-Newton with numeric Jacobian, starting at rho = 1/2.4 ~ 0.35 (charge-mass guess) in every band
theta = np.full(4, 0.35)
for it in range(12):
    r0 = residuals(theta)
    J = np.zeros((len(r0), 4))
    for j in range(4):
        dth = np.zeros(4); dth[j] = 1e-4
        J[:, j] = (residuals(theta + dth) - r0) / 1e-4
    step, *_ = np.linalg.lstsq(J, -r0, rcond=None)
    theta = theta + step
    if np.max(np.abs(step)) < 1e-6:
        break

r = residuals(theta)
n, p = len(r), 4
s2 = float(r @ r) / (n - p)
cov = s2 * np.linalg.inv(J.T @ J)
se = np.sqrt(np.diag(cov))
rms = math.sqrt(float(r @ r) / n)

# which bands contain data (samples per band, pooled)
counts = [0, 0, 0, 0]
for run in data:
    for d in run["d"]:
        counts[band_index(d)] += 1

print("runs (pre-contact samples):", [(x["id"], len(x["t"]), x["t_contact"]) for x in data])
print("samples per band [8,9.5),[6,8),[4,6),[2,4):", counts)
for k, (lo, hi) in enumerate(BANDS):
    print(f"  band [{lo},{hi}): rho = S_BB/S_AA = {theta[k]:.4f} +/- {se[k]:.4f}" if counts[k] else f"  band [{lo},{hi}): no data")
print(f"residual RMS on separation: {rms:.4f} (tracker sep sd ~ {SIG_SEP:.3f}); fitted s = {math.sqrt(s2):.4f}")
np.save(os.path.join(os.path.dirname(__file__), "score_BB_long_2026-11-29_theta.npy"), theta)

# pooled single-ratio fit (one rho for all bands) and per-orientation check
def res_global(x):
    return residuals([x] * 4)  # same ratio in every band
x = 0.35
for it in range(12):
    r0 = res_global(x)
    jj = (res_global(x + 1e-4) - r0) / 1e-4
    step = -float(jj @ r0) / float(jj @ jj)
    x += step
    if abs(step) < 1e-7:
        break
rg = res_global(x)
jj = (res_global(x + 1e-4) - rg) / 1e-4
se_g = math.sqrt(float(rg @ rg) / (len(rg) - 1) / float(jj @ jj))
print(f"pooled single rho = {x:.4f} +/- {se_g:.4f} (pre-contact, separations ~9 to 2)")
print(f"charge-mass predictions: q_B^2/m_B = {0.25/0.7085:.4f} (m_B 0.7085), {0.25/0.72:.4f} (m_B 0.72)")
# H23 pre-registered tests: [2,4) vs [6,8) and [4,6) vs [6,8), combined SE > 3 falsifies
def z(i, j):
    return (theta[i] - theta[j]) / math.sqrt(se[i] ** 2 + se[j] ** 2)
print(f"H23 z([2,4) vs [6,8)) = {z(3, 1):+.2f}; z([4,6) vs [6,8)) = {z(2, 1):+.2f}; limit |z| < 3")
