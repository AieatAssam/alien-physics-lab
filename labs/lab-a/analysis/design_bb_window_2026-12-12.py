import importlib.util, math
spec = importlib.util.spec_from_file_location("diag", "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis/diag_bb_window_2026-12-11.py")
diag = importlib.util.module_from_spec(spec); spec.loader.exec_module(diag)
def mm(r0, u, vr=0.0):
    # particles on x axis; vr = radial (inward positive) speed each, u = tangential each
    req = {"setup": {"particles": [{"species": "B", "pos": [5-r0/2, 5.0], "vel": [vr, u]},
                                   {"species": "B", "pos": [5+r0/2, 5.0], "vel": [-vr, -u]}],
                     "duration": 30.0, "sample_dt": 0.05}}
    tr = diag.run(req)
    seps = [math.dist(p[0], p[1]) for p in tr.values()]
    return min(seps), max(seps)
import sys
for r0 in [8.5, 8.75, 9.0]:
    for u in [0.26, 0.27, 0.28, 0.29, 0.31, 0.32]:
        mn, mx = mm(r0, u)
        print(f"r0={r0} u={u:.2f} min={mn:.3f} max={mx:.3f}", flush=True)
