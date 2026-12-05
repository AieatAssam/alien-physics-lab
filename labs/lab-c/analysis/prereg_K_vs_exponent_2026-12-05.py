"""PRE-REGISTRATION (lab-c, 2026-12-05). Written and fixed BEFORE any of the runs in requests/2026-12-05/r1/lab-c/ are read.

Question: across the P-0042 domain edge (r0 0.95 -> 1.05), is the apparent K-split (K-hat 3.70 at r0 0.95 vs 4.04 at
r0 1.05 under exponent 2.5, from 2026-12-04 r2 runs 001-008) a genuine K(r) trend, or an exponent error?

Design: 12 horizontal B-B pairs at rest, tracker, sample_dt 0.0003, duration 0.35, 4 replicates at each of
r0 = 0.95, 1.00, 1.05. Centres vary across the chamber so runs are not all at one spot.

Model family: relative separation s(t) obeys s'' = -2 K s**(-p), s(0) = r0, s'(0) = 0 (same form as P-0042's predict()).
  H_K  (K depends on r, exponent 2.5 fixed): per-run K-hat fitted at p = 2.5.
  H_p  (constant K, exponent error, p = 1.85 fixed): per-run K-hat fitted at p = 1.85.

Observable: d(t) = x1(t) - x0(t) (the pairs lie on the x axis; the centre of mass is fixed, so d = s along the axis).
Tracker noise is Gaussian sd 0.050 per coordinate, so d has unbiased noise sd about 0.07 per sample.

Fit window (fixed): samples with t <= 0.35 AND observed d(t) > 0.30 (pre-contact, as in the notebook rule).
Per-run K-hat: least squares of d_obs(t) against s_model(t; p, K, r0_request), grid K in [3.0, 5.0], step 0.002.
r0 is the request's exact initial separation (not fitted).

Pre-registered decision rule (group means over the 4 runs at each r0):
  Rule K(r): at p = 2.5, the 1.00 group mean lies within 0.05 of the midpoint of the 0.95 and 1.05 group means, AND
             (K-hat_1.05 - K-hat_0.95) >= 0.15. Verdict: K depends on r; constant-K claim contradicted at the edges.
  Rule p   : at p = 1.85, |K-hat_1.05 - K-hat_0.95| <= 0.05, AND the 1.00 group mean is within 0.05 of both.
             Verdict: a single K with a wrong exponent is consistent; the K(r) reading is not needed.
  Both or neither: INCONCLUSIVE. Report it as inconclusive, with the group means. Do not re-define the window or the grid.

Predicted separations are printed below for each hypothesis at the best-fit values from the existing 001-008 scan
(H0: p 2.5, K 3.81; H1: p 1.85, K 4.02), so the size of the discrimination is on record before the data.
"""
import math
import sys

import numpy as np

H_MAX = 1e-4
T_WIN = 0.35
D_CONTACT = 0.30
K_GRID = np.arange(3.0, 5.0 + 1e-9, 0.002)


def sep_curve(r0, p, K, ts):
    """Vectorized RK4 over an array of K values. Returns array shape (len(K), len(ts))."""
    K = np.asarray(K, dtype=float)
    s = np.full(K.shape, r0)
    v = np.zeros(K.shape)
    t = 0.0
    out = np.zeros((K.size, len(ts)))

    def acc(sv):
        return -2.0 * K / sv ** p

    for j, tt in enumerate(ts):
        while t < tt - 1e-12:
            dh = min(H_MAX, tt - t)
            k1s, k1v = v, acc(s)
            k2s, k2v = v + 0.5 * dh * k1v, acc(s + 0.5 * dh * k1s)
            k3s, k3v = v + 0.5 * dh * k2v, acc(s + 0.5 * dh * k2s)
            k4s, k4v = v + dh * k3v, acc(s + dh * k3s)
            s = s + dh / 6 * (k1s + 2 * k2s + 2 * k3s + k4s)
            v = v + dh / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
            t += dh
        out[:, j] = s
    return out


def fit_K(r0, p, t_obs, d_obs):
    """Least-squares K-hat over K_GRID on the pre-contact window. Returns (K_hat, n_samples)."""
    mask = (t_obs <= T_WIN + 1e-12) & (d_obs > D_CONTACT)
    ts = t_obs[mask]
    if ts.size < 10:
        return float("nan"), int(ts.size)
    with np.errstate(invalid="ignore", divide="ignore"):
        model = sep_curve(r0, p, K_GRID, ts)
    good = np.all(np.isfinite(model), axis=0)  # drop columns where a candidate K has s <= 0
    if good.sum() < 10:
        return float("nan"), int(good.sum())
    model = model[:, good]
    obs = d_obs[mask][good]
    sse = np.sum((model - obs[None, :]) ** 2, axis=1)
    return float(K_GRID[int(np.argmin(sse))]), int(ts.size)


def design():
    """Layouts: (group r0, centre x, centre y). Four centres per r0, all inside the chamber."""
    centres = [(3.0, 3.0), (6.5, 7.0), (4.0, 6.0), (7.0, 3.0)]
    rows = []
    for r0 in (0.95, 1.00, 1.05):
        for cx, cy in centres:
            rows.append((r0, cx, cy))
    return rows


if __name__ == "__main__":
    # Predicted-separation table for the record (no data read).
    ts = np.array([0.1, 0.2, 0.3, 0.32, 0.35])
    for r0 in (0.95, 1.05):
        h0 = sep_curve(r0, 2.5, [3.81], ts)[0]
        h1 = sep_curve(r0, 1.85, [4.02], ts)[0]
        print(f"r0={r0:.2f}  t={list(ts)}")
        print("  H0 (p 2.5, K 3.81):", np.round(h0, 4))
        print("  H1 (p 1.85, K 4.02):", np.round(h1, 4))
        print("  |H0-H1|:", np.round(np.abs(h0 - h1), 4))
    if len(sys.argv) > 1 and sys.argv[1] == "--design":
        for row in design():
            print(row)
    print("rows:", len(design()), "math.pi check", round(math.pi, 3))
