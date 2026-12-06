"""Round-3 (2026-12-05) follow-up checks. Written 2026-12-06.

(a) Exponent check on separation-map runs 003-006 (four B pairs at rest, T 0.3): scan p in {1.8, 2.1, 2.5}
    with constant K per (run, p). Reports the best K and rms residual per p.
(b) Relative-velocity test (009 pair (2,3) starts with s'(0) = +0.6). Model: K(r) = K0 * (r/3)^x fitted on
    rest / co-moving pairs (007 both pairs, 008 both pairs, 009 pair (0,1)). Then predict 009 pair (2,3)
    with its own initial relative velocity and compare residuals. Velocity independence predicts residual
    rms at tracker-noise level (sd of a separation difference ~0.07, rms ~0.07) and mean near zero.
Usage: python3 -I velocity_and_exponent_2026-12-06.py <repo_root>
"""
import json
import math
import os
import sys

repo = sys.argv[1]
RES = os.path.join(repo, "results", "2026-12-05", "r3", "lab-vernier")
H = 2e-4


def load(rid):
    return json.load(open(os.path.join(RES, rid + ".json")))


def sep_series(res, a, b):
    out = []
    for s in res["samples"]:
        p = {q["id"]: q["pos"] for q in s["particles"]}
        out.append((s["t"], math.dist(p[a], p[b])))
    return out


def ode_general(r0, v0, Kfun, p_or_none, T, h):
    """Pair separation; Kfun(s) gives K at separation s; force = K(s)/s^p (p fixed 2.5 unless p_or_none given)."""
    p = 2.5 if p_or_none is None else p_or_none
    s, v, out = r0, v0, []
    acc = lambda x: -2.0 * Kfun(x) / x ** p
    for _ in range(int(round(T / h)) + 1):
        out.append(s)
        k1s, k1v = v, acc(s)
        k2s, k2v = v + 0.5 * h * k1v, acc(s + 0.5 * h * k1s)
        k3s, k3v = v + 0.5 * h * k2v, acc(s + 0.5 * h * k2s)
        k4s, k4v = v + h * k3v, acc(s + h * k3s)
        s += h / 6 * (k1s + 2 * k2s + 2 * k3s + k4s)
        v += h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        if s < 0.02:
            break
    return out


def sse_pairs(pairs, K0, x, h=1e-3, smin=0.25):
    """pairs: list of (series, r0, v0). Returns (mean residual, rms residual, n)."""
    tot, tot2, n = 0.0, 0.0, 0
    for ser, r0, v0 in pairs:
        mod = ode_general(r0, v0, lambda s: K0 * (s / 3.0) ** x, None, 1.5 + 0.01, h)
        for t, sm in ser:
            if t <= 0 or t > 1.5 + 1e-9:
                continue
            idx = min(int(round(t / h)), len(mod) - 1)
            sp = mod[idx]
            if sp < smin:
                continue
            d = sm - sp
            tot += d
            tot2 += d * d
            n += 1
    return tot / n, math.sqrt(tot2 / n), n


if __name__ == "__main__":
    # (a) exponent scan, constant K per run, separation map runs
    print("(a) Exponent scan, runs 003-006 (four B pairs each, T 0.3, window t <= 0.3, s >= 0.25)")
    for rid, r0 in [("003", 0.6), ("004", 0.85), ("005", 0.85), ("006", 1.5)]:
        res = load(rid)
        pairs = [sep_series(res, a, b) for a, b in [(0, 1), (2, 3), (4, 5), (6, 7)]]
        best_by_p = []
        for p in (1.8, 2.1, 2.5):
            best = None
            for i in range(0, 80):
                K = 1.0 + 0.1 * i
                se, n = 0.0, 0
                mods = ode_general(r0, 0.0, lambda s, K=K: K, p, 0.31, H)
                for ser in pairs:
                    for t, sm in ser:
                        if t <= 0 or t > 0.3 + 1e-9:
                            continue
                        idx = min(int(round(t / H)), len(mods) - 1)
                        sp = mods[idx]
                        if sp < 0.25:
                            continue
                        se += (sm - sp) ** 2
                        n += 1
                if n and (best is None or se / n < best[0]):
                    best = (se / n, K)
            best_by_p.append((p, best[1], math.sqrt(best[0])))
        print(f"  {rid} r0={r0}: " + "  ".join(f"p={p}: K={K:.2f} rms={rms:.4f}" for p, K, rms in best_by_p))
    # (b) relative-velocity test
    print("(b) Relative-velocity test, T 1.5 (fit K0,x on rest/co-moving pairs; predict 009 pair (2,3))")
    train = []
    for rid in ["007", "008"]:
        res = load(rid)
        for a, b in [(0, 1), (2, 3)]:
            ser = sep_series(res, a, b)
            train.append((ser, ser[0][1], 0.0))
    ser009 = sep_series(load("009"), 0, 1)
    train.append((ser009, ser009[0][1], 0.0))
    test = sep_series(load("009"), 2, 3)
    r0_test = test[0][1]
    best = None
    for K0 in [4.0 + 0.25 * i for i in range(0, 21)]:
        for x in [-0.2 + 0.05 * j for j in range(0, 17)]:
            m, rms, n = sse_pairs(train, K0, x)
            if best is None or rms < best[0]:
                best = (rms, K0, x)
    rms_tr, K0, x = best
    print(f"  train fit: K0={K0:.2f} x={x:.2f} rms={rms_tr:.4f}")
    m_mov, rms_mov, n = sse_pairs([(test, r0_test, 0.6)], K0, x)
    m_rest, rms_rest, _ = sse_pairs([(test, r0_test, 0.0)], K0, x)
    print(f"  009 pair(2,3) with s'(0)=0.6: mean resid {m_mov:+.4f} rms {rms_mov:.4f} n={n}")
    print(f"  same pair if it started at rest (counterfactual): mean resid {m_rest:+.4f} rms {rms_rest:.4f}")
