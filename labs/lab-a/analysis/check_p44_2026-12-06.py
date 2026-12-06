import importlib.util, json, math, time, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p44", os.path.join(ROOT, "out/papers/P-0044/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
def traj(s): return [[p["pos"] for p in sorted(st["particles"], key=lambda q: q["id"])] for st in sorted(s, key=lambda z: z["t"])]
def rmse(p, q):
    s = n = 0
    for a, b in zip(p, q):
        for x, y in zip(a, b):
            s += (x[0]-y[0])**2 + (x[1]-y[1])**2; n += 2
    return math.sqrt(s/n)/10
cases = [("2026-12-06/r2/lab-a/%03d" % i, "r2", i) for i in range(1, 12)] + [("2026-12-06/r1/lab-a/%03d" % i, "r1", i) for i in range(1, 10)]
worst = 0
for rid, rd, i in cases:
    req = json.load(open(f"{ROOT}/requests/2026-12-06/{rd}/lab-a/{i:03d}.json"))
    res = json.load(open(f"{ROOT}/results/2026-12-06/{rd}/lab-a/{i:03d}.json"))
    e = rmse(traj(m.predict(req["setup"])), traj(res["samples"]))
    worst = max(worst, e)
    print(rid, len(req["setup"]["particles"]), req["setup"]["duration"], round(e, 4))
print("worst RMSE/L", round(worst, 4))
# long, moving, in-domain: must return, not refuse
setup = {"particles": [{"species": "A", "pos": [2.0, 2.0], "vel": [0.7, -0.4]},
                       {"species": "C", "pos": [7.5, 2.5], "vel": [-0.3, 0.5]},
                       {"species": "B", "pos": [4.5, 8.0], "vel": [0.2, 0.1]}],
         "duration": 30.0, "sample_dt": 0.05}
t0 = time.time(); s = m.predict(setup); print("T=30 N=3 samples", len(s), "time", round(time.time()-t0, 2), "s")
