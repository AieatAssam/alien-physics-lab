"""Pre-screen round-3 designs with the lab-a N-body pair-sum law (triple_additivity integrator).
For each candidate: initial pair separations, min pair separation under the law over the run,
and the time of the first law separation below 2.5. Pre-contact means min sep > 2.5 up to T.
Run: python3 -I design_round3_2026-12-21.py"""
import importlib.util, math, itertools
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", f"{ROOT}/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)

def screen(name, parts, T, dt):
    req = {"setup": {"particles": parts, "duration": T, "sample_dt": dt}}
    law = ta.run(req)
    n = len(parts)
    init = {(i, j): math.dist(parts[i]["pos"], parts[j]["pos"]) for i, j in itertools.combinations(range(n), 2)}
    minsep = min(math.dist(law[t][i], law[t][j]) for t in law for i, j in itertools.combinations(range(n), 2))
    first = None
    for t in sorted(law):
        if any(math.dist(law[t][i], law[t][j]) < 2.5 for i, j in itertools.combinations(range(n), 2)):
            first = t; break
    print(f"{name}: init seps {min(init.values()):.2f}-{max(init.values()):.2f}, "
          f"law min sep to T {T}: {minsep:.2f}, first <2.5 at t={first}")
    return law

P = lambda s, x, y, vx, vy: {"species": s, "pos": [x, y], "vel": [vx, vy]}
cand = {
 "grantA_triad_new": [P("A",1.5,1.5,0.25,0.25), P("B",6.5,2.0,-0.2,0.3), P("C",4.0,6.5,0.0,-0.25)],
 "grantB_triad_new": [P("B",2.0,6.0,0.3,-0.1), P("C",7.0,6.5,-0.2,-0.2), P("A",4.5,2.0,0.0,0.3)],
 "quad_sq5": [P("A",1.0,1.0,0.2,0.0), P("B",6.0,1.0,0.0,0.2), P("C",6.0,6.0,-0.2,0.0), P("B",1.0,6.0,0.0,-0.2)],
 "quad_mixed": [P("A",1.5,1.2,0.2,0.2), P("B",6.8,1.5,-0.2,0.2), P("C",6.5,7.0,-0.2,-0.2), P("A",2.0,6.8,0.2,-0.2)],
 "AC_close3": [P("A",3.0,5.0,0.0,0.3), P("C",6.0,5.0,0.0,-0.3)],
}
for k, parts in cand.items():
    T = 3.5 if "quad" not in k and "grant" in k else (3.5 if "quad" in k else 3.0)
    screen(k, parts, T, 0.01)
