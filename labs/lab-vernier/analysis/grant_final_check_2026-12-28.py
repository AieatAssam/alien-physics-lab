import importlib.util, math, sys
spec = importlib.util.spec_from_file_location("cm", sys.argv[1] + "/labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py")
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
parts = [("A", [4.2, 4.6], [2.5, 0.0]), ("C", [5.8, 4.6], [-2.5, 0.0]), ("B", [5.0, 8.0], [0.0, -0.3])]
setup = dict(particles=[{"species": s, "pos": p, "vel": v} for s, p, v in parts], duration=1.0, sample_dt=0.0005)
pred = cm.predict(setup)
dmin = 9e9; wmin = 9e9; tmin = None; d0 = min(math.dist(parts[i][1], parts[j][1]) for i in range(3) for j in range(i+1,3))
for s in pred:
    ps = [p["pos"] for p in s["particles"]]
    d = min(math.dist(ps[i], ps[j]) for i in range(3) for j in range(i+1,3))
    if d < dmin: dmin, tmin = d, s["t"]
    wmin = min(wmin, min(min(min(p), 10 - max(p)) for p in ps))
print(f"n_samples={len(pred)} init_min_sep={d0:.3f} min_sep={dmin:.3f} at t={tmin} min_wall_clear={wmin:.3f}")
