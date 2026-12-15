"""Scan mirrored tangential speed for C-C r0 8, B-B r0 6, C-C r0 6 (N-body K-table law) to pick
designs whose separation stays well away from contact over T30. Run: python3 -I scan_v_round2_2026-12-15.py"""
import importlib.util, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
def req(sp, r0, v):
    return {"setup": {"particles": [{"species": sp[0], "pos": [5 - r0/2, 5.0], "vel": [0.0, v]},
                                    {"species": sp[1], "pos": [5 + r0/2, 5.0], "vel": [0.0, -v]}],
                      "duration": 30.0, "sample_dt": 0.05}}
for sp, r0 in [(("C", "C"), 8.0), (("B", "B"), 6.0), (("C", "C"), 6.0)]:
    for v in [0.0, 0.05, 0.1, 0.15, 0.2, 0.25]:
        law = ta.run(req(sp, r0, v))
        seps = [math.dist(p[0], p[1]) for p in law.values()]
        print(sp, r0, v, f"min {min(seps):.3f} max {max(seps):.3f}")
