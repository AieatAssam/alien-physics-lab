"""Score 2026-12-21/r2/lab-a/001 (triad, T 6) against the pair-sum law (lab-a N-body integrator).
Pre-registered (r2 request): pair-sum holds if RMSE/L <= 0.012 over t <= 3.85; fails if > 0.03.
Also: sample-for-sample agreement with 2026-12-21/r1/lab-a/001 over t <= 3.5.
Run: python3 -I score_T6_round3_2026-12-21.py"""
import importlib.util, math
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", f"{ROOT}/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)

def window(law, meas, idx, lo, hi):
    s = c = 0.0
    for t, mm in meas.items():
        if t < lo - 1e-9 or t > hi + 1e-9 or t not in law: continue
        for i in idx:
            s += (law[t][i][0]-mm[i][0])**2 + (law[t][i][1]-mm[i][1])**2; c += 2
    return (math.sqrt(s/c)/ta.L if c else float("nan")), c // 2

req, meas = ta.load("2026-12-21/r2/lab-a/001")
law = ta.run(req)
idx = range(3)
for lo, hi in [(0, 3.5), (0, 3.85), (3.85, 6.0), (0, 6.0)]:
    r, n = window(law, meas, idx, lo, hi)
    print(f"law vs r2/001 window [{lo},{hi}] RMSE/L {r:.4f} over {n} samples")

# per-pair minimum separation under the law and measured
mins = []
for t in sorted(meas):
    if t not in law: continue
    d = [math.dist(meas[t][i], meas[t][j]) for i, j in [(0,1),(0,2),(1,2)]]
    mins.append((min(d), t))
print("measured min pair sep: %.3f at t=%.2f" % min(mins))
print("first t with measured min pair sep < 2.5:", next((t for m, t in mins if m < 2.5), None))
print("first t with measured min pair sep < 2.0:", next((t for m, t in mins if m < 2.0), None))

# repeat check vs round-1 001 (t <= 3.5)
req1, meas1 = ta.load("2026-12-21/r1/lab-a/001")
dev = []
for t in sorted(meas1):
    if t in meas and t <= 3.5 + 1e-9:
        d = max(math.dist(meas1[t][i], meas[t][i]) for i in range(3))
        dev.append(d)
print(f"round-1 vs round-2 repeat, t<=3.5: samples {len(dev)}, max per-sample particle deviation {max(dev):.4f}, mean {sum(dev)/len(dev):.4f}")
