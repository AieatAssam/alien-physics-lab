"""Screen moving attractive-pair designs at sep 3.0 under H1 (base law). Pick tangential speed
that keeps the pair >= 2.5 apart over T 4 (clean for a 2.5 floor test)."""
import math, sys
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis")
import sim2
P = {"mode": "H1", "c_att": 1.0, "c_rep": 1.0}
def run(sp, sep, v, T=4.0, dt=0.01):
    x0 = 5.0 - sep/2; x1 = 5.0 + sep/2
    parts = [{"species": sp[0], "pos": [x0, 5.0], "vel": [0.0, -v/2]},
             {"species": sp[1], "pos": [x1, 5.0], "vel": [0.0, v/2]}]
    setup = {"particles": parts}
    ts = [round(i*dt, 6) for i in range(int(round(T/dt))+1)]
    setup["_samples"] = [{"t": t} for t in ts]
    grid = sim2.predict(setup, P)
    mind = min(math.dist(p[0], p[1]) for p in grid.values())
    return mind
for pair in ["AA", "CC", "AB"]:
    for v in [0.0, 0.2, 0.4, 0.6, 0.8]:
        print(pair, v, round(run(pair, 3.0, v), 3))
