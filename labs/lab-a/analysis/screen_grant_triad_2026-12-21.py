"""Screen candidate grant triads (A,B,C moving) with the N-body pair-sum integrator (lab-a, 2026-12-21).
Reports min pair separation over T = 10 for each candidate. Run: python3 -I screen_grant_triad_2026-12-21.py"""
import importlib.util, math, json, sys
ta_path = "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis/triple_additivity_2026-12-13.py"
spec = importlib.util.spec_from_file_location("ta", ta_path); ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)

cands = {
 "c1": [("A",(2.0,2.0),(0.4,0.1)),("B",(6.0,3.0),(-0.2,0.3)),("C",(4.0,7.0),(0.1,-0.3))],
 "c2": [("A",(2.0,2.5),(0.0,0.3)),("B",(7.0,2.5),(0.0,-0.3)),("C",(4.5,7.5),(0.3,0.0))],
 "c3": [("A",(1.5,1.5),(0.3,0.3)),("B",(8.0,2.0),(-0.3,0.2)),("C",(5.0,8.0),(0.0,-0.4))],
 "c4": [("A",(3.0,3.0),(0.5,0.0)),("B",(7.5,4.0),(0.0,0.4)),("C",(3.0,7.5),(-0.2,-0.2))],
}
def mins(parts, T=10.0, dt=0.05):
    req = {"setup": {"particles": [{"species":s,"pos":list(p),"vel":list(v)} for s,p,v in parts], "duration": T, "sample_dt": dt}}
    out = ta.run(req)
    m = 1e9
    for t, P in out.items():
        for i in range(len(P)):
            for j in range(i+1, len(P)):
                m = min(m, math.dist(P[i], P[j]))
    return m
for k, parts in cands.items():
    print(k, round(mins(parts), 3))
