"""Contact window scan for candidate 16-B lattice runs under the P-0040 law (rule 23). Usage: python3 -I <this> <repo>"""
import importlib.util, math, os, sys
ROOT = sys.argv[1]
spec = importlib.util.spec_from_file_location("m40", os.path.join(ROOT, "papers", "P-0040", "model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
def lattice(sp, origin):
    return [{"species": "B", "pos": [origin + i * sp, origin + j * sp], "vel": [0.0, 0.0]} for i in range(4) for j in range(4)]
def minsep_over(sp, origin, T, dt):
    m.T_MAX = 100.0
    setup = {"particles": lattice(sp, origin), "duration": T, "sample_dt": dt}
    try:
        s = m.predict(setup)
        best = min(min(math.dist(a["pos"], b["pos"]) for i, a in enumerate(x["particles"]) for b in x["particles"][i+1:]) for x in s)
        return "no contact, min sep over run %.3f" % best
    except ValueError as e:
        return "CONTACT: " + str(e)[:60]
for sp in (3.2, 3.3):
    for T in (1.0, 3.0, 5.0, 10.0):
        print(sp, T, minsep_over(sp, 0.2 if sp == 3.2 else 0.1, T, 0.005 if T > 3 else 0.0015))
