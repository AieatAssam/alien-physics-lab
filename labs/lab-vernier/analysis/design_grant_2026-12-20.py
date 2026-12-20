"""Design check for the 2026-12-20 grant proposal (lab-vernier).

Goal: a main-event run that measures the sub-1 short-range force for a pair that cannot collapse to contact.
A-C is repulsive in the frozen model (Q_A Q_C < 0), so a head-on A-C approach turns around at a finite
minimum separation. That turnaround distance is set directly by the sub-1 force law.

For each candidate setup this prints the frozen model's min separation over T, the first time the pair
is inside 1.0 and 1.5, and whether the model stays finite. Read-only.
"""
import importlib.util
import math
import os

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location(
    "cm", os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)


def run(name, particles, dur, dt):
    setup = {"particles": particles, "duration": dur, "sample_dt": dt}
    out = cm.predict(setup)
    finite = all(math.isfinite(c) for s in out for p in s["particles"] for c in p["pos"])
    seps = []
    for s in out:
        ps = s["particles"]
        seps.append((s["t"], min(math.dist(ps[i]["pos"], ps[j]["pos"])
                                 for i in range(len(ps)) for j in range(i + 1, len(ps)))))
    t1 = next((t for t, r in seps if r < 1.5), None)
    t05 = next((t for t, r in seps if r < 1.0), None)
    rmin = min(r for _, r in seps)
    t_rmin = next(t for t, r in seps if r == rmin)
    print(f"{name}: finite={finite} t_sub1.5={t1} t_sub1.0={t05} "
          f"min_sep={rmin:.3f} at t={t_rmin} end_sep={seps[-1][1]:.3f}")
    return rmin


C = []
# candidates: head-on A-C, C at rest or moving, impact offsets
for vA in (0.4, 0.6, 0.8):
    for dy in (0.0, 0.2, 0.4):
        C.append((f"AC head-on vA={vA} dy={dy}",
                  [{"species": "A", "pos": [3.0, 5.0], "vel": [vA, 0.0]},
                   {"species": "C", "pos": [7.0, 5.0 + dy], "vel": [-vA, 0.0]}], 6.0, 0.005))
for name, parts, dur, dt in C:
    run(name, parts, dur, dt)
