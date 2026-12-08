import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lawlib as lw

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
runs = [
    ("2026-12-08/r2/lab-b/001", 0.25),
    ("2026-12-08/r2/lab-b/002", None),
    ("2026-12-07/r3/lab-b/005", None),
    ("2026-12-07/r3/lab-b/006", None),
    ("2026-12-07/r3/lab-b/007", None),
    ("2026-12-07/r3/lab-b/008", None),
    ("2026-12-07/r3/lab-b/009", None),
    ("2026-12-07/r3/lab-b/010", None),
]
for rid, _ in runs:
    parts = rid.split("/")
    d, r, lab, n = parts
    req = f"{ROOT}/requests/{d}/{r}/{lab}/{n}.json"
    res = f"{ROOT}/results/{d}/{r}/{lab}/{n}.json"
    if not os.path.exists(res):
        print(rid, "NO RESULT"); continue
    out = {}
    for mode in ("flat", "sqrt"):
        s = lw.score(req, res, mode=mode)
        out[mode] = s
    # early window (first 1.0 time unit) and full
    e1 = lw.score(req, res, mode="flat", tmax=1.0)
    print(f"{rid}: N={len(json.load(open(req))['setup']['particles'])} T={json.load(open(req))['setup']['duration']} "
          f"flat full={out['flat']['rmse_over_L']:.5f} sqrt full={out['sqrt']['rmse_over_L']:.5f} "
          f"flat t<=1={e1['rmse_over_L']:.5f} min_sep={out['flat']['min_sep_meas']:.3f} at t={out['flat']['t_min']}")
    # print per-time error curve sparsely
    pt = out["flat"]["per_t"]
    step = max(1, len(pt)//8)
    print("   flat err(t):", [(round(t,2), round(e,4)) for t, e in pt[::step]])
