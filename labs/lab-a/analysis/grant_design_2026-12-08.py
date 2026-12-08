"""Screen candidate grant setups (3 attractive particles, T=30) with the P-0044 integrator.
Purpose: pick a setup whose predicted pair separations stay bounded and well above contact,
so a 30-unit run tests long-time drift rather than a collision. No pass/fail rule; screening only.
Run: python3 -I out/labs/lab-a/analysis/grant_design_2026-12-08.py
"""
import importlib.util, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p44", os.path.join(ROOT, "papers/P-0044/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def traj(species, pos, vel, dur=30.0, dt=0.05):
    p = [list(x) for x in pos]; v = [list(x) for x in vel]
    t = 0.0; seps = []; minsep = 1e9; maxsep = 0.0; n = int(round(dur/dt))
    for i in range(n):
        p, v = m._step(p, v, species, dt)
        for a in range(len(p)):
            for b in range(a+1, len(p)):
                d = math.dist(p[a], p[b]); minsep = min(minsep, d); maxsep = max(maxsep, d)
    return minsep, maxsep, p

cands = {
 "ABB_tri_spin": (["A","B","B"], [[3.0,3.0],[7.0,3.0],[5.0,6.46]], [[0.0,0.3],[0.0,0.3],[-0.3,0.0]]),
 "ABB_line_drift": (["A","B","B"], [[2.0,4.0],[6.0,4.0],[4.0,7.46]], [[0.2,0.0],[0.2,0.0],[0.2,0.0]]),
 "AB_pair_orbit": (["A","B"], [[3.5,5.0],[6.5,5.0]], [[0.0,0.45],[0.0,-0.45]]),
}
for name,(sp,pos,vel) in cands.items():
    lo, hi, end = traj(sp,pos,vel)
    print(f"{name:16s} min_sep={lo:.2f} max_sep={hi:.2f} final={[[round(c,2) for c in q] for q in end]}")
