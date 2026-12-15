# Score lab-c 2026-12-14 r3 results (requests 001-005) against candidate short-range forms
# on the P-0036 K table: F_exp, F_inv2, F_one (unscaled). Also best single multiplier s on the
# full run and on t<=1. Pre-registered falsifier: best scaled form full RMSE/L > 0.012.
# Usage: python3 score_2026-12-14_r2.py <repo_root>   (needs numpy)
import sys, importlib.util, math
import numpy as np

root = sys.argv[1]
scorer = root + "/labs/lab-c/analysis/score_2026-12-11_r3.py"
spec = importlib.util.spec_from_file_location("sc", scorer)
sc = importlib.util.module_from_spec(spec)
sys.argv = [scorer, root]
spec.loader.exec_module(sc)
K0 = sc.K
L = 10.0


def s_exp(r): return max(0.1, min(1.0, 1 - 0.28 * math.exp(-(r - 1))))
def s_inv(r): return max(0.1, min(1.0, 1 - 0.28 / r**2))
FORMS = {"F_exp": s_exp, "F_inv2": s_inv, "F_one": lambda r: 1.0}
GRID = [0.5, 0.6, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 1.0, 1.05]

sc.DAY, sc.RND = "2026-12-14", "r3"
RUNS = ["001", "002", "003", "004", "005", "006"]


def predict_form(setup, times, s_fun):
    sc.K = lambda r: s_fun(r) * K0(r)
    try:
        return sc.predict_path(setup, times)
    finally:
        sc.K = K0


def rmse(a, b, mask=None):
    d = a - b
    if mask is not None:
        d = d[mask]
    return math.sqrt(np.mean(d**2)) / L


for rid in RUNS:
    req, res = sc.load(rid)
    setup = req["setup"]
    sp = "".join(p["species"] for p in setup["particles"])
    samples = res["samples"]
    times = [s["t"] for s in samples if s["t"] > 0]
    meas = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])]
                     for s in samples if s["t"] > 0])
    tarr = np.array(times)
    print(f"== {req['request_id']} species={sp} T={setup['duration']} cost={res['cost']} "
          f"events={len(res.get('events', []))} samples={len(times)}")
    sc.pair_report(np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])]
                             for s in samples]), [s["t"] for s in samples], [p["species"] for p in setup["particles"]])
    preds = {f: predict_form(setup, times, s) for f, s in FORMS.items()}
    for f in FORMS:
        full = rmse(preds[f], meas)
        t1 = rmse(preds[f], meas, tarr <= 1.0 + 1e-9)
        print(f"   {f:6s} RMSE/L full={full:.4f}  t<=1={t1:.4f}")
    # best single multiplier on the P-0036 table, full run
    best = None
    for s_ in GRID:
        p = predict_form(setup, times, lambda r, s_=s_: s_)
        e = rmse(p, meas)
        if best is None or e < best[1]:
            best = (s_, e)
    print(f"   best flat multiplier on P-0036 K: s={best[0]:.2f} RMSE/L={best[1]:.4f}")
    # late-time check for the scaled forms
    for tc in [1.0, 2.0, 3.0]:
        if tc > setup["duration"] + 1e-9:
            break
        mask = np.abs(tarr - tc) < 0.0026
        if np.any(mask):
            print(f"   t~{tc:.1f}: F_exp={rmse(preds['F_exp'], meas, mask):.4f} "
                  f"F_inv2={rmse(preds['F_inv2'], meas, mask):.4f} F_one={rmse(preds['F_one'], meas, mask):.4f}")
    print()
