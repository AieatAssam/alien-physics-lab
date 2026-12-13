"""Existing A-A circular runs (lab-a, 2026-12-13): RMSE/L vs the K-table law with the whole
A-A force scaled by s, per time window. Question: is the long-time A-A failure a magnitude error
(one s fits all windows) or a form error (no s fits)? Reads only existing requests/results.
Run: python3 -I aa_circ_scale_2026-12-13.py"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("diag", os.path.join(ROOT, "labs/lab-a/analysis/diag_bb_window_2026-12-11.py"))
diag = importlib.util.module_from_spec(spec); spec.loader.exec_module(diag)
L = 10.0
RIDS = ["2026-12-08/r3/lab-a/007", "2026-12-08/r3/lab-a/008", "2026-12-09/r2/lab-a/007", "2026-12-09/r2/lab-a/008",
        "2026-12-09/r2/lab-a/009", "2026-12-09/r2/lab-a/010", "2026-12-10/r2/lab-a/001", "2026-12-10/r2/lab-a/002"]
SCALES = [0.90, 0.95, 0.97, 0.98, 0.99, 1.00, 1.01, 1.02, 1.03, 1.05, 1.10]
WINS = [5, 10, 20, 30]

def traj_law(req, s):
    saved = list(diag.K_TAB)
    diag.K_TAB = [k * s for k in saved]
    try:
        return diag.run(req)
    finally:
        diag.K_TAB = saved

def window_err(law, meas, w):
    s2 = c = 0.0
    for t, mm in meas.items():
        if t > w + 1e-9 or t not in law: continue
        for a, b in zip(law[t], mm):
            s2 += (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2; c += 2
    return math.sqrt(s2 / c) / L

for rid in RIDS:
    d, r, lab, n = rid.split("/")
    req = json.load(open(os.path.join(ROOT, f"requests/{d}/{r}/{lab}/{n}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/{d}/{r}/{lab}/{n}.json")))
    meas = {round(s["t"], 9): [p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]}
    r0 = math.dist(req["setup"]["particles"][0]["pos"], req["setup"]["particles"][1]["pos"])
    sep_m = [math.dist(mm[0], mm[1]) for mm in meas.values()]
    print(f"{rid} r0={r0:.2f} measured sep range {min(sep_m):.2f}-{max(sep_m):.2f}")
    best = None
    for s in SCALES:
        law = traj_law(req, s)
        errs = [window_err(law, meas, w) for w in WINS]
        line = " ".join(f"t<={w}:{e:.4f}" for w, e in zip(WINS, errs))
        print(f"   s={s:.2f} {line}")
