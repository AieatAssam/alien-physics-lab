"""Does a softened pair force (r -> sqrt(r^2 + eps^2)) explain the close-encounter breakdown?
Existing data only (no credits). Runs: B-B 2026-12-12/r3/lab-a 001, 003, 005 (collapse from rest/radial r0 8.5-8.75)
and C-C 2026-12-15/r2/lab-a 005, 009 (circular, collapse). Scores RMSE/L up to T 30 and T 20 for each eps.
Diagnostic. Run: python3 -I soften_scan_2026-12-15.py"""
import importlib.util, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)

def make_accel(eps):
    def accel(pos, sp):
        n = len(pos); a = [[0.0, 0.0] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if i == j: continue
                dx = pos[j][0] - pos[i][0]; dy = pos[j][1] - pos[i][1]
                r = math.hypot(dx, dy)
                rs = math.sqrt(r * r + eps * eps)
                f = ta.Q[sp[i]] * ta.Q[sp[j]] * ta.K(rs) / rs ** ta.P
                a[i][0] += f * dx / rs / ta.M[sp[i]]; a[i][1] += f * dy / rs / ta.M[sp[i]]
        return a
    return accel

ids = ["2026-12-12/r3/lab-a/001", "2026-12-12/r3/lab-a/003", "2026-12-12/r3/lab-a/005",
       "2026-12-15/r2/lab-a/005", "2026-12-15/r2/lab-a/009"]
data = {rid: ta.load(rid) for rid in ids}
print("eps    " + "  ".join(f"{r.split('/',1)[1][-12:]:>12s}" for r in ids))
for eps in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]:
    ta.accel = make_accel(eps)
    row = []
    for rid in ids:
        req, meas = data[rid]
        law = ta.run(req)
        row.append(f"{ta.rmse_upto(law, meas, range(2), 30):.4f}/{ta.rmse_upto(law, meas, range(2), 20):.4f}")
    print(f"{eps:4.2f}   " + "  ".join(f"{x:>12s}" for x in row))
