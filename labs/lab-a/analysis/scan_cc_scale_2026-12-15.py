"""Fit a C-C magnitude multiplier s_cc to 2026-12-15/r2/lab-a 005/006 (r0 8) and 009/010 (r0 6), T30.
The pair law is the K-table law of triple_additivity_2026-12-13.py with the C-C pair force
multiplied by s_cc. Diagnostic only (no credits). Run: python3 -I scan_cc_scale_2026-12-15.py"""
import importlib.util, math, os, sys
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)

def make_accel(scale_cc):
    def accel(pos, sp):
        n = len(pos); a = [[0.0, 0.0] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if i == j: continue
                dx = pos[j][0] - pos[i][0]; dy = pos[j][1] - pos[i][1]
                r = math.hypot(dx, dy); rr = max(r, 0.5)
                s = scale_cc if (sp[i] == "C" and sp[j] == "C") else 1.0
                f = s * ta.Q[sp[i]] * ta.Q[sp[j]] * ta.K(rr) / rr ** ta.P
                a[i][0] += f * dx / r / ta.M[sp[i]]; a[i][1] += f * dy / r / ta.M[sp[i]]
        return a
    return accel

def run_scaled(req, scale_cc):
    ta.accel = make_accel(scale_cc)
    return ta.run(req)

ids = ["2026-12-15/r2/lab-a/005", "2026-12-15/r2/lab-a/006", "2026-12-15/r2/lab-a/009", "2026-12-15/r2/lab-a/010"]
data = {rid: ta.load(rid) for rid in ids}
print("s_cc   " + "  ".join(f"{r.split('/')[-1]}(t30)" for r in ids) + "   max t<=10 (005,006,009,010)")
best = None
for s in [0.5, 0.6, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 1.0, 1.05, 1.1, 1.2]:
    errs30 = []; errs10 = []
    for rid in ids:
        req, meas = data[rid]
        law = run_scaled(req, s)
        errs30.append(ta.rmse_upto(law, meas, range(2), 30))
        errs10.append(ta.rmse_upto(law, meas, range(2), 10))
    print(f"{s:4.2f}  " + "  ".join(f"{e:.4f}" for e in errs30) + "   " + " ".join(f"{e:.4f}" for e in errs10))
    sys.stdout.flush()
