# lab-b: check faster-spinning clean square layouts (side 5.5-6.0) with P-0052 predict(). Usage: python3 -I ... <repo_root>
import sys, os, json, math, importlib.util
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("m52", os.path.join(root, "papers", "P-0052", "model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
def square(cx, cy, s, th):
    base = [(-s/2, -s/2), (s/2, -s/2), (s/2, s/2), (-s/2, s/2)]
    return [[cx + math.cos(th)*bx - math.sin(th)*by, cy + math.sin(th)*bx + math.cos(th)*by] for bx, by in base]
cases = [("ACBC", 5.95, 0.0, 6.0, 5.0, 0.25), ("ACBC", 5.95, 0.0, 6.0, 5.0, 0.4), ("BCBC", 5.66, 0.0, 5.0, 5.0, 0.25),
         ("ABCB", 5.9, 0.0, 5.0, 5.0, 0.25), ("ABCB", 5.9, 0.0, 5.0, 5.0, 0.4), ("ACAC", 5.52, 0.0, 5.0, 5.0, 0.3)]
for pat, s, th, cx, cy, spin in cases:
    pos = square(cx, cy, s, th)
    ds = [math.dist(pos[i], pos[j]) for i in range(4) for j in range(i+1, 4)]
    vel = [[-spin*(p[1]-cy), spin*(p[0]-cx)] for p in pos]
    parts = [{"species": pat[i], "pos": pos[i], "vel": vel[i]} for i in range(4)]
    out = m.predict({"particles": parts, "duration": 30.0, "sample_dt": 0.05})
    mins = min(math.dist(sp["particles"][i]["pos"], sp["particles"][j]["pos"]) for sp in out for i in range(4) for j in range(i+1, 4))
    walls = sum(1 for p in out[-1]["particles"] if p["pos"][0] in (0.0, 10.0))
    print("pat=%s side=%.2f spin=%.2f init_d=[%.2f,%.2f] predicted_minsep=%.2f" % (pat, s, spin, min(ds), max(ds), mins))
    print(json.dumps({"particles": parts}))
