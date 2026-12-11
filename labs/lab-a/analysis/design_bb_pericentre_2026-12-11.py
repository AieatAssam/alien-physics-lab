"""Design: B-B pairs at r0 = 8 along x (centre (5,5)), equal and opposite tangential speed u per particle (along y).
Law min/max separation over T = 30 for a grid of u, to pick pericentre targets 4.5, 3.5, 2.6, 2.0. Run with -I."""
import importlib.util, math
spec = importlib.util.spec_from_file_location("diag", "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-a/analysis/diag_bb_window_2026-12-11.py")
diag = importlib.util.module_from_spec(spec); spec.loader.exec_module(diag)
import sys

def design(u):
    req = {"setup": {"particles": [{"species": "B", "pos": [1.0, 5.0], "vel": [0.0, u]},
                                   {"species": "B", "pos": [9.0, 5.0], "vel": [0.0, -u]}],
                     "duration": 30.0, "sample_dt": 0.05}}
    tr = diag.run(req)
    seps = [math.dist(p[0], p[1]) for p in tr.values()]
    return min(seps), max(seps)

if __name__ == "__main__":
    for u in [0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.70, 0.80, 0.90, 1.00]:
        mn, mx = design(u)
        print(f"u={u:.2f} law min sep={mn:.3f} max sep={mx:.3f}")
