"""Scan A-B pairs starting at sep 1.2 that recede or orbit (law C), to find no-contact close-range cases.
Usage: python3 -I scan_recede_2026-12-28.py <repo_root>"""
import math, os, sys
root = sys.argv[1]
src = open(os.path.join(root, "labs/lab-c/analysis/nbody_pairlaw_stdlib.py")).read().replace("\nmain()\n", "\n")
ns = {}; exec(compile(src, "nb", "exec"), ns)
K0 = ns["K"]; ns["K"] = lambda r: min(1.0, 0.39 + 0.30 * r) * K0(r)
def run(parts, T, h=0.002):
    sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]; vel = [list(map(float, p["vel"])) for p in parts]
    t = 0.0; best = (1e9, 0); touch = None; maxsep = 0; sep_t = []
    while t < T - 1e-12:
        hh = min(h, T - t); pos, vel = ns["step"](pos, vel, hh, sp); t += hh
        d = math.dist(pos[0], pos[1])
        if d < best[0]: best = (d, t)
        maxsep = max(maxsep, d)
        if touch is None and d < 0.2: touch = t
    return best, touch, maxsep
# receding: A at left moving left, B at right moving right (sep 1.2 at t0)
for u in (0.1, 0.3, 0.5, 0.7):
    parts = [{"species":"A","pos":[4.4,5.0],"vel":[-u,0.0]},{"species":"B","pos":[5.6,5.0],"vel":[u,0.0]}]
    best, touch, maxsep = run(parts, 3.0)
    print(f"AB recede u={u}: min_sep={best[0]:.3f}@{best[1]:.2f} touch={touch} max_sep={maxsep:.2f}")
# tangential (orbit-like): A and B with opposite tangential velocity at sep 1.2
for w in (0.2, 0.4, 0.6, 0.8):
    parts = [{"species":"A","pos":[4.4,5.0],"vel":[0.0,-w]},{"species":"B","pos":[5.6,5.0],"vel":[0.0,w]}]
    best, touch, maxsep = run(parts, 3.0)
    print(f"AB tangential w={w}: min_sep={best[0]:.3f}@{best[1]:.2f} touch={touch} max_sep={maxsep:.2f}")
