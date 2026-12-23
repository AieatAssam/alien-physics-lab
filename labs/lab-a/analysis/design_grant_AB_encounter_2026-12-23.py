"""Lab-a (2026-12-23): design and pre-compute the law prediction for the grant proposal.
Two-body A-B encounter, 0.3 transverse offset, separation 5.0 at t=0, T=8, sample_dt 0.01.
Prints the law's closest approach (time, separation) and the law's trajectory is not saved.
Run: python3 -I design_grant_AB_encounter_2026-12-23.py"""
import importlib.util, math, os, json
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
setup = {"particles": [
    {"species": "A", "pos": [2.5, 4.7], "vel": [0.3, 0.0]},
    {"species": "B", "pos": [7.5, 5.0], "vel": [-0.3, 0.0]}],
    "duration": 8.0, "sample_dt": 0.01}
req = {"setup": setup}
law = ta.run(req)
print("law output type:", type(law), "len:", len(law) if hasattr(law, "__len__") else "n/a")
keys = sorted(law.keys(), key=lambda k: float(k)) if all(isinstance(k, (str, float, int)) for k in law) else None
first = law[next(iter(law))]
print("sample value type:", type(first), str(first)[:200])
# closest approach of the law prediction
best = min(((math.dist(law[t][0], law[t][1]), t) for t in law))
print("law min separation %.3f at t=%.2f" % (best[0], best[1]))
sep_t0 = math.dist(law[0.0][0], law[0.0][1])
print("law initial separation %.3f" % sep_t0)
