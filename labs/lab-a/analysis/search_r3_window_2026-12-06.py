import importlib.util, itertools, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p43", os.path.join(ROOT, "papers/P-0043/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.Q["C"] = -0.5; m.M["C"] = 0.42
def part(sp, x, y, vx=0.0, vy=0.0):
    return {"species": sp, "pos": [x, y], "vel": [vx, vy]}
def seps(s):
    lo, hi = 1e9, 0
    for st in s:
        pp = [p["pos"] for p in st["particles"]]
        for i in range(len(pp)):
            for j in range(i+1, len(pp)):
                d = math.dist(pp[i], pp[j]); lo, hi = min(lo, d), max(hi, d)
    return lo, hi
res = []
for a in [5.0, 5.5, 6.0, 6.5]:
  for b in [5.0, 5.5, 6.0, 6.5]:
    if math.hypot(a, b) > 9.0: continue
    corners = [(2.0, 2.0), (2.0 + a, 2.0), (2.0 + a, 2.0 + b), (2.0, 2.0 + b)]
    for sp in itertools.product("ABC", repeat=4):
        if len(set(sp)) < 3 or sp[0] != "A": continue
        for T in [1.0, 2.0]:
            ps = [part(sp[k], *corners[k]) for k in range(4)]
            try: out = m.predict({"particles": ps, "duration": T, "sample_dt": 0.01})
            except ValueError as e: continue
            lo, hi = seps(out)
            if lo >= 5.2 and hi <= 9.0:
                res.append((T, a, b, "".join(sp), round(lo, 3), round(hi, 3)))
for r in res[:60]: print(r)
print("count", len(res))
