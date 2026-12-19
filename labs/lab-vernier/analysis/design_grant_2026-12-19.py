"""Design tonight's grant proposal: 8 mixed, MOVING particles, same 2.2 grid as 2026-12-18/r3/001 but with
row velocities. Checks the frozen charge-mass model: first model sub-1 approach (sets the pre-contact window),
boundary safety over T 20 (particles stay in [0,10]), and the setup JSON. Read-only except for printing."""
import importlib.util, json, math, os, sys

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("cm", os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)

def setup(v, dt=0.01, T=20.0):
    sp = "ABCABCAB"
    xs = [2.0, 4.2, 6.4, 8.6]
    pts = []
    for row, y in enumerate([4.0, 6.2]):
        for k, x in enumerate(xs):
            i = row * 4 + k
            pts.append({"species": sp[i], "pos": [x, y], "vel": [v[row][0], v[row][1]]})
    return {"particles": pts, "duration": T, "sample_dt": dt}

def first_sub1(s, T=20.0, dt=0.01):
    pred = cm.predict(s)
    t0 = None
    for p in pred:
        ps = p["particles"]
        d = min(math.dist(ps[i]["pos"], ps[j]["pos"]) for i in range(len(ps)) for j in range(i+1, len(ps)))
        if d < 1.0: return p["t"], d
    return None, None

def bounds(s):
    pred = cm.predict(s)
    lo = min(min(q["pos"][k] for q in p["particles"]) for p in pred for k in range(2))
    hi = max(max(q["pos"][k] for q in p["particles"]) for p in pred for k in range(2))
    return lo, hi

cands = {
    "rest": [(0.0, 0.0), (0.0, 0.0)],
    "counter_0.3": [(0.3, 0.0), (-0.3, 0.0)],
    "counter_0.2": [(0.2, 0.0), (-0.2, 0.0)],
    "shear_0.25_y": [(0.0, 0.25), (0.0, -0.25)],
    "row_0.3_up": [(0.3, 0.3), (0.3, 0.3)],
}
for name, v in cands.items():
    s = setup(v)
    t1, d1 = first_sub1(s)
    lo, hi = bounds(s)
    print(json.dumps({"cand": name, "first_model_sub1_t": t1, "min_d_at_that_t": None if d1 is None else round(d1, 3),
                      "model_coord_range": [round(lo, 3), round(hi, 3)]}))
