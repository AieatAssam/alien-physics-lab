"""Scan equilateral A-C-C triangle designs under standing law C (pair-sum, no three-body term).
Reports min A-C and C-C separation to t=5 for several sides and speeds. Usage: python3 -I <this> <repo_root>"""
import math, os, sys
root = sys.argv[1]
src = open(os.path.join(root, "labs/lab-c/analysis/nbody_pairlaw_stdlib.py")).read().replace("\nmain()\n", "\n")
ns = {}; exec(compile(src, "nb", "exec"), ns)
K0 = ns["K"]; ns["K"] = lambda r: min(1.0, 0.39 + 0.30 * r) * K0(r)
step = ns["step"]
def design(side, speed, sp_pair=None):
    R = side / math.sqrt(3); c = (5.0, 5.0)
    angs = [math.pi/2, 7*math.pi/6, -math.pi/6]
    pos = [[c[0]+R*math.cos(a), c[1]+R*math.sin(a)] for a in angs]
    vel = []
    for p in pos:
        rx, ry = p[0]-c[0], p[1]-c[1]; d = math.hypot(rx, ry)
        vel.append([-ry/d*speed, rx/d*speed])
    return pos, vel
def run(side, speed, T=5.0, dt=0.001):
    pos, vel = design(side, speed); sp = ["A", "C", "C"]
    mac = 1e9; mcc = 1e9; mwall = 0.0; t = 0.0
    while t < T - 1e-12:
        pos, vel = step(pos, vel, dt, sp); t += dt
        mac = min(mac, math.dist(pos[0], pos[1]), math.dist(pos[0], pos[2]))
        mcc = min(mcc, math.dist(pos[1], pos[2]))
    return mac, mcc
for side in (2.5, 3.0, 3.5, 4.0):
    for speed in (0.0, 0.3):
        mac, mcc = run(side, speed)
        print(f"side {side} speed {speed}: min A-C {mac:.3f}  min C-C {mcc:.3f}")
