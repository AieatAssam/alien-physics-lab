"""Lab-a (2026-12-23): sweep tangential relative speed for a two-body A-B pass.
A at (2.5,5), B at (7.5,5); vA=(0,-u), vB=(0,+u) gives relative velocity perpendicular to separation.
Law-predicted closest approach. Run: python3 -I sweep_tangential_2026-12-23.py"""
import importlib.util, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
for u in [0.0, 0.2, 0.3, 0.4, 0.5, 0.6]:
    setup = {"particles": [
        {"species": "A", "pos": [2.5, 5.0], "vel": [0.0, -u]},
        {"species": "B", "pos": [7.5, 5.0], "vel": [0.0, u]}],
        "duration": 8.0, "sample_dt": 0.01}
    law = ta.run({"setup": setup})
    ds = [(math.dist(law[t][0], law[t][1]), t) for t in law]
    best = min(ds)
    print("u %.2f law_min_sep %.3f at t=%.2f  sep_at_T8 %.3f" % (u, best[0], best[1], ds[-1][0]))
