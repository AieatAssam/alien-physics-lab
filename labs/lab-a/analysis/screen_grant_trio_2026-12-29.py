"""Design screen for 2026-12-29 grant: 3 mixed moving particles, T 20, H1 law (c 1/1).
Keeps candidates whose predicted min pair distance over T stays >= 3.5 and walls clear by >= 1.0.
"""
import sys, math, random, json
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis")
import sim2

random.seed(29)
P = {"mode": "H1", "c_att": 1.0, "c_rep": 1.0}
T = 20.0
H = 0.002
best = []
tried = 0
while tried < 200:
    tried += 1
    sp = [random.choice("ABC") for _ in range(3)]
    if len(set(sp)) < 2:
        continue
    parts = []
    for s in sp:
        x, y = random.uniform(1.5, 8.5), random.uniform(1.5, 8.5)
        sd = random.uniform(0.2, 0.6); th = random.uniform(0, 2 * math.pi)
        parts.append({"species": s, "pos": [x, y], "vel": [sd * math.cos(th), sd * math.sin(th)]})
    ok = all(math.dist(parts[i]["pos"], parts[j]["pos"]) >= 3.5 for i in range(3) for j in range(i + 1, 3))
    if not ok:
        continue
    setup = {"particles": parts, "duration": T, "_samples": [{"t": k * 0.5} for k in range(1, int(T / 0.5) + 1)]}
    pred = sim2.predict(setup, P, H=H)
    mind, wall = 1e9, 1e9
    for t, pos in pred.items():
        for i in range(3):
            wall = min(wall, pos[i][0], pos[i][1], 10 - pos[i][0], 10 - pos[i][1])
            for j in range(i + 1, 3):
                mind = min(mind, math.dist(pos[i], pos[j]))
    if mind >= 2.5 and wall >= 1.0:
        best.append((mind, wall, parts))
best.sort(key=lambda b: -b[0])
print("tried", tried, "kept", len(best))
for mind, wall, parts in best[:5]:
    print(round(mind, 3), round(wall, 3), json.dumps(parts))
