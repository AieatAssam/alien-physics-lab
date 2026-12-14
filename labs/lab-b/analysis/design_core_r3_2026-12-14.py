"""Design scan for a third A-B graze to separate core exponents p=0.40 / 0.45 / 0.50.
Geometry: A at (2,5) v(s,0); B at (5,5+o) v(-s,0); T=3; scores use lawlib with K(r)=K25 (r/2.5)^p below 2.5.
Usage: python3 -I design_core_r3_2026-12-14.py <analysis_dir>
"""
import math, sys
sys.path.insert(0, sys.argv[1])
import lawlib as lw
base_K = lw.K
K25 = lw.K_NODES[0]
def make_K(p):
    def K(r, mode="flat"):
        if r < 2.5:
            return K25 * (r / 2.5) ** p
        return base_K(r, "flat")
    return K
times = [round(0.01 * i, 6) for i in range(301)]
rows = []
for o in (2.0, 2.5, 3.0, 3.5):
    for s in (0.6, 0.8, 1.0):
        pos0 = [[2.0, 5.0], [5.0, 5.0 + o]]
        vel0 = [[s, 0.0], [-s, 0.0]]
        sp = ["A", "B"]
        preds = {}
        for p in (0.40, 0.45, 0.50):
            lw.K = make_K(p)
            preds[p] = lw.simulate(pos0, vel0, sp, times, "flat", 0.002)
        minsep = min(math.dist(q[0], q[1]) for q in preds[0.45])
        # separation between p-curves: RMS of relative positions, over all samples
        def d(a, b):
            se = 0.0
            for x, y in zip(preds[a], preds[b]):
                for i in range(2):
                    se += (x[i][0] - y[i][0]) ** 2 + (x[i][1] - y[i][1]) ** 2
            return math.sqrt(se / (len(times) * 4)) / 10.0
        rows.append((o, s, minsep, d(0.40, 0.50), d(0.40, 0.45), d(0.45, 0.50)))
print("offset speed minsep(p.45)  RMS(p.40-p.50)/L  RMS(p.40-p.45)/L  RMS(p.45-p.50)/L")
for r in sorted(rows, key=lambda x: -x[3]):
    print("%5.1f %5.2f %8.3f %12.4f %12.4f %12.4f" % r)
