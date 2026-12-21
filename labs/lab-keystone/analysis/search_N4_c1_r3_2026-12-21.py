"""Search N=4 layouts for P-0052 c1 check: all initial pair seps in [5,9], predicted min pair sep >= 3.0 (P-0052 predict)."""
import importlib.util, math, os, sys, itertools
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p0052", os.path.join(root, "papers/P-0052/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
base = [(2.0, 2.0), (8.0, 2.0), (8.0, 8.0), (2.0, 8.0)]
best = []
species_sets = [("A","C","B","C"), ("A","B","C","C"), ("C","A","B","C"), ("A","C","C","B")]
vels = [(0.0,0.0), (0.1,0.0), (0.0,0.1), (-0.1,0.0), (0.0,-0.1)]
for sp in species_sets:
    for vs in itertools.product(vels, repeat=2):
        for vb in [(0.0,0.0)]:
            pass
    for v in itertools.product(vels, repeat=4):
        parts = [{"species": s, "pos": list(p), "vel": list(vv)} for s, p, vv in zip(sp, base, v)]
        setup = {"particles": parts, "duration": 5.0, "sample_dt": 0.05}
        pred = m.predict(setup)
        ms = min(math.dist(s["particles"][a]["pos"], s["particles"][b]["pos"]) for s in pred for a in range(4) for b in range(a+1, 4))
        best.append((round(ms, 3), "".join(sp), v))
best.sort(reverse=True)
for row in best[:8]:
    print(row)
