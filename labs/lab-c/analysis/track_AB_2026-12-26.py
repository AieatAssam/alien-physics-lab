"""Model separation track (bounded law C) for planned A-B runs, to pre-register onset times.
Usage: python3 -I track_AB_2026-12-26.py <repo_root>"""
import math, os, sys
root = sys.argv[1]
src = open(os.path.join(root, "labs/lab-c/analysis/nbody_pairlaw_stdlib.py")).read().replace("\nmain()\n", "\n")
ns = {}; exec(compile(src, "nb", "exec"), ns)
K0 = ns["K"]
ns["K"] = lambda r: min(1.0, 0.39 + 0.30 * r) * K0(r)
def track(p0, v0, dur, h=0.001):
    sp = ["A", "B"]; pos = [list(p0[0]), list(p0[1])]; vel = [list(v0[0]), list(v0[1])]
    out = {}; t = 0.0
    for i in range(1, int(round(dur / 0.1)) + 1):
        tg = i * 0.1
        while t < tg - 1e-12:
            hh = min(h, tg - t); pos, vel = ns["step"](pos, vel, hh, sp); t += hh
        out[round(tg, 2)] = math.dist(pos[0], pos[1])
    return out
A = track([(4.25, 5.0), (5.75, 5.0)], [(0.1, 0.0), (-0.1, 0.0)], 2.0)
B = track([(4.0, 5.0), (6.0, 5.0)], [(0.1, 0.0), (-0.1, 0.0)], 2.0)
for t in [0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0]:
    print(f"t {t:.1f}  sep_007setup {A[t]:.3f}  sep_proposed_sep2 {B[t]:.3f}")
