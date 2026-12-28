"""Design round-2 (2026-12-28) H-contact vs H-close discriminators with law C (read-only integrator).
Prints min separation, its time, and whether the pair touches (<0.2) for candidate setups.
Usage: python3 -I design_2026-12-28_r2.py <repo_root>"""
import math, os, sys
root = sys.argv[1]
src = open(os.path.join(root, "labs/lab-c/analysis/nbody_pairlaw_stdlib.py")).read().replace("\nmain()\n", "\n")
ns = {}; exec(compile(src, "nb", "exec"), ns)
K0 = ns["K"]
ns["K"] = lambda r: min(1.0, 0.39 + 0.30 * r) * K0(r)
def run(parts, T, h=0.002):
    sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]; vel = [list(map(float, p["vel"])) for p in parts]
    t = 0.0; best = (1e9, 0); touch = None
    while t < T - 1e-12:
        hh = min(h, T - t); pos, vel = ns["step"](pos, vel, hh, sp); t += hh
        d = math.dist(pos[0], pos[1])
        if d < best[0]: best = (d, t)
        if touch is None and d < 0.2: touch = t
    return best, touch
cands = {
 "nearmiss_b0.8": [{"species":"A","pos":[4.0,5.0],"vel":[0.1,0.0]},{"species":"B","pos":[6.0,5.8],"vel":[-0.1,0.0]}],
 "nearmiss_b1.0": [{"species":"A","pos":[4.0,5.0],"vel":[0.1,0.0]},{"species":"B","pos":[6.0,6.0],"vel":[-0.1,0.0]}],
 "nearmiss_b1.2": [{"species":"A","pos":[4.0,5.0],"vel":[0.1,0.0]},{"species":"B","pos":[6.0,6.2],"vel":[-0.1,0.0]}],
 "AA_rest_1.5":   [{"species":"A","pos":[4.0,5.0],"vel":[0,0]},{"species":"A","pos":[5.5,5.0],"vel":[0,0]}],
 "BB_rest_2.0":   [{"species":"B","pos":[4.0,5.0],"vel":[0,0]},{"species":"B","pos":[6.0,5.0],"vel":[0,0]}],
 "AB_rest_2.5":   [{"species":"A","pos":[4.0,5.0],"vel":[0,0]},{"species":"B","pos":[6.5,5.0],"vel":[0,0]}],
}
for name, parts in cands.items():
    best, touch = run(parts, 4.0)
    print(f"{name:16s} min_sep={best[0]:.3f} at t={best[1]:.2f}  first_touch(<0.2)={touch}")
