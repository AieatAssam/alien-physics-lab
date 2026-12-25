"""Pre-contact design check for 2026-12-25/r3 research runs. Predicts min separation under the
bounded law C (min(1,0.39+0.30r)*K) and U (unscaled) so each run tests the law before contact.
Usage: python3 -I design_2026-12-25_r3.py <repo_root>"""
import json, math, os, sys
root = sys.argv[1]
src = open(os.path.join(root, "labs/lab-c/analysis/nbody_pairlaw_stdlib.py")).read().replace("\nmain()\n", "\n")
ns = {}; exec(compile(src, "nb", "exec"), ns)
K0 = ns["K"]
VAR = {"U": lambda r: K0(r), "C": lambda r: min(1.0, 0.39 + 0.30 * r) * K0(r)}
def run(parts, T, dt=0.01, v="C", h=0.001):
    ns["K"] = VAR[v]
    sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]; vel = [list(map(float, p["vel"])) for p in parts]
    t = 0.0; mins = 9e9; tmin = 0
    n = int(round(T / dt))
    for i in range(1, n + 1):
        tg = i * dt
        while t < tg - 1e-12:
            hh = min(h, tg - t); pos, vel = ns["step"](pos, vel, hh, sp); t += hh
        d = math.dist(pos[0], pos[1])
        if d < mins: mins, tmin = d, tg
    ns["K"] = K0
    return round(mins, 3), round(tmin, 2)
cands = {
 "AA rest r1.5": [{"species":"A","pos":[4,5],"vel":[0,0]},{"species":"A","pos":[5.5,5],"vel":[0,0]}],
 "BB rest r1.5": [{"species":"B","pos":[4,5],"vel":[0,0]},{"species":"B","pos":[5.5,5],"vel":[0,0]}],
 "CC rest r1.5": [{"species":"C","pos":[4,5],"vel":[0,0]},{"species":"C","pos":[5.5,5],"vel":[0,0]}],
 "AA rest r2.0": [{"species":"A","pos":[4,5],"vel":[0,0]},{"species":"A","pos":[6,5],"vel":[0,0]}],
 "BB rest r2.0": [{"species":"B","pos":[4,5],"vel":[0,0]},{"species":"B","pos":[6,5],"vel":[0,0]}],
 "CC rest r2.0": [{"species":"C","pos":[4,5],"vel":[0,0]},{"species":"C","pos":[6,5],"vel":[0,0]}],
 "AB rest r2.0": [{"species":"A","pos":[4,5],"vel":[0,0]},{"species":"B","pos":[6,5],"vel":[0,0]}],
 "AB rest r2.5": [{"species":"A","pos":[4,5],"vel":[0,0]},{"species":"B","pos":[6.5,5],"vel":[0,0]}],
 "AB offaxis b1.2 sp0.3": [{"species":"A","pos":[4,5],"vel":[0.3,0]},{"species":"B","pos":[5.5,6.2],"vel":[-0.3,0]}],
 "AB offaxis b1.0 sp0.3 (r0 1.5)": [{"species":"A","pos":[4,5],"vel":[0.3,0]},{"species":"B","pos":[5.5,6.0],"vel":[-0.3,0]}],
 "AA head-on sp0.3 r1.5": [{"species":"A","pos":[4,5],"vel":[0.3,0]},{"species":"A","pos":[5.5,5],"vel":[-0.3,0]}],
 "CC head-on sp0.3 r1.5": [{"species":"C","pos":[4,5],"vel":[0.3,0]},{"species":"C","pos":[5.5,5],"vel":[-0.3,0]}],
 "BB head-on sp0.3 r1.5": [{"species":"B","pos":[4,5],"vel":[0.3,0]},{"species":"B","pos":[5.5,5],"vel":[-0.3,0]}],
 "AB head-on sp0.3 r2.5 (sep)": [{"species":"A","pos":[3.75,5],"vel":[0.3,0]},{"species":"B","pos":[6.25,5],"vel":[-0.3,0]}],
}
for name, parts in cands.items():
    print(f"{name:34s} T2 U {run(parts,2.0,v='U')}  C {run(parts,2.0,v='C')}   T1.5 C {run(parts,1.5)}", flush=True)
