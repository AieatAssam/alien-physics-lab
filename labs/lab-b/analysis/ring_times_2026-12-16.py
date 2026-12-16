"""Flat-law prediction for the ring setup: first time min pair sep < 2.5 and time of minimum. Usage: python3 -I ring_times_2026-12-16.py <dir> <speed>"""
import sys, math
sys.path.insert(0, sys.argv[1])
import lawlib as lw
speed = float(sys.argv[2])
ring = [(1.5, 1.5), (5.0, 1.5), (8.5, 1.5), (8.5, 5.0), (8.5, 8.5), (5.0, 8.5), (1.5, 8.5), (1.5, 5.0)]
species = ["A", "B", "C", "A", "B", "C", "A", "B"]
vels = []
for (x, y) in ring:
    dx, dy = x - 5.0, y - 5.0
    r = math.hypot(dx, dy)
    vels.append([-dy / r * speed, dx / r * speed])
times = [i * 0.1 for i in range(1, 301)]
pred = lw.simulate([list(p) for p in ring], vels, species, times, "flat", 0.01)
first = None; tmin = (9e9, None)
for t, p in zip(times, pred):
    m = min(math.dist(p[a], p[b]) for a in range(8) for b in range(a + 1, 8))
    if first is None and m < 2.5: first = t
    if m < tmin[0]: tmin = (m, t)
print("speed %.2f first sep<2.5 at t=%s ; min %.3f at t=%.1f" % (speed, first, tmin[0], tmin[1]))
