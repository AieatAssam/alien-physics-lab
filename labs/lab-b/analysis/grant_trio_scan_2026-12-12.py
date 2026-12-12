# Scan side, speed, duration for the moving mixed trio; report min pairwise separation.
import math, sys
sys.path.insert(0, sys.argv[1])
import lawlib

def minsep(side, speed, T, dt=0.05):
    cx, cy = 5.0, 5.0
    R = side / math.sqrt(3)
    angles = [math.pi/2, math.pi/2 + 2*math.pi/3, math.pi/2 + 4*math.pi/3]
    pos = [[cx + R*math.cos(a), cy + R*math.sin(a)] for a in angles]
    vel = [[-speed*math.sin(a), speed*math.cos(a)] for a in angles]
    species = ["A", "B", "C"]
    ms = 1e9
    for _ in range(int(round(T/dt))):
        pos, vel = lawlib.step(pos, vel, species, dt)
        for i in range(3):
            for j in range(i+1, 3):
                ms = min(ms, math.dist(pos[i], pos[j]))
    return ms

for side in [6.0, 7.0, 8.0, 9.0]:
    row = []
    for speed in [0.2, 0.4]:
        for T in [4.0, 6.0, 10.0]:
            row.append(f"v{speed} T{T}:{minsep(side, speed, T):.2f}")
    print(f"side {side}: " + "  ".join(row))
