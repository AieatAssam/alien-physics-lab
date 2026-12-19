"""Search an 8-particle moving pre-contact layout for 2026-12-19 r3 (model keeps every pair >= 2.0 over T).
Read-only apart from printing."""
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

sp = "ABCABCAB"
xs = [1.0, 3.6, 6.2, 8.8]
ys = [2.0, 7.0]
cands = {}
for vx, vy, name in [(0.1, 0.0, "rows_0.1x"), ((0.0, 0.1), (0.0, 0.1), "y"), (0.0, 0.0, "rest")]:
    pass
def layout(v_top, v_bot):
    parts = []
    for row, y in enumerate(ys):
        for k, x in enumerate(xs):
            i = row*4 + k
            vel = v_top if row == 0 else v_bot
            parts.append((sp[i], (x, y), vel))
    return parts
for name, vt, vb in [
    ("rest", (0.0,0.0), (0.0,0.0)),
    ("counter_0.1", (0.1,0.0), (-0.1,0.0)),
    ("counter_0.2", (0.2,0.0), (-0.2,0.0)),
    ("shear_0.15y", (0.0,0.15), (0.0,-0.15)),
    ("common_0.2x", (0.2,0.0), (0.2,0.0)),
]:
    p = layout(vt, vb)
    for T in [1.5, 3.0]:
        dmin, t2 = run(p, T)
        print(json.dumps({"cand": f"8body_{name}_T{T}", "min_sep_T": dmin, "first_sub2_t": t2}))
