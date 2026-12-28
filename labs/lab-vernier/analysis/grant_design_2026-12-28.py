"""Timing screen for tonight's grant layout (lab-vernier, 2026-12-28). Model-based design selection: disclosed in the notebook.
Run: python3 -I grant_design_2026-12-28.py <repo_root>
Uses the frozen A/B/C charge-mass model (labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py) read-only.
Reports per candidate: min pair separation, first time a pair is under 1.0 and under 0.8, min wall clearance, and whether
the layout is interior (no particle within 1.0 of a wall) over the full window.
"""
import importlib.util, math, os, sys

REPO = sys.argv[1]
spec = importlib.util.spec_from_file_location(
    "cm", os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cm)
L = 10.0


def cand(name, parts, dur):
    return name, dict(particles=[{"species": s, "pos": p, "vel": v} for s, p, v in parts], duration=dur, sample_dt=0.01)


CANDS = [
    # A and C pass each other tangentially at small impact parameter; B is a far spectator.
    cand("AC_pass_B_spectator_T8", [("A", [4.0, 5.0], [0.3, 0.0]), ("C", [5.5, 4.2], [-0.3, 0.0]),
                                    ("B", [5.0, 8.0], [0.0, 0.0])], 8.0),
    cand("AC_pass_B_moving_T8", [("A", [4.0, 5.0], [0.3, 0.0]), ("C", [5.5, 4.2], [-0.3, 0.0]),
                                 ("B", [5.0, 8.0], [0.0, -0.2])], 8.0),
    cand("AC_offset_B_T8", [("A", [3.5, 4.5], [0.4, 0.1]), ("C", [5.2, 5.0], [-0.4, 0.0]),
                            ("B", [4.4, 7.4], [0.0, -0.2])], 8.0),
    cand("ACB_triangle_T10", [("A", [4.0, 4.0], [0.2, 0.0]), ("C", [5.0, 4.0], [-0.2, 0.0]),
                              ("B", [4.5, 6.2], [0.0, -0.3])], 10.0),
]


def msep(ps):
    return min(math.dist(ps[i], ps[j]) for i in range(len(ps)) for j in range(i + 1, len(ps)))


for name, setup in CANDS:
    pred = cm.predict(setup)
    t1 = t08 = tw = None
    dmin, wmin = 9e9, 9e9
    for s in pred:
        ps = [p["pos"] for p in s["particles"]]
        d = msep(ps)
        dmin = min(dmin, d)
        w = min(min(min(p), L - max(p)) for p in ps)
        wmin = min(wmin, w)
        if t1 is None and d < 1.0:
            t1 = s["t"]
        if t08 is None and d < 0.8:
            t08 = s["t"]
        if tw is None and w < 1.0:
            tw = s["t"]
    print(f"{name}: min_sep={dmin:.3f} t_sub1={t1} t_sub0.8={t08} min_wall_clear={wmin:.3f} t_wall<1={tw}")
