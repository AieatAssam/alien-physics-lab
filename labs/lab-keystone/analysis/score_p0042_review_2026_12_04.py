"""Score P-0042 (lab-vernier) edge runs: 2026-12-04/r2/lab-keystone/001-005.

Run with:  python3 -I score_p0042_review_2026_12_04.py

001-003 are review runs (account review, cite P-0042): judged RMSE/L of P-0042 predict() vs tracker positions.
004-005 are research runs: per-run K fit of the P-0042 law s'' = -2K/s^2.5 (vector least squares on
the projected separation along the request's unit initial direction).
Also reports the zero-force null (particles held at their initial positions) on each run.
"""
import importlib.util
import json
import math
import os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
MODEL = os.path.join(ROOT, "papers", "P-0042", "model.py")
RES = os.path.join(ROOT, "results", "2026-12-04", "r2", "lab-keystone")
REQ = os.path.join(ROOT, "requests", "2026-12-04", "r2", "lab-keystone")
L = 10.0
BAR = 3 * 0.007

spec = importlib.util.spec_from_file_location("p0042", MODEL)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def judged_rmse(pred_samples, meas_samples):
    sq, n = 0.0, 0
    for ps, ms in zip(pred_samples, meas_samples):
        assert abs(ps["t"] - ms["t"]) < 1e-9, (ps["t"], ms["t"])
        for pp, mp in zip(ps["particles"], ms["particles"]):
            for a, b in zip(pp["pos"], mp["pos"]):
                sq += (a - b) ** 2
                n += 1
    return math.sqrt(sq / n) / L


def null_samples(setup, meas):
    init = [p["pos"] for p in setup["particles"]]
    return [{"t": s["t"], "particles": [{"id": i, "pos": init[i]} for i in range(len(init))]} for s in meas]


def sep_series(K, r0, ts, h_max=1e-4):
    """Same ODE as P-0042: s'' = -2K/s^2.5, s(0)=r0, s'(0)=0. No separation floor (for fitting only)."""
    acc = lambda s: -2.0 * K / s ** 2.5
    s, v, t, out = r0, 0.0, 0.0, []
    for tt in ts:
        while t < tt - 1e-12:
            dh = min(h_max, tt - t)
            k1s, k1v = v, acc(s)
            k2s, k2v = v + 0.5 * dh * k1v, acc(s + 0.5 * dh * k1s)
            k3s, k3v = v + 0.5 * dh * k2v, acc(s + 0.5 * dh * k2s)
            k4s, k4v = v + dh * k3v, acc(s + dh * k3s)
            s += dh / 6 * (k1s + 2 * k2s + 2 * k3s + k4s)
            v += dh / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
            t += dh
        out.append(s)
    return out


def sep_ssr(K, r0, ts, y):
    s = sep_series(K, r0, ts)
    return sum((yy - ss) ** 2 for yy, ss in zip(y, s))


def fit_K(r0, ts, y):
    # coarse grid then golden refine on SSR
    grid = [3.0 + 0.005 * i for i in range(361)]
    ssr = [sep_ssr(K, r0, ts, y) for K in grid]
    i = min(range(len(grid)), key=lambda j: ssr[j])
    lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]
    gr = (math.sqrt(5) - 1) / 2
    a, b = lo, hi
    c, d = b - gr * (b - a), a + gr * (b - a)
    fc, fd = sep_ssr(c, r0, ts, y), sep_ssr(d, r0, ts, y)
    for _ in range(40):
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - gr * (b - a)
            fc = sep_ssr(c, r0, ts, y)
        else:
            a, c, fc = c, d, fd
            d = a + gr * (b - a)
            fd = sep_ssr(d, r0, ts, y)
    Kh = 0.5 * (a + b)
    ssr_min = sep_ssr(Kh, r0, ts, y)
    h = 0.01
    curv = (sep_ssr(Kh + h, r0, ts, y) + sep_ssr(Kh - h, r0, ts, y) - 2 * ssr_min) / (2 * h * h)
    n = len(y)
    sigma2 = ssr_min / (n - 1)
    se = math.sqrt(sigma2 / curv)
    return Kh, se, math.sqrt(sigma2)


def run(i):
    res = json.load(open(os.path.join(RES, f"{i}.json")))
    req = json.load(open(os.path.join(REQ, f"{i}.json")))
    setup = req["setup"]
    assert res["status"] == "ok", res["status"]
    meas = res["samples"]
    pred = m.predict(setup)
    out = {"run": i, "account": req["account"], "n_samples": len(meas), "cost": res["cost"]}
    out["judged_rmse_L_P0042"] = judged_rmse(pred, meas)
    out["judged_rmse_L_null"] = judged_rmse(null_samples(setup, meas), meas)
    # per-run K fit on projected separation along the request's unit initial direction
    p0, p1 = setup["particles"][0]["pos"], setup["particles"][1]["pos"]
    r0 = math.dist(p0, p1)
    e = [(p1[0] - p0[0]) / r0, (p1[1] - p0[1]) / r0]
    ts = [round(s["t"], 9) for s in meas[1:]]
    y = []
    for s in meas[1:]:
        a, b = s["particles"][0]["pos"], s["particles"][1]["pos"]
        y.append((b[0] - a[0]) * e[0] + (b[1] - a[1]) * e[1])
    K, se, sig = fit_K(r0, ts, y)
    out.update({"r0": r0, "K_fit": K, "K_se": se, "resid_sd_proj": sig})
    return out


if __name__ == "__main__":
    rows = [run(i) for i in ["001", "002", "003", "004", "005"]]
    for r in rows:
        print(json.dumps(r, indent=None))
    judged = [r for r in rows if r["account"] == "review"]
    passes = sum(1 for r in judged if r["judged_rmse_L_P0042"] <= BAR)
    print("review runs passing judged bar 0.021:", passes, "of", len(judged))
    Ks = [(r["run"], r["K_fit"], r["K_se"]) for r in rows]
    print("per-run K:", Ks)
    w = [1 / (r["K_se"] ** 2) for r in rows]
    Kbar = sum(wi * r["K_fit"] for wi, r in zip(w, rows)) / sum(w)
    print("inverse-variance mean K (all five):", round(Kbar, 4), "+/-", round(1 / math.sqrt(sum(w)), 4))
