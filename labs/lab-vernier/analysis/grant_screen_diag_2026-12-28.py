import importlib.util, math, random, sys
spec = importlib.util.spec_from_file_location("cm", sys.argv[1] + "/labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py")
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
rng = random.Random(5)
rows = []
for _ in range(40):
    sp = ["A", "B", "C"]
    pos = [[rng.uniform(3.5, 6.5), rng.uniform(3.5, 6.5)] for _ in range(3)]
    vel = [[rng.uniform(-0.4, 0.4), rng.uniform(-0.4, 0.4)] for _ in range(3)]
    setup = dict(particles=[{"species": sp[i], "pos": pos[i], "vel": vel[i]} for i in range(3)], duration=6.0, sample_dt=0.02)
    pred = cm.predict(setup)
    dmin = 9e9; wmin = 9e9; t1 = None
    for s in pred:
        ps = [p["pos"] for p in s["particles"]]
        d = min(math.dist(ps[i], ps[j]) for i in range(3) for j in range(i+1, 3))
        dmin = min(dmin, d); wmin = min(wmin, min(min(min(p), 10 - max(p)) for p in ps))
        if t1 is None and d < 1.0: t1 = s["t"]
    rows.append((round(dmin,3), t1, round(wmin,3)))
rows.sort()
for r in rows[::4]: print(r)
print("n with dmin>=0.6:", sum(r[0]>=0.6 for r in rows), " wmin>=1:", sum(r[2]>=1.0 for r in rows), " sub1 seen:", sum(r[1] is not None for r in rows))
