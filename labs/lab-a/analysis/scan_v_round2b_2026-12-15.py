"""Circular mirrored speed for equal-mass like-species pairs: v = sqrt(|a| * r0/2), a = q^2 K(r0)/(m r0^2.5)
(attractive, q1 q2 > 0). Screened with the N-body K-table law over T30. Run: python3 -I scan_v_round2b_2026-12-15.py"""
import importlib.util, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
def req(sp, r0, v):
    return {"setup": {"particles": [{"species": sp[0], "pos": [5 - r0/2, 5.0], "vel": [0.0, v]},
                                    {"species": sp[1], "pos": [5 + r0/2, 5.0], "vel": [0.0, -v]}],
                      "duration": 30.0, "sample_dt": 0.05}}
for sp, r0 in [("C", 8.0), ("B", 6.0), ("C", 6.0)]:
    a = ta.Q[sp]**2 * ta.K(r0) / (ta.M[sp] * r0**2.5)
    vc = math.sqrt(a * r0 / 2)
    for v in [round(vc, 4), round(0.9 * vc, 4), round(1.1 * vc, 4)]:
        law = ta.run(req((sp, sp), r0, v))
        seps = [math.dist(p[0], p[1]) for p in law.values()]
        print(sp, sp, r0, "v", v, f"min {min(seps):.3f} max {max(seps):.3f}")
