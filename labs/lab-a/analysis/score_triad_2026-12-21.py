"""Score 2026-12-21/r1/lab-a/001 (pre-contact A-B-C triad, T 3.5) with the pre-registered rule.
Pair-sum holds if RMSE/L <= 0.012 over t <= 3.5; fails if > 0.03; otherwise inconclusive.
Run: python3 -I score_triad_2026-12-21.py"""
import importlib.util, math
ta_path = "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis/triple_additivity_2026-12-13.py"
spec = importlib.util.spec_from_file_location("ta", ta_path); ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
rid = "2026-12-21/r1/lab-a/001"
req, meas = ta.load(rid)
law = ta.run(req)
n = len(req["setup"]["particles"])
print("RMSE/L t<=3.5:", round(ta.rmse_upto(law, meas, range(n), 3.5), 4))
print("RMSE/L t<=3.0:", round(ta.rmse_upto(law, meas, range(n), 3.0), 4))
print("min pair sep under law, t<=3.5:", round(min(math.dist(law[t][i], law[t][j]) for t in law if t <= 3.5 + 1e-9 for i in range(n) for j in range(i+1, n)), 3))
print("max pair-sep residual vs measured, t<=3.5 (per sample):")
