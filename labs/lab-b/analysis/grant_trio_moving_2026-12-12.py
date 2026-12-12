# Candidate grant: moving mixed trio (A, B, C), triangle side 6, tangential speed.
# Predicts with lab-b pair law (lawlib). Reports min pairwise separation over the run.
import math, sys
sys.path.insert(0, sys.argv[1])
import lawlib

def run(speed, T=10.0, dt=0.05, side=6.0):
    cx, cy = 5.0, 5.0
    R = side / math.sqrt(3)
    angles = [math.pi/2, math.pi/2 + 2*math.pi/3, math.pi/2 + 4*math.pi/3]
    pos = [[cx + R*math.cos(a), cy + R*math.sin(a)] for a in angles]
    vel = [[-speed*math.sin(a), speed*math.cos(a)] for a in angles]
    species = ["A", "B", "C"]
    t, minsep, pos_t = 0.0, 1e9, pos
    v_t = vel
    steps = int(round(T/dt))
    for k in range(steps):
        pos_t, v_t = lawlib.step(pos_t, v_t, species, dt)
        for i in range(3):
            for j in range(i+1, 3):
                r = math.dist(pos_t[i], pos_t[j])
                minsep = min(minsep, r)
    return pos, vel, minsep, pos_t

for s in [0.0, 0.2, 0.3, 0.5]:
    p0, v0, ms, end = run(s)
    print(f"speed {s}: min sep over T=10 = {ms:.3f}; start pos {[[round(c,3) for c in q] for q in p0]}")
