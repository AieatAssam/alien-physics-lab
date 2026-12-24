"""First-approach times and frozen predictions for the 2026-12-24 grant candidate (flat law, lawlib)."""
import math, sys, json
sys.path.insert(0, sys.argv[1] + "/labs/lab-b/analysis")
import lawlib

SP = ["A", "B", "C", "A"]
SIDE, OMEGA = 3.5, 0.04
r = SIDE / math.sqrt(2)
pos, vel = [], []
for a in (225, 315, 45, 135):
    t = math.radians(a)
    x, y = 5.0 + r * math.cos(t), 5.0 + r * math.sin(t)
    pos.append([round(x, 4), round(y, 4)])
    vel.append([round(-OMEGA * (y - 5.0), 4), round(OMEGA * (x - 5.0), 4)])
print("pos", pos)
print("vel", vel)
times = [round(0.01 * k, 2) for k in range(1, 1001)]  # to t=10
traj = lawlib.simulate(pos, vel, SP, times)
firsts = {2.5: None, 1.0: None}
ms_all = []
for k, p in enumerate(traj):
    ms = min(math.dist(p[i], p[j]) for i in range(4) for j in range(i + 1, 4))
    ms_all.append(ms)
    for thr in firsts:
        if firsts[thr] is None and ms < thr:
            firsts[thr] = times[k]
print("first_sub_2.5 t", firsts[2.5], "first_sub_1 t", firsts[1.0])
print("min_sep over T10", round(min(ms_all), 3), "at t", times[ms_all.index(min(ms_all))])
for tt in (1.0, 2.0, 3.0, 5.0, 10.0):
    k = int(round(tt / 0.01)) - 1
    print("t", tt, "pred", [[round(c, 3) for c in q] for q in traj[k]])
