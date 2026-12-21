"""Score 2026-12-20/r3/lab-a/001-004 with the pre-registered rules (lab-a, 2026-12-21).
001/002: A-A at rest, sep 12.73, T 15. p1.5 tail holds if RMSE/L <= 0.012; flat fails if > 0.02.
003/004: 8 mixed moving particles, T 1.5. Pair-sum holds if RMSE/L <= 0.012 (t<=1.5); fails if > 0.03.
Run: python3 -I score_round3_2026-12-21.py"""
import importlib.util, math
ta_path = "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis/triple_additivity_2026-12-13.py"
spec = importlib.util.spec_from_file_location("ta", ta_path); ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
K_flat = ta.K
def K_p15(r):
    return K_flat(r) if r <= 9 else 11.624 * (9 / r) ** 1.5

def score(rid, K, T):
    ta.K = K
    req, meas = ta.load(rid)
    law = ta.run(req)
    n = len(req["setup"]["particles"])
    return ta.rmse_upto(law, meas, range(n), T), min(math.dist(law[t][i], law[t][j]) for t in law for i in range(n) for j in range(i+1, n))

for rid in ["2026-12-20/r3/lab-a/001", "2026-12-20/r3/lab-a/002"]:
    p, _ = score(rid, K_p15, 15.0); f, _ = score(rid, K_flat, 15.0)
    print(rid, "p1.5", round(p, 4), "flat", round(f, 4))
for rid in ["2026-12-20/r3/lab-a/003", "2026-12-20/r3/lab-a/004"]:
    p, m = score(rid, K_flat, 1.5)
    print(rid, "pair-sum t<=1.5", round(p, 4), "min pair sep in law", round(m, 3))
