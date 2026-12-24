"""Frozen-model timing check for the 2026-12-24 grant proposal (lab-vernier).

Usage: python3 -I design_grant_2026-12-24.py <repo_root>
Reads the frozen A/B/C model (labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py)
and reports, per candidate: first sub-2 time, first sub-1 time, first time a particle is
within 1.0 of a wall, minimum pair separation. Candidates are chosen by hand from these
model predictions (disclosed; standing rule 20). No data is used.
"""
import importlib.util, math, os, sys

root = sys.argv[1]
spec = importlib.util.spec_from_file_location(
    "cmm", os.path.join(root, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cmm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cmm)


def stats(setup):
    out = cmm.predict(setup)
    f2 = f1 = w = None
    mins = (99.0, None)
    for s in out:
        t = float(s["t"])
        P = s["particles"]
        m = min(math.dist(P[i]["pos"], P[j]["pos"]) for i in range(len(P)) for j in range(i + 1, len(P)))
        if m < mins[0]:
            mins = (round(m, 3), t)
        if f2 is None and m < 2:
            f2 = t
        if f1 is None and m < 1:
            f1 = t
        if w is None and any(min(q["pos"]) < 1.0 or max(q["pos"]) > 9.0 for q in P):
            w = t
    return {"sub2": f2, "sub1": f1, "wall1": w, "minsep": mins}


def square(species, side=3.5, v=0.3, cx=5.0, cy=5.0, T=30.0):
    h = side / 2
    corners = [(cx - h, cy - h), (cx + h, cy - h), (cx + h, cy + h), (cx - h, cy + h)]
    vels = [(v, 0.0), (0.0, v), (-v, 0.0), (0.0, -v)]
    return {"particles": [{"species": s, "pos": list(p), "vel": list(q)}
                          for s, p, q in zip(species, corners, vels)],
            "duration": T, "sample_dt": 0.015}


candidates = {
    "A B C A (r3-001 layout)": square("ABCA"),
    "B C A C": square("BCAC"),
    "B C A B": square("BCAB"),
    "C A B C": square("CABC"),
}
for name, setup in candidates.items():
    print(name, stats(setup))
