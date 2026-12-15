"""Design: does a B-B (or A-A) encounter stay reproducible below some pericentre? Choose sub-circular tangential
speeds at r0 8 whose K-table law pericentre (min separation over T 20) is ~0.6, ~1.2, ~1.8. No credits used.
Run: python3 -I design_contact_2026-12-15.py"""
import importlib.util, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)

def setup(sp, r0, v, T=20.0, dt=0.02):
    x0 = 5.0 - r0 / 2; x1 = 5.0 + r0 / 2
    return {"lab": "lab-a", "setup": {"particles": [
        {"species": sp, "pos": [x0, 5.0], "vel": [0.0, v]},
        {"species": sp, "pos": [x1, 5.0], "vel": [0.0, -v]}],
        "duration": T, "sample_dt": dt}}

def stats(req):
    law = ta.run(req)
    seps = [math.dist(p[0], p[1]) for p in law.values()]
    return min(seps), max(seps), law

print("species r0 v   min_sep  max_sep (law, T20)")
for sp in ["B", "A"]:
    for v in [0.0, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35]:
        mn, mx, _ = stats(setup(sp, 8.0, v))
        print(f"{sp}  8.0 {v:4.2f}  {mn:6.2f}  {mx:6.2f}")
