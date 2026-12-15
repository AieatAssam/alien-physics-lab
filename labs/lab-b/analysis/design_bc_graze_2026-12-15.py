"""Design B-C (and A-C) graze runs that separate core exponents p in {0.40,0.45,0.50,0.60} and flat.
Usage: python3 -I design_bc_graze_2026-12-15.py <analysis_dir>
Prints, per geometry: min separation of the law (p=0.45), and RMSE/L between each pair of p-curves.
"""
import math, sys
adir = sys.argv[1]
sys.path.insert(0, adir)
import lawlib as lw
base_K = lw.K
K25 = lw.K_NODES[0]
def make_K(p):
    def K(r, mode="flat"):
        if r < 2.5:
            return K25 * (r / 2.5) ** p
        return base_K(r, "flat")
    return K
T, dt = 3.0, 0.01
times = [round(i * dt, 4) for i in range(int(T / dt) + 1)]
def curves(pos0, vel0, sp):
    out = {}
    for p in (0.0, 0.40, 0.45, 0.50, 0.60):
        lw.K = make_K(p) if p > 0 else base_K
        out[p] = lw.simulate(pos0, vel0, sp, times, "flat", 0.002)
    lw.K = base_K
    return out
def rms(a, b):
    se, n = 0.0, 0
    for pa, pb in zip(a, b):
        for i in range(len(pa)):
            se += (pa[i][0] - pb[i][0]) ** 2 + (pa[i][1] - pb[i][1]) ** 2
            n += 2
    return math.sqrt(se / n) / 10.0
def minsep(frames):
    return min(math.dist(f[0], f[1]) for f in frames)
rows = []
for pair in (("A", "B"), ("A", "A"), ("B", "B"), ("C", "C")):  # attractive pairs only (q_i q_j > 0)
    for off in (1.5, 2.0):
        for spd in (0.8, 1.0):
            pos0 = [[2.0, 5.0], [5.0, 5.0 + off]]
            vel0 = [[spd, 0.0], [-spd, 0.0]]
            sp = list(pair)
            c = curves(pos0, vel0, sp)
            ms = minsep(c[0.45])
            d = {k: rms(c[k], c[0.45]) for k in c}
            score = rms(c[0.40], c[0.50])  # how well p=0.40 and p=0.50 separate
            rows.append((pair, off, spd, ms, d, score))
rows.sort(key=lambda r: -r[5])
for pair, off, spd, ms, d, sc in rows:
    print("%s%s off %.1f v %.1f minsep %.2f | vs p0.45: flat %.4f p0.40 %.4f p0.50 %.4f p0.60 %.4f | rms(p0.40,p0.50) %.4f" % (
        pair[0], pair[1], off, spd, ms, d[0.0], d[0.40], d[0.50], d[0.60], sc))
