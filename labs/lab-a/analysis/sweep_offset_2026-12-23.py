"""Lab-a (2026-12-23): sweep transverse offset for a two-body A-B pass, law-predicted closest approach.
Run: python3 -I sweep_offset_2026-12-23.py"""
import importlib.util, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
for off in [0.6, 0.8, 1.0, 1.2, 1.5, 2.0]:
    setup = {"particles": [
        {"species": "A", "pos": [2.5, 5.0 - off/2], "vel": [0.3, 0.0]},
        {"species": "B", "pos": [7.5, 5.0 + off/2], "vel": [-0.3, 0.0]}],
        "duration": 8.0, "sample_dt": 0.01}
    law = ta.run({"setup": setup})
    best = min(((math.dist(law[t][0], law[t][1]), t) for t in law))
    print("offset %.1f init_sep %.3f law_min_sep %.3f at t=%.2f" % (off, math.dist(law[0.0][0], law[0.0][1]), best[0], best[1]))
