"""Monte Carlo check of the per-run K estimator used in fitK_P0042_2026-12-04.py (lab-b, 2026-12-04).

Synthetic pair at rest, true K = 3.86 (the P-0042 constant), noise on the relative vector d = p1 - p0
of sd 0.0713 per coordinate (the residual level seen in the edge runs), T = 0.3, sample_dt 0.00015.
Fits K with the same estimator and reports the mean and sd of the fitted K at r0 = 0.955, 1.00, 1.045.
If the mean is near 3.86 at all three r0, the estimator is unbiased at this noise and the edge
difference in the real data is not an estimator artefact.

Usage: python3 -I mc_K_bias_2026-12-04.py
"""
import math
import random
import statistics

L = 10.0
H = 0.00015 / 4
T = 0.3
DT = 0.00015
N = 2000
SIG = 0.0713
K_TRUE = 3.86
NREP = 30


def sep_series(r0, K, n):
    per = 4

    def acc(s):
        return -2.0 * K / s ** 2.5

    s, v = r0, 0.0
    out = []
    for _ in range(n):
        for _ in range(per):
            k1s, k1v = v, acc(s)
            k2s, k2v = v + 0.5 * H * k1v, acc(s + 0.5 * H * k1s)
            k3s, k3v = v + 0.5 * H * k2v, acc(s + 0.5 * H * k2s)
            k4s, k4v = v + H * k3v, acc(s + H * k3s)
            s += H / 6 * (k1s + 2 * k2s + 2 * k3s + k4s)
            v += H / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        out.append(s)
    return out


def ss(K, dat, r0):
    s = sep_series(r0, K, N)
    tot = 0.0
    for (dx, dy), sk in zip(dat, s):
        tot += (dx - sk) ** 2 + dy ** 2  # e = (1, 0)
    return tot


def fit(dat, r0):
    lo, hi = 2.5, 5.5
    g = (math.sqrt(5) - 1) / 2
    a, b = lo, hi
    c, d = b - g * (b - a), a + g * (b - a)
    fc, fd = ss(c, dat, r0), ss(d, dat, r0)
    for _ in range(60):
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - g * (b - a)
            fc = ss(c, dat, r0)
        else:
            a, c, fc = c, d, fd
            d = a + g * (b - a)
            fd = ss(d, dat, r0)
        if abs(b - a) < 1e-6:
            break
    return (a + b) / 2


rng = random.Random(20261204)
for r0 in (0.955, 1.00, 1.045):
    s_true = sep_series(r0, K_TRUE, N)
    fits = []
    for _ in range(NREP):
        dat = [(s + rng.gauss(0, SIG), rng.gauss(0, SIG)) for s in s_true]
        fits.append(fit(dat, r0))
    m = statistics.mean(fits)
    sd = statistics.stdev(fits)
    print(f"r0={r0:.3f}  true K={K_TRUE}  mean fit K={m:.4f}  sd={sd:.4f}  se_mean={sd/math.sqrt(NREP):.4f}  n={NREP}")
