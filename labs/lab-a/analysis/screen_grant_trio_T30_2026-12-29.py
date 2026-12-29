"""Screen 3 mixed moving layouts, T 30, H1 c 1/1 (H 0.002 for speed). Keep min pair >= 2.5 and wall >= 0.8 over the whole run."""
import sys, math, random, json
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis")
import sim2
random.seed(11)
P = {"mode": "H1", "c_att": 1.0, "c_rep": 1.0}
T = 30.0
samples = [{"t": k * 0.5} for k in range(1, 61)]
keep, n = [], 0
while n < 150:
    sp = [random.choice("ABC") for _ in range(3)]
    if len(set(sp)) < 2:
        continue
    parts = []
    for s in sp:
        sd = random.uniform(0.2, 0.6); th = random.uniform(0, 2 * math.pi)
        parts.append({"species": s, "pos": [random.uniform(1.5, 8.5), random.uniform(1.5, 8.5)],
                      "vel": [sd * math.cos(th), sd * math.sin(th)]})
    d0 = min(math.dist(parts[i]["pos"], parts[j]["pos"]) for i in range(3) for j in range(i + 1, 3))
    if d0 < 3.0:
        continue
    n += 1
    pred = sim2.predict({"particles": parts, "duration": T, "_samples": samples}, P, H=0.002)
    mind = min(math.dist(p[i], p[j]) for p in pred.values() for i in range(3) for j in range(i + 1, 3))
    wall = min(min(p[i][0], p[i][1], 10 - p[i][0], 10 - p[i][1]) for p in pred.values() for i in range(3))
    if mind >= 2.5 and wall >= 0.8:
        keep.append((round(mind, 3), round(wall, 3), round(d0, 3), parts))
keep.sort(key=lambda k: -k[0])
print("tested", n, "kept", len(keep))
for k in keep[:3]:
    print(k[0], k[1], k[2], json.dumps(k[3]))
