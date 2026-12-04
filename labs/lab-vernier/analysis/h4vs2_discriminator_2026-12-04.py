"""H_4vs2 discriminator: pre-registered decision (notebook, round 3).

Pair 0-1 (B at (1.5,1.5) and (2.5,1.5)) fitted with the pre-registered vector least squares:
d(t) = p1 - p0 against s(t) * e, e the unit initial direction from the REQUEST,
s'' = -2K / s^2.5, s(0)=1, s'(0)=0.

M_a = mean K over pair-alone runs 2026-12-03/r3 001-003.
M_4 = mean K over four-body runs 2026-12-01/r3 013-014 and 2026-12-03/r3 004-005 (pair 0-1).
D = M_4 - M_a. Decision: |D| < 0.03 -> no detectable context effect.
Usage: python3 -I h4vs2_discriminator_2026-12-04.py <repo_root>
"""
import json, math, os, sys

ROOT = sys.argv[1]


def model_series(K, ts, h=2e-4):
    s, v, t, out = 1.0, 0.0, 0.0, []
    a = lambda x: -2 * K / x ** 2.5
    for tt in sorted(ts):
        while t < tt - 1e-12:
            dh = min(h, tt - t)
            k1s, k1v = v, a(s)
            k2s, k2v = v + 0.5 * dh * k1v, a(s + 0.5 * dh * k1s)
            k3s, k3v = v + 0.5 * dh * k2v, a(s + 0.5 * dh * k2s)
            k4s, k4v = v + dh * k3v, a(s + dh * k3s)
            s += dh / 6 * (k1s + 2 * k2s + 2 * k3s + k4s)
            v += dh / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
            t += dh
        out.append(s)
    return out


def load_pair01(rel, n):
    rq = json.load(open(os.path.join(ROOT, "requests", rel, f"{n}.json")))
    rs = json.load(open(os.path.join(ROOT, "results", rel, f"{n}.json")))
    p = rq["setup"]["particles"]
    assert p[0]["species"] == "B" and p[1]["species"] == "B"
    dx, dy = p[1]["pos"][0] - p[0]["pos"][0], p[1]["pos"][1] - p[0]["pos"][1]
    r = math.hypot(dx, dy)
    e = (dx / r, dy / r)
    ts, d = [], []
    for smp in rs["samples"]:
        if smp["t"] <= 0:
            continue
        q = smp["particles"]
        ts.append(smp["t"])
        d.append((q[1]["pos"][0] - q[0]["pos"][0], q[1]["pos"][1] - q[0]["pos"][1]))
    return rs["status"], e, r, ts, d


def sse(K, ts, d, e):
    pred = model_series(K, ts)
    return sum((dx - s * e[0]) ** 2 + (dy - s * e[1]) ** 2 for (dx, dy), s in zip(d, pred))


def fit(ts, d, e, lo=3.5, hi=4.1, n=241):
    grid = [lo + (hi - lo) * i / (n - 1) for i in range(n)]
    vals = [sse(K, ts, d, e) for K in grid]
    i = min(range(n), key=lambda j: vals[j])
    dK = grid[1] - grid[0]
    if 0 < i < n - 1:
        y0, y1, y2 = vals[i - 1], vals[i], vals[i + 1]
        Kf = grid[i] + 0.5 * dK * (y0 - y2) / (y0 - 2 * y1 + y2)
    else:
        Kf = grid[i]
    s2 = sse(Kf, ts, d, e)
    sig2 = s2 / (2 * len(ts))
    d2 = (sse(Kf + 0.01, ts, d, e) - 2 * s2 + sse(Kf - 0.01, ts, d, e)) / 0.01 ** 2
    se = math.sqrt(2 * sig2 / d2) if d2 > 0 else float("nan")
    return Kf, se, math.sqrt(sig2)


def run_group(label, runs):
    Ks = []
    for rel, n in runs:
        status, e, r, ts, d = load_pair01(rel, n)
        K, se, sd = fit(ts, d, e)
        Ks.append(K)
        print(f"{label} {rel}/{n}: status={status} r0={r:.4f} K={K:.4f} SE(curv)={se:.4f} resid sd/coord={sd:.4f}")
    m = sum(Ks) / len(Ks)
    sdv = math.sqrt(sum((k - m) ** 2 for k in Ks) / (len(Ks) - 1)) if len(Ks) > 1 else float("nan")
    print(f"{label} mean K={m:.4f} sd={sdv:.4f} SE(mean, empirical)={sdv / math.sqrt(len(Ks)):.4f} n={len(Ks)}\n")
    return m, sdv / math.sqrt(len(Ks)), Ks


Ma, sea, _ = run_group("PAIR-ALONE", [("2026-12-03/r3/lab-vernier", n) for n in ("001", "002", "003")])
M4, se4, _ = run_group("FOUR-BODY", [("2026-12-01/r3/lab-vernier", "013"), ("2026-12-01/r3/lab-vernier", "014"),
                                     ("2026-12-03/r3/lab-vernier", "004"), ("2026-12-03/r3/lab-vernier", "005")])
D = M4 - Ma
seD = math.sqrt(sea ** 2 + se4 ** 2)
print(f"M_a={Ma:.4f} (+/-{sea:.4f})  M_4={M4:.4f} (+/-{se4:.4f})  D=M_4-M_a={D:+.4f} (+/-{seD:.4f} approx)")
if abs(D) < 0.03:
    verdict = "no detectable context effect (|D| < 0.03)"
elif D >= 0.03:
    verdict = "four-body context effect, direction as found (D >= 0.03)"
else:
    verdict = "four-body K below pair-alone by >= 0.03 (not pre-registered direction)"
print("pre-registered decision:", verdict)
if Ma >= 0.0 and Ma >= 3.87 and M4 >= 3.87:
    print("note: both M_a and M_4 >= 3.87 -> location effect or common fluctuation (report as open)")
