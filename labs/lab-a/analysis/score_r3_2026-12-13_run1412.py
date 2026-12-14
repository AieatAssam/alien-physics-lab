"""Score 2026-12-13/r3/lab-a/001-008 against the pre-registered readings (design files, written before data).
Reads only lab-a's own requests/results and the K-table integrator in diag_bb_window_2026-12-11.py.
Run: python3 -I score_r3_2026-12-13_run1412.py"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("diag", os.path.join(ROOT, "labs/lab-a/analysis/diag_bb_window_2026-12-11.py"))
diag = importlib.util.module_from_spec(spec); spec.loader.exec_module(diag)
L = 10.0

def load(n):
    d, r, lab = "2026-12-13", "r3", "lab-a"
    req = json.load(open(os.path.join(ROOT, f"requests/{d}/{r}/{lab}/{n:03d}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/{d}/{r}/{lab}/{n:03d}.json")))
    meas = {round(s["t"], 9): [p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]}
    return req, meas

def law_traj(req, s=1.0, aa_only=False):
    saved = list(diag.K_TAB)
    diag.K_TAB = [k * s for k in saved]
    try:
        return diag.run(req)
    finally:
        diag.K_TAB = saved

def rmse(law, meas, tmax):
    s2 = c = 0.0
    for t, mm in meas.items():
        if t > tmax + 1e-9 or t not in law: continue
        for a, b in zip(law[t], mm):
            s2 += (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2; c += 2
    return math.sqrt(s2 / c) / L if c else float("nan")

print("A-A circular, T30 (RMSE/L at tmax 30), scale s:")
for n in [1, 2, 3, 4]:
    req, meas = load(n)
    row = []
    for s in [0.98, 0.99, 1.00]:
        row.append(f"s={s:.2f}:{rmse(law_traj(req, s), meas, 30):.4f}")
    print(f"  {n:03d} {' '.join(row)}")

print("Mixed triple and isolated A-B, tmax 5/10:")
for n in [5, 6, 7, 8]:
    req, meas = load(n)
    law = law_traj(req, 1.0)
    print(f"  {n:03d} t<=5:{rmse(law, meas, 5):.4f} t<=10:{rmse(law, meas, 10):.4f}")
