import sys, math, random
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis")
import sim2
random.seed(7)
P = {"mode": "H1", "c_att": 1.0, "c_rep": 1.0}
rows = []
n = 0
while n < 60:
    sp = [random.choice("ABC") for _ in range(3)]
    parts = []
    for s in sp:
        x, y = random.uniform(1.5, 8.5), random.uniform(1.5, 8.5)
        sd = random.uniform(0.2, 0.6); th = random.uniform(0, 2*math.pi)
        parts.append({"species": s, "pos": [x, y], "vel": [sd*math.cos(th), sd*math.sin(th)]})
    d0 = min(math.dist(parts[i]["pos"], parts[j]["pos"]) for i in range(3) for j in range(i+1,3))
    if d0 < 3.0: continue
    n += 1
    setup = {"particles": parts, "duration": 20.0, "_samples": [{"t": k*0.5} for k in range(1, 41)]}
    pred = sim2.predict(setup, P, H=0.002)
    mind = min(math.dist(pos[i], pos[j]) for pos in pred.values() for i in range(3) for j in range(i+1,3))
    rows.append((round(d0,2), round(mind,2), "".join(sp)))
rows.sort(key=lambda r: -r[1])
print(rows[:10])
print("median min-dist", sorted(r[1] for r in rows)[len(rows)//2])
