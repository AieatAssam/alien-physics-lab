"""Scan spinning mixed-square candidates for the 2026-12-24 grant; frozen flat law (lawlib)."""
import math, sys
sys.path.insert(0, sys.argv[1] + "/labs/lab-b/analysis")
import lawlib

SP = ["A", "B", "C", "A"]
def square(side, omega, cx=5.0, cy=5.0):
    r = side / math.sqrt(2)
    angs = [math.radians(a) for a in (225, 315, 45, 135)]
    pos, vel = [], []
    for a in angs:
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        pos.append([x, y])
        vel.append([-omega * (y - cy), omega * (x - cx)])
    return pos, vel

def minsep(traj):
    m = 1e9
    for p in traj:
        for i in range(len(p)):
            for j in range(i + 1, len(p)):
                m = min(m, math.dist(p[i], p[j]))
    return m

times = [round(0.25 * k, 2) for k in range(1, 41)]  # to t=10
for side in (3.5, 4.0, 4.5):
    for omega in (0.04, 0.06, 0.08, 0.10, 0.12):
        pos, vel = square(side, omega)
        traj = lawlib.simulate(pos, vel, SP, times)
        ms = minsep(traj)
        tmin = min(range(len(times)), key=lambda k: min(math.dist(traj[k][i], traj[k][j]) for i in range(4) for j in range(i+1,4)))
        print(f"side {side} omega {omega} v_tan {omega*side/math.sqrt(2):.3f} min_sep_to_T10 {ms:.3f} at t {times[tmin]}")
