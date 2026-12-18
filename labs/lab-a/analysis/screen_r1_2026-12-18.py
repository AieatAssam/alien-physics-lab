"""Screen candidate A-C moving pairs for lab-a round 1 (2026-12-18) with the pair-sum integrator.
Reports law separation min/max and max particle excursion over T=30, to reject designs with encounters."""
import importlib.util, os, math
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
s = importlib.util.spec_from_file_location("tri", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
tri = importlib.util.module_from_spec(s); s.loader.exec_module(tri)
cands = {
 "AC r7 tang 0.3": [{"species":"A","pos":[1.5,5.0],"vel":[0,0.3]},{"species":"C","pos":[8.5,5.0],"vel":[0,-0.3]}],
 "AC r7 tang 0.6": [{"species":"A","pos":[1.5,5.0],"vel":[0,0.6]},{"species":"C","pos":[8.5,5.0],"vel":[0,-0.6]}],
 "AC r6 tang 0.3": [{"species":"A","pos":[2.0,5.0],"vel":[0,0.3]},{"species":"C","pos":[8.0,5.0],"vel":[0,-0.3]}],
 "AC r6 tang 0.6": [{"species":"A","pos":[2.0,5.0],"vel":[0,0.6]},{"species":"C","pos":[8.0,5.0],"vel":[0,-0.6]}],
}
for name, parts in cands.items():
    req = {"setup":{"particles":parts,"duration":30.0,"sample_dt":0.05}}
    law = tri.run(req)
    seps = [math.dist(v[0], v[1]) for v in law.values()]
    xs = [p[0] for v in law.values() for p in v]; ys = [p[1] for v in law.values() for p in v]
    print(f"{name:16s} sep min {min(seps):.2f} max {max(seps):.2f}  x[{min(xs):.2f},{max(xs):.2f}] y[{min(ys):.2f},{max(ys):.2f}]")
