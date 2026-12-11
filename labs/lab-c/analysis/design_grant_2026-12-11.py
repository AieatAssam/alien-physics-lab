# Search for a contact-free 8-particle mixed grant design using the pair-summed P-0036 law (T10 screen, then T30 check).
# Usage: python3 design_grant_2026-12-11.py <repo_root>   (needs numpy)
import sys, math, os, importlib.util, random, json
import numpy as np
ROOT = sys.argv[1]
spec_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "score_2026-12-10_r3.py")
spec = importlib.util.spec_from_file_location("sc", spec_path)
sc = importlib.util.module_from_spec(spec)
sys.argv = [spec_path, ROOT]
spec.loader.exec_module(sc)
sc.H = 0.004
random.seed(7)
best = None
def minsep(parts, T, dt):
    times = [round(i * dt, 9) for i in range(int(round(T / dt)) + 1)]
    pred = sc.predict_path({"particles": parts, "duration": T, "sample_dt": dt}, times)
    n = len(parts)
    return min(math.dist(pred[k, i], pred[k, j]) for k in range(len(times)) for i in range(n) for j in range(i + 1, n))
cands = []
for trial in range(24):
    sp = ["A", "C", "A", "C", "A", "C", "B", "B"]
    # 4x2 grid with jitter, velocities small
    parts = []
    k = 0
    for gx in range(4):
        for gy in range(2):
            x = 1.25 + gx * 2.5 + random.uniform(-0.2, 0.2)
            y = 2.5 + gy * 5.0 + random.uniform(-0.2, 0.2)
            v = [random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3)]
            parts.append({"species": sp[k], "pos": [round(x, 3), round(y, 3)], "vel": [round(v[0], 3), round(v[1], 3)]})
            k += 1
    random.shuffle(parts)
    s = minsep(parts, 10.0, 0.02)
    cands.append((s, parts))
cands.sort(key=lambda z: -z[0])
print("best T10 min sep over candidates:", [round(c[0], 3) for c in cands[:5]])
s10, parts = cands[0]
s30 = minsep(parts, 30.0, 0.02)
print(f"chosen design: T10 min={s10:.3f}  T30 min={s30:.3f}  cost(T30, n=8)={1+0.02*8*30:.2f}")
print(json.dumps(parts))
