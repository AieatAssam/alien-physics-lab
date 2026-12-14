"""Lab-a round 3 (2026-12-14) design screen. Integrates candidate setups with the pair-sum K-table law
(same integrator as score_round2_2026-12-14_r3.py) and prints min/max separation and max speed over the run,
so the requests are screened before filing (method rule). Nothing here is filed; it only screens.
Run: python3 -I design_round3_2026-12-14.py"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
spec = importlib.util.spec_from_file_location("sc", os.path.join(os.path.dirname(os.path.abspath(__file__)), "score_round2_2026-12-14_r3.py"))
sc = importlib.util.module_from_spec(spec); spec.loader.exec_module(sc)

CANDS = {
  "AC_r8_moving_T30": {"particles": [{"species": "A", "pos": [1.0, 5.0], "vel": [0.0, 0.5]},
                                     {"species": "C", "pos": [9.0, 5.0], "vel": [0.0, -0.5]}],
                       "duration": 30.0, "sample_dt": 0.05},
  "ABC_spacing1.5_T30": {"particles": [{"species": "A", "pos": [4.0, 4.0], "vel": [0.0, 0.3]},
                                       {"species": "B", "pos": [5.5, 4.0], "vel": [-0.2, -0.1]},
                                       {"species": "C", "pos": [4.75, 5.3], "vel": [0.1, -0.2]}],
                         "duration": 30.0, "sample_dt": 0.05},
  "ABC_spacing1.5_T10": {"particles": [{"species": "A", "pos": [4.0, 4.0], "vel": [0.0, 0.3]},
                                       {"species": "B", "pos": [5.5, 4.0], "vel": [-0.2, -0.1]},
                                       {"species": "C", "pos": [4.75, 5.3], "vel": [0.1, -0.2]}],
                         "duration": 10.0, "sample_dt": 0.05},
}

if __name__ == "__main__":
    for name, setup in CANDS.items():
        req = {"setup": setup}
        law = sc.run_nbody(req)
        ts = sorted(law)
        n = len(setup["particles"])
        mind = min(math.dist(law[t][i], law[t][j]) for t in ts for i in range(n) for j in range(i + 1, n))
        maxd = max(math.dist(law[t][i], law[t][j]) for t in ts for i in range(n) for j in range(i + 1, n))
        print(f"{name}: min pair sep {mind:.3f}, max {maxd:.3f}, samples {len(ts)}, "
              f"cost {1 + 0.02 * n * setup['duration']:.2f}")
