"""Plumbline: score results/2026-11-26/r2/lab-a/001-004 with the pre-registered R rule (written 2026-11-26).
R = |dx_first| / |dx_second| per run, dx = displacement from the request's nominal start, averaged over the
last 0.2 time units (t in [0.8, 1.0]). Symmetric if R = 1 within 5 per cent for both A-C replicates and A-B,
and the A-A control gives R = 1 within 5 per cent. Run: python3 -I score_r2_asym_2026-11-30.py <repo_root>
"""
import json, os, sys
import numpy as np
ROOT = sys.argv[1]
def run(i):
    req = json.load(open(os.path.join(ROOT, f"requests/2026-11-26/r2/lab-a/{i}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/2026-11-26/r2/lab-a/{i}.json")))
    sp = [p["species"] for p in req["setup"]["particles"]]
    x0 = np.array([p["pos"] for p in req["setup"]["particles"]], float)
    disp = []
    for s in res["samples"]:
        if s["t"] >= 0.8 - 1e-9:
            x = np.array([p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])])
            disp.append(x - x0)
    d = np.mean(np.array(disp), axis=0)        # mean displacement per particle over window
    mag = np.linalg.norm(d, axis=1)
    sep = np.linalg.norm(x0[0] - x0[1])
    return sp, mag, sep, len(disp)
for i in ["001", "002", "003", "004"]:
    sp, mag, sep, n = run(i)
    R = mag[0] / mag[1]
    print(f"{i} {''.join(sp)} sep={sep:.2f} n_window={n} |dx| = {mag[0]:.4f} {mag[1]:.4f}  R(first/second) = {R:.3f}  "
          f"R-1 = {100*(R-1):+.1f}%  verdict-5%: {'symmetric' if abs(R-1)<=0.05 else 'asymmetric'}")
