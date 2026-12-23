# Pre-registered flat-law predictions for the round-1 (2026-12-23) species-resolved core runs.
# Run: python3 -I <this> <repo_root>
import sys, math
root = sys.argv[1]
sys.path.insert(0, root + "/labs/lab-b/analysis")
import lawlib as lw

cases = {
    "001 A-A head-on rest sep1.5 T3": ([[4.25, 5.0], [5.75, 5.0]], ["A", "A"], 3.0),
    "002 B-B head-on rest sep1.5 T3": ([[4.25, 5.0], [5.75, 5.0]], ["B", "B"], 3.0),
    "003 C-C head-on rest sep1.5 T3": ([[4.25, 5.0], [5.75, 5.0]], ["C", "C"], 3.0),
    "004 A-C at rest sep1.5 T3":      ([[4.25, 5.0], [5.75, 5.0]], ["A", "C"], 3.0),
    "005 A-B head-on rest sep2.5 T3": ([[3.75, 5.0], [6.25, 5.0]], ["A", "B"], 3.0),
}
for name, (pos0, sp, T) in cases.items():
    times = [round(i * 0.01, 4) for i in range(0, int(round(T / 0.01)) + 1)]
    vel0 = [[0.0, 0.0], [0.0, 0.0]]
    out = lw.simulate(pos0, vel0, sp, times)
    seps = [math.dist(f[0], f[1]) for f in out]
    k = seps.index(min(seps))
    print(name)
    for t in (0.5, 1.0, 1.5, 2.0, 3.0):
        i = int(round(t / 0.01))
        print("  t=%.2f pred_sep=%.3f" % (t, seps[i]))
    print("  min_sep %.3f at t=%.2f" % (seps[k], times[k]))
