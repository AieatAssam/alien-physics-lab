"""Score round-2 (2026-12-12) B-B window runs 001-006 against the K-table pair law
(diag_bb_window_2026-12-11.py). Pre-registered bar (NOTEBOOK): RMSE/L <= 0.010 pass,
0.010-0.020 borderline, > 0.020 fail. Run: python3 -I score_bb_window_2026-12-12.py"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("diag", os.path.join(ROOT, "out/labs/lab-a/analysis/diag_bb_window_2026-12-11.py"))
diag = importlib.util.module_from_spec(spec); spec.loader.exec_module(diag)
L = 10.0

def score(rid):
    d, r, lab, n = rid.split("/")
    req = json.load(open(os.path.join(ROOT, f"requests/{d}/{r}/{lab}/{n}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/{d}/{r}/{lab}/{n}.json")))
    law = diag.run(req)
    s2 = c = 0.0; mn, mx = 1e9, 0.0; lmn, lmx = 1e9, 0.0
    for s in res["samples"]:
        t = round(s["t"], 9)
        mm = [p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])]
        sep = math.dist(mm[0], mm[1]); mn = min(mn, sep); mx = max(mx, sep)
        if t not in law: continue
        ls = math.dist(law[t][0], law[t][1]); lmn = min(lmn, ls); lmx = max(lmx, ls)
        for a, b in zip(law[t], mm):
            s2 += (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2; c += 2
    return math.sqrt(s2 / c) / L, mn, mx, lmn, lmx

if __name__ == "__main__":
    import sys
    for rid in sys.argv[1:]:
        e, mn, mx, lmn, lmx = score(rid)
        print(f"{rid} RMSE/L={e:.4f} meas sep [{mn:.2f},{mx:.2f}] law sep [{lmn:.2f},{lmx:.2f}] "
              f"verdict={'PASS' if e<=0.010 else ('BORDER' if e<=0.020 else 'FAIL')}")
