import importlib.util, math, sys
spec = importlib.util.spec_from_file_location("cm", sys.argv[1] + "/labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py")
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
def run(name, parts, T):
    setup = dict(particles=[{"species": s, "pos": p, "vel": v} for s, p, v in parts], duration=T, sample_dt=0.01)
    pred = cm.predict(setup)
    dmin = 9e9; wmin = 9e9; t1 = None; tw = None; cmin = None
    for s in pred:
        ps = [p["pos"] for p in s["particles"]]
        d = min(math.dist(ps[i], ps[j]) for i in range(len(ps)) for j in range(i+1, len(ps)))
        w = min(min(min(p), 10 - max(p)) for p in ps)
        if d < dmin: dmin, cmin = d, s["t"]
        wmin = min(wmin, w)
        if t1 is None and d < 1.0: t1 = s["t"]
        if tw is None and w < 1.0: tw = s["t"]
    print(f"{name} T={T}: min_sep={dmin:.3f} at t={cmin:.2f} first_sub1={t1} min_wall={wmin:.3f} first_wall<1={tw}")
    return pred
L1 = [("A", [4.2, 5.0], [2.5, 0.0]), ("C", [5.8, 5.0], [-2.5, 0.0]), ("B", [5.0, 8.2], [0.0, 0.0])]
L2 = [("A", [4.2, 5.0], [1.5, 0.0]), ("C", [5.8, 5.0], [-1.5, 0.0]), ("B", [5.0, 8.2], [0.0, 0.0])]
L3 = [("A", [4.2, 4.6], [2.0, 0.0]), ("C", [5.8, 4.6], [-2.0, 0.0]), ("B", [5.0, 8.0], [0.0, 0.0])]
for nm, lay in [("L1", L1), ("L2", L2), ("L3", L3)]:
    for T in (1.5, 2.0, 3.0):
        run(nm, lay, T)
print("--- speed scan, B spectator at (5,8.0) rest")
for v in (2.5, 3.0):
    for yoff in (4.6, 4.8):
        lay = [("A", [4.2, yoff], [v, 0.0]), ("C", [5.8, yoff], [-v, 0.0]), ("B", [5.0, 8.0], [0.0, 0.0])]
        for T in (1.0, 1.2):
            run(f"v{v}_y{yoff}", lay, T)
