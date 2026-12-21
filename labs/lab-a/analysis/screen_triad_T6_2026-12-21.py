"""Screen for 2026-12-21/r2/lab-a/001: the round-1 triad (same initial state) extended to T 6.0.
Reports when the pair-sum law first brings any pair below 2.0 and 2.5 (pre-registered split point).
Run: python3 -I screen_triad_T6_2026-12-21.py"""
import importlib.util, math
ta_path = "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis/triple_additivity_2026-12-13.py"
spec = importlib.util.spec_from_file_location("ta", ta_path); ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
req, _ = ta.load("2026-12-21/r1/lab-a/001")
req = {"setup": dict(req["setup"], duration=6.0, sample_dt=0.01)}
law = ta.run(req)
n = len(req["setup"]["particles"])
ts = sorted(law)
def first_below(th):
    for t in ts:
        if any(math.dist(law[t][i], law[t][j]) < th for i in range(n) for j in range(i+1, n)):
            return t
    return None
print("first pair below 2.5 under law:", first_below(2.5))
print("first pair below 2.0 under law:", first_below(2.0))
print("min pair sep under law over T6:", round(min(math.dist(law[t][i], law[t][j]) for t in ts for i in range(n) for j in range(i+1, n)), 3))
