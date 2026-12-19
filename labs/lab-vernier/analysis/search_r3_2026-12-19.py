"""Search pre-contact research setups for 2026-12-19 r3: model keeps every pair >= 2.0 over the window.
Prints candidates whose model min separation over T stays >= 2.0. Read-only apart from printing."""
import importlib.util, math, os, json
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("cm", os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)

def run(parts, T, dt=0.01):
    setup = {"particles": [{"species": s, "pos": list(p), "vel": list(v)} for s, p, v in parts], "duration": T, "sample_dt": dt}
    dmin, t2 = 1e9, None
    for fr in cm.predict(setup):
        ps = fr["particles"]
        d = min(math.dist(ps[i]["pos"], ps[j]["pos"]) for i in range(len(ps)) for j in range(i+1, len(ps)))
        dmin = min(dmin, d)
        if d < 2.0 and t2 is None: t2 = fr["t"]
    return round(dmin, 3), t2

out = []
# 2-body same species, rest and approach
for sp in ["A", "B", "C"]:
    for s in [4.0, 4.5, 5.0]:
        for v in [0.0, 0.15]:
            p = [(sp, (3.0, 3.0), (v, 0.0)), (sp, (3.0 + s, 3.0), (-v, 0.0))]
            dmin, t2 = run(p, 3.0)
            out.append((f"{sp}{sp}_s{s}_v{v}", dmin, t2))
# 3-body moving, mixed
for name, parts in {
    "ABC_tri3.5_drift": [("A",(2.0,3.0),(0.2,0.0)),("B",(5.5,3.0),(0.2,0.0)),("C",(3.75,6.03),(0.2,0.0))],
    "ABC_tri4_spin": [("A",(2.0,3.0),(0.0,0.2)),("B",(6.0,3.0),(0.0,-0.2)),("C",(4.0,6.46),(0.2,0.0))],
    "ACB_line4_moveouter": [("A",(1.5,4.0),(0.2,0.0)),("C",(5.5,4.0),(0.0,0.0)),("B",(9.0,4.0),(-0.2,0.0))],
    "CAB_line4_moveall": [("C",(1.5,4.0),(0.15,0.0)),("A",(5.5,4.0),(0.15,0.0)),("B",(9.0,4.0),(0.15,0.0))],
    "AAB_tri4_moving": [("A",(2.0,3.0),(0.2,0.1)),("A",(6.0,3.0),(-0.2,0.1)),("B",(4.0,6.46),(0.0,-0.2))],
    "ABC_tri4_rotating": [("A",(3.0,3.0),(0.0,0.25)),("B",(7.0,3.0),(0.0,-0.25)),("C",(5.0,6.46),(0.0,0.0))],
}.items():
    for T in [1.5, 3.0]:
        dmin, t2 = run(parts, T)
        out.append((f"{name}_T{T}", dmin, t2))
for row in out:
    print(json.dumps({"cand": row[0], "min_sep_T": row[1], "first_sub2_t": row[2]}))
