"""Pre-registration check for the 2026-12-23 grant proposal (lab-vernier).

Usage: python3 -I design_grant_2026-12-23.py <repo_root>
Reads the frozen A/B/C model from labs/lab-vernier/analysis and reports, for each
candidate design, the model's first sub-2 time, first sub-1 time, first time any
particle is within 1.0 of a wall, and the minimum pair separation.
Disclosed: the candidates are chosen by hand, using the model's own predictions
(standing rule 20). Not a selection on data.
"""
import importlib.util, json, math, os, sys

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


req = json.load(open(os.path.join(root, "requests/2026-12-22/r3/lab-vernier/001.json")))
v = 0.3
candidates = {
    "r3-001 negated velocities T30": {"particles": [dict(p, vel=[-p["vel"][0], -p["vel"][1]])
                                                  for p in req["setup"]["particles"]],
                                      "duration": 30.0, "sample_dt": 0.015},
    "r3-001 half speed T30": {"particles": [dict(p, vel=[0.5 * p["vel"][0], 0.5 * p["vel"][1]])
                                           for p in req["setup"]["particles"]],
                              "duration": 30.0, "sample_dt": 0.015},
    "interior square 3.5 T30 (proposed)": {"particles": [
        {"species": "A", "pos": [3.0, 3.0], "vel": [v, 0.0]},
        {"species": "B", "pos": [6.5, 3.0], "vel": [0.0, v]},
        {"species": "C", "pos": [6.5, 6.5], "vel": [-v, 0.0]},
        {"species": "A", "pos": [3.0, 6.5], "vel": [0.0, -v]}],
        "duration": 30.0, "sample_dt": 0.015},
}
for name, setup in candidates.items():
    print(name, stats(setup))
