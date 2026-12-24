"""Frozen-model timing check for round-3 requests of 2026-12-24 (read-only, no data used).
Run: python3 -I design_r3_2026-12-24.py <repo_root>
For each layout prints: first sub-2 and sub-1 time, first time any particle is within 1.0 of a wall,
and minimum pair separation over the run. Pre-registered bars apply only to the windows stated in the notebook.
"""
import importlib.util, math, os, sys

REPO = sys.argv[1]
spec = importlib.util.spec_from_file_location(
    "cm", os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)
L = 10.0


def msep(ps):
    return min(math.dist(ps[i], ps[j]) for i in range(len(ps)) for j in range(i + 1, len(ps)))


LAYOUTS = {
    "BCAB_T30 (pre-registered proposal)": dict(
        particles=[{"species": "B", "pos": [3.25, 3.25], "vel": [0.3, 0.0]},
                   {"species": "C", "pos": [6.75, 3.25], "vel": [0.0, 0.3]},
                   {"species": "A", "pos": [6.75, 6.75], "vel": [-0.3, 0.0]},
                   {"species": "B", "pos": [3.25, 6.75], "vel": [0.0, -0.3]}],
        duration=30.0, sample_dt=0.015),
    "ABC_3body_T6 (candidate)": dict(
        particles=[{"species": "A", "pos": [3.0, 3.0], "vel": [0.3, 0.0]},
                   {"species": "B", "pos": [6.5, 3.0], "vel": [0.0, 0.3]},
                   {"species": "C", "pos": [4.75, 6.03], "vel": [0.0, -0.3]}],
        duration=6.0, sample_dt=0.003),
}

for name, setup in LAYOUTS.items():
    pred = cm.predict(setup)
    t_sub2 = t_sub1 = t_wall = None
    dmin = 9e9
    for s in pred:
        ps = [p["pos"] for p in s["particles"]]
        d = msep(ps)
        dmin = min(dmin, d)
        if t_sub2 is None and d < 2.0:
            t_sub2 = s["t"]
        if t_sub1 is None and d < 1.0:
            t_sub1 = s["t"]
        if t_wall is None and any(min(p) < 1.0 or max(p) > L - 1.0 for p in ps):
            t_wall = s["t"]
    print(f"{name}: first sub-2 t={t_sub2}, first sub-1 t={t_sub1}, first wall<1.0 t={t_wall}, "
          f"min sep over run={dmin:.3f}, n_samples={len(pred)}")
