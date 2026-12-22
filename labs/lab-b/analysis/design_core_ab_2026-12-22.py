# Pre-registration prediction for the A-B core fall (2026-12-22 grant).
# Flat-law pair model from labs/lab-b/analysis/lawlib.py. Run with python3 -I.
import sys, math
sys.path.insert(0, sys.argv[1] + "/labs/lab-b/analysis")
import lawlib as lw
import inspect
print(inspect.signature(lw.simulate))
pos0 = [[4.25, 5.0], [5.75, 5.0]]
vel0 = [[0.0, 0.0], [0.0, 0.0]]
sp = ["A", "B"]
times = [i * 0.05 for i in range(0, 81)]  # 0..4
out = lw.simulate(pos0, vel0, sp, times)
for t, frame in zip(times, out):
    if int(round(t / 0.05)) % 8 == 0 or t > 0:
        d = math.dist(frame[0], frame[1])
        if abs(t - round(t)) < 1e-9 or int(round(t / 0.05)) % 10 == 0:
            print("t=%.2f sep=%.3f" % (t, d))
seps = [math.dist(f[0], f[1]) for f in out]
print("min_sep %.3f at t=%.2f" % (min(seps), times[seps.index(min(seps))]))
