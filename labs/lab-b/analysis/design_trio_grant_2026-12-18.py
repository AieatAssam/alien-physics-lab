# Round 1 grant design (2026-12-18). Mixed A-B-C equilateral trio, side 8, tangential speed 0.4, T30.
# Predicts the first pair separation below 3 under the flat law (lawlib.py). Run with python3 -I.
import sys, math
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-b/analysis")
import lawlib as lw
species = ["A", "B", "C"]
def run(side, spd, T=30.0, h=0.01):
    R = side / math.sqrt(3); cx = cy = 5.0
    angs = [math.pi/2, math.pi/2 + 2*math.pi/3, math.pi/2 + 4*math.pi/3]
    p = [[cx + R*math.cos(a), cy + R*math.sin(a)] for a in angs]
    v = [[-spd*math.sin(a), spd*math.cos(a)] for a in angs]
    n = int(round(T/h)); t = 0.0; first = None; mn = 1e9
    for _ in range(n):
        p, v = lw.step(p, v, species, h); t += h
        for i in range(3):
            for d in range(2):
                if p[i][d] < 0: p[i][d] = -p[i][d]; v[i][d] = -v[i][d]
                if p[i][d] > 10: p[i][d] = 20 - p[i][d]; v[i][d] = -v[i][d]
        m = min(math.dist(p[i], p[j]) for i, j in [(0, 1), (0, 2), (1, 2)])
        mn = min(mn, m)
        if first is None and m < 3.0: first = round(t, 2)
    return first, round(mn, 3)
if __name__ == "__main__":
    print("side 8 speed 0.4: first sep<3 at t =", run(8.0, 0.4), "(first, min sep)")
