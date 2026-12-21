# Grant design (2026-12-21): C-C radial fall from rest, sep 5.0, T 3.0, flat-law prediction.
# Run with: python3 -I design_radial_cc_2026-12-21.py <repo_root>
import sys, math
sys.path.insert(0, sys.argv[1] + "/labs/lab-b/analysis")
import lawlib as lw
pos0 = [[2.5, 5.0], [7.5, 5.0]]
vel0 = [[0.0, 0.0], [0.0, 0.0]]
times = [i * 0.01 for i in range(0, 301)]
out = lw.simulate(pos0, vel0, ["C", "C"], times)
seps = [(t, math.dist(p[0], p[1])) for t, p in zip(times, out)]
for t, d in seps[::50]:
    print("t=%.2f sep=%.4f" % (t, d))
print("min sep over T3: %.4f" % min(d for _, d in seps))
