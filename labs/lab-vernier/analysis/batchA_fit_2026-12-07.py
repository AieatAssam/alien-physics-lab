"""Fit a constant pair coefficient K per pair for round-3 batch A (2026-12-06/r3 001-012).

Model per pair (equal-mass convention of my notebook): s'' = -2 K / s^2.5, s(0) = r0 (tracker mean),
s'(0) = 0 (pairs start at rest). K fitted by least squares on tracker separations over t <= T with
model separation >= 0.25. Pure stdlib (no numpy in this environment).
Usage: python3 -I batchA_fit_2026-12-07.py <results_dir> <requests_dir>
"""
import json, math, sys, os

RES, REQ = sys.argv[1], sys.argv[2]
RUNS = [f"{i:03d}" for i in range(1, 13)]


def sep_series(res):
    ts = [s["t"] for s in res["samples"]]
    n = len(res["samples"][0]["particles"])
    seps = []
    for p in range(0, n, 2):
        seps.append([math.dist(s["particles"][p]["pos"], s["particles"][p + 1]["pos"])
                     for s in res["samples"]])
    return ts, seps


def integrate(K, r0, ts):
    s, v, t = r0, 0.0, 0.0
    out = [s]
    h = 0.001
    for tt in ts[1:]:
        while t < tt - 1e-12:
            hh = min(h, tt - t)
            def f(s_, v_):
                return v_, -2 * K / max(s_, 0.05) ** 2.5
            k1 = f(s, v)
            k2 = f(s + hh / 2 * k1[0], v + hh / 2 * k1[1])
            k3 = f(s + hh / 2 * k2[0], v + hh / 2 * k2[1])
            k4 = f(s + hh * k3[0], v + hh * k3[1])
            s += hh / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
            v += hh / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
            t += hh
        out.append(s)
    return out


def rss_for(K, r0, tt, dd):
    m = integrate(K, r0, tt)
    return sum((a - b) ** 2 for a, b in zip(m, dd)), m


def fit_K(ts, d, r0):
    idx = [i for i, x in enumerate(d) if x >= 0.25]
    # window: contiguous from start while model stays >= 0.25 is applied on tracker value
    tt = [ts[i] for i in idx]
    dd = [d[i] for i in idx]
    if len(tt) < 3:
        return float("nan"), float("nan")
    best, bestK = None, None
    for K in [x * 0.05 for x in range(-400, 401)]:   # grid -20..20
        r, _ = rss_for(K, r0, tt, dd)
        if best is None or r < best:
            best, bestK = r, K
    center = bestK                                    # fixed centre: no drift
    for j in range(-20, 21):
        K = center + j * 0.0025
        r, _ = rss_for(K, r0, tt, dd)
        if r < best:
            best, bestK = r, K
    _, m = rss_for(bestK, r0, tt, dd)
    rms = math.sqrt(sum((a - b) ** 2 for a, b in zip(m, dd)) / len(dd))
    return bestK, rms


if __name__ == "__main__":
    for run in RUNS:
        res = json.load(open(os.path.join(RES, run + ".json")))
        req = json.load(open(os.path.join(REQ, run + ".json")))
        sp = "".join(p["species"] for p in req["setup"]["particles"][::2])  # first species of each pair
        ts, seps = sep_series(res)
        P = req["setup"]["particles"]
        r0s = [math.dist(P[2 * k]["pos"], P[2 * k + 1]["pos"]) for k in range(len(seps))]  # exact design separations
        Ks, rms = [], []
        for k, d in enumerate(seps):
            K, rr = fit_K(ts, d, r0s[k])
            Ks.append(K); rms.append(rr)
        mean = sum(Ks) / len(Ks)
        sd = math.sqrt(sum((k - mean) ** 2 for k in Ks) / len(Ks))
        print(f"{run} {sp} r0={sum(r0s)/len(r0s):.2f} T={req['setup']['duration']} "
              f"K=[{', '.join(f'{k:.2f}' for k in Ks)}] mean={mean:.2f} sd={sd:.2f} "
              f"rms={sum(rms)/len(rms):.3f}")
