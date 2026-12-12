# Pre-registration design for round-3 crowd tests, using lawlib (pair-sum law).
# Usage: python3 -I <this> <repo>/labs/lab-b/analysis
import sys, math
sys.path.insert(0, sys.argv[1])
import lawlib

def run(name, pos, vel, sp, T, dt=0.05):
    ms, tms = 1e9, None
    pos = [list(p) for p in pos]; vel = [list(v) for v in vel]
    t = 0.0
    traj_min = []
    for _ in range(int(round(T / dt))):
        pos, vel = lawlib.step(pos, vel, sp, dt)
        t += dt
        for i in range(len(pos)):
            for j in range(i + 1, len(pos)):
                d = math.dist(pos[i], pos[j])
                if d < ms:
                    ms, tms = d, t
    print(f"{name}: min pairwise sep {ms:.2f} at t={tms:.2f}; final pos {[[round(x,2) for x in p] for p in pos]}")
    return ms

# C1: 4 particles, mixed (A,B,C,A), square side 4.5 at rest-ish with tangential swirl 0.3
def square(cx, cy, side):
    h = side / 2
    return [[cx - h, cy - h], [cx + h, cy - h], [cx + h, cy + h], [cx - h, cy + h]]

def swirl(pos, cx, cy, s):
    return [[-s * (p[1] - cy), s * (p[0] - cx)] for p in pos]

pos4 = square(5.0, 5.0, 4.5)
run("C1 4-mixed square 4.5 swirl 0.3 T10", pos4, swirl(pos4, 5, 5, 0.3), ["A", "B", "C", "A"], 10.0)

# C2: 8 particles, all species, two rows of four, spacing 3.0 (rows 4 apart), small swirl
pos8 = [[2.5 + 2.0 * k, 3.5] for k in range(4)] + [[2.5 + 2.0 * k, 6.5] for k in range(4)]
sp8 = ["A", "B", "C", "A", "B", "C", "A", "B"]
run("C2 8-mixed rows, spacing 2.0 rest T10", pos8, [[0, 0]] * 8, sp8, 10.0)

# C3: 8 particles on a ring radius 3.5 about centre, mixed, tangential speed 0.3
ring = [[5 + 3.5 * math.cos(2 * math.pi * k / 8), 5 + 3.5 * math.sin(2 * math.pi * k / 8)] for k in range(8)]
sp_ring = ["A", "B", "C", "A", "B", "C", "A", "B"]
vring = [[-0.3 * math.sin(2 * math.pi * k / 8), 0.3 * math.cos(2 * math.pi * k / 8)] for k in range(8)]
run("C3 8-mixed ring R3.5 v0.3 T10", ring, vring, sp_ring, 10.0)
