"""Pre-registration predictions for 2026-12-28/r2 (law C): first time sep<=1.5 (H-close entry) and first touch (<0.2) (H-contact onset = touch+0.3).
Usage: python3 -I predict_onsets_2026-12-28.py <repo_root>"""
import math, os, sys
root = sys.argv[1]
src = open(os.path.join(root, "labs/lab-c/analysis/nbody_pairlaw_stdlib.py")).read().replace("\nmain()\n", "\n")
ns = {}; exec(compile(src, "nb", "exec"), ns)
K0 = ns["K"]; ns["K"] = lambda r: min(1.0, 0.39 + 0.30 * r) * K0(r)
def run(parts, T, h=0.001):
    sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]; vel = [list(map(float, p["vel"])) for p in parts]
    t = 0.0; entry = None; touch = None
    while t < T - 1e-12:
        hh = min(h, T - t); pos, vel = ns["step"](pos, vel, hh, sp); t += hh
        d = math.dist(pos[0], pos[1])
        if entry is None and d <= 1.5 and t > 0: entry = t
        if touch is None and d < 0.2: touch = t
    return entry, touch
cands = {
 "r2/001 AB_rest_2.5": [{"species":"A","pos":[4.0,5.0],"vel":[0,0]},{"species":"B","pos":[6.5,5.0],"vel":[0,0]}],
 "r2/002 AA_rest_1.5": [{"species":"A","pos":[4.0,5.0],"vel":[0,0]},{"species":"A","pos":[5.5,5.0],"vel":[0,0]}],
 "r2/003 BB_rest_2.0": [{"species":"B","pos":[4.0,5.0],"vel":[0,0]},{"species":"B","pos":[6.0,5.0],"vel":[0,0]}],
}
for name, parts in cands.items():
    entry, touch = run(parts, 2.5)
    print(f"{name}: sep<=1.5 entry (H-close, t>0) = {entry}; first touch = {touch}; H-contact onset = touch+0.3 = {None if touch is None else round(touch+0.3,2)}")
