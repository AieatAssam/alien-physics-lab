"""Pre-registered predictions for 2026-12-25 r2 lab-a requests (sep positions, t samples)."""
import sys, math
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-a/analysis")
import sim2

H2 = {"mode": "H1", "c_att": 1.0, "c_rep": 0.6}
H1 = {"mode": "H1", "c_att": 1.0, "c_rep": 1.0}
PB = {"mode": "pb", "c_att": 1.0, "c_rep": 1.0}

def run(parts, dur, sample_ts, p):
    setup = {"particles": parts, "_samples": [{"t": t} for t in sample_ts]}
    pred = sim2.predict(setup, p)
    return pred

def sep(pred, t):
    a, b = pred[t]
    return math.dist(a, b)

ts = [1.0, 4.0, 8.0]
ac = [{"species": "A", "pos": [4.7, 5.0], "vel": [0, 0]}, {"species": "C", "pos": [5.3, 5.0], "vel": [0, 0]}]
for name, p in [("H1", H1), ("H2", H2)]:
    pr = run(ac, 8.0, ts, p)
    print("AC0.6 T8", name, [round(sep(pr, t), 2) for t in ts])
bc = [{"species": "B", "pos": [4.7, 5.0], "vel": [0, 0]}, {"species": "C", "pos": [5.3, 5.0], "vel": [0, 0]}]
pr = run(bc, 8.0, ts, H2)
print("BC0.6 T8 H2", [round(sep(pr, t), 2) for t in ts])
for label, parts in [("AB1.0", [{"species": "A", "pos": [4.5, 5.0], "vel": [0, 0]}, {"species": "B", "pos": [5.5, 5.0], "vel": [0, 0]}]),
                     ("AB1.2", [{"species": "A", "pos": [4.4, 5.0], "vel": [0, 0]}, {"species": "B", "pos": [5.6, 5.0], "vel": [0, 0]}])]:
    for name, p in [("H1", H1), ("PB", PB)]:
        pr = run(parts, 1.0, [0.5, 1.0], p)
        print(label, "T1", name, [round(sep(pr, t), 3) for t in [0.5, 1.0]])
