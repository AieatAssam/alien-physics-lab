"""Score lab-vernier review evidence (2026-12-01/r3 001-015) against papers P-0039 and P-0040.

Usage: python3 -I score_reviews_2026-12-03.py <repo_root>
Judged RMSE = sqrt(mean over samples, particles, x/y of (pred - meas)^2) / L, L = 10.
Zero-force null = same RMSE with the measured t=0 sample held fixed (judge convention).
rho fit (P-0040 only): least squares over rho on the full run, residual RMS in length units.
"""
import importlib.util
import json
import math
import os
import sys

ROOT = sys.argv[1]
L = 10.0
RES = os.path.join(ROOT, "results", "2026-12-01", "r3", "lab-vernier")
REQ = os.path.join(ROOT, "requests", "2026-12-01", "r3", "lab-vernier")


def load_model(pid):
    path = os.path.join(ROOT, "papers", pid, "model.py")
    spec = importlib.util.spec_from_file_location("model_" + pid.replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def meas_arr(res):
    return [[p["pos"] for p in s["particles"]] for s in res["samples"]]


def pred_arr(samples):
    return [[p["pos"] for p in s["particles"]] for s in samples]


def sq_sum(pa, ma):
    tot, n = 0.0, 0
    for ps, ms in zip(pa, ma):
        for p, m in zip(ps, ms):
            for c in range(2):
                tot += (p[c] - m[c]) ** 2
                n += 1
    return tot, n


def judged(mod, rid, setup, res):
    samples = mod.predict(setup)
    pa, ma = pred_arr(samples), meas_arr(res)
    tot, n = sq_sum(pa, ma)
    rmse = math.sqrt(tot / n) / L
    null_arr = [ma[0] for _ in ma]
    tn, nn = sq_sum(null_arr, ma)
    null = math.sqrt(tn / nn) / L
    return rmse, null, samples


def rho_fit(mod, setup, res):
    ma = meas_arr(res)

    def sse(rho):
        mod.RHO = rho
        pa = pred_arr(mod.predict(setup))
        return sq_sum(pa, ma)[0]

    lo, hi = 0.30, 0.40
    g = (math.sqrt(5) - 1) / 2
    c, d = hi - g * (hi - lo), lo + g * (hi - lo)
    fc, fd = sse(c), sse(d)
    for _ in range(22):
        if fc < fd:
            hi, d, fd = d, c, fc
            c = hi - g * (hi - lo)
            fc = sse(c)
        else:
            lo, c, fc = c, d, fd
            d = lo + g * (hi - lo)
            fd = sse(d)
    rho = (lo + hi) / 2
    mod.RHO = rho
    tot, n = sq_sum(pred_arr(mod.predict(setup)), ma)
    return rho, math.sqrt(tot / n)


def run(pid, ids, rho_mode=False):
    mod = load_model(pid)
    print(f"== {pid}")
    for n in ids:
        rid = f"{n}"
        req = json.load(open(os.path.join(REQ, rid + ".json")))
        res = json.load(open(os.path.join(RES, rid + ".json")))
        setup = req["setup"]
        p = [x["species"] for x in setup["particles"]]
        try:
            rmse, null, _ = judged(mod, rid, setup, res)
            line = f"{rid} n={len(p)} sp={''.join(p)} T={setup['duration']} dt={setup['sample_dt']} judged={rmse:.5f} null={null:.4f}"
            if rho_mode:
                mod_rho = mod
                rho_, rr = rho_fit(mod_rho, setup, res)
                line += f" rho_fit={rho_:.4f} resid_rms={rr:.4f}"
                mod.RHO = 0.3505
            print(line)
        except ValueError as e:
            print(f"{rid} REFUSED: {e}")


if __name__ == "__main__":
    run("P-0039", ["001", "002", "003", "004", "005", "006", "007", "008", "015"])
    run("P-0040", ["009", "010", "011", "012"], rho_mode=True)
