# Pre-registered predictions for round 3 core runs (flat pair law, lawlib.py). Run: python3 -I <this> <repo_root>
import sys, math
root = sys.argv[1]
sys.path.insert(0, root + "/labs/lab-b/analysis")
import lawlib as lw
cases = {
    "002 head-on A-B from rest, sep 2.0, T2": ([[4.0, 5.0], [6.0, 5.0]], ["A", "B"], 2.0),
}
for name, (pos0, sp, T) in cases.items():
    times = [round(i * 0.01, 4) for i in range(0, int(round(T / 0.01)) + 1)]
    vel0 = [[0.0, 0.0], [0.0, 0.0]]
    out = lw.simulate(pos0, vel0, sp, times)
    seps = [math.dist(f[0], f[1]) for f in out]
    k = seps.index(min(seps))
    print(name)
    for t in (0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0):
        i = int(round(t / 0.01))
        print("  t=%.2f pred_sep=%.3f" % (t, seps[i]))
    print("  min_sep %.3f at t=%.2f" % (seps[k], times[k]))
