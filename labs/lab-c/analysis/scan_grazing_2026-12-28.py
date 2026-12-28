"""Scan speed and impact offset for attractive A-B grazing passes (law C). Usage: python3 -I scan_grazing_2026-12-28.py <repo_root>"""
import math, os, sys
root = sys.argv[1]
src = open(os.path.join(root, "labs/lab-c/analysis/nbody_pairlaw_stdlib.py")).read().replace("\nmain()\n", "\n")
ns = {}; exec(compile(src, "nb", "exec"), ns)
K0 = ns["K"]; ns["K"] = lambda r: min(1.0, 0.39 + 0.30 * r) * K0(r)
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
for v in (0.3, 0.5, 0.7, 0.9):
    for b in (0.6, 0.8, 1.0, 1.2):
        parts = [{"species":"A","pos":[4.0,5.0],"vel":[v,0.0]},{"species":"B","pos":[6.0,5.0+b],"vel":[-v,0.0]}]
        best, touch = run(parts, 3.0)
        print(f"v={v} b={b} min_sep={best[0]:.3f} at t={best[1]:.2f} touch={touch}")
