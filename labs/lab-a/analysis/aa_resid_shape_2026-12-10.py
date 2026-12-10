"""Shape of the A-A circular residual: separation and relative angle, measured vs law (lab-a).
Run: python3 -I aa_resid_shape_2026-12-10.py <rid> ...
"""
import sys, math, json, os
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis")
import importlib.util
spec = importlib.util.spec_from_file_location("sg", "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis/score_generic_2026-12-10.py")
sg = importlib.util.module_from_spec(spec); spec.loader.exec_module(sg)
ROOT = sg.ROOT
for rid in sys.argv[1:]:
    d, r, lab, n = rid.split("/")
    req = json.load(open(os.path.join(ROOT, f"requests/{d}/{r}/{lab}/{n}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/{d}/{r}/{lab}/{n}.json")))
    law = sg.simulate(req, False)
    meas = {round(s["t"], 9): [p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]}
    def sep(p): return math.dist(p[0], p[1])
    def ang(p): return math.atan2(p[1][1]-p[0][1], p[1][0]-p[0][0])
    print(rid)
    for T in [0, 5, 10, 15, 20, 25, 30]:
        t = round(float(T), 9)
        if t not in meas or t not in law: continue
        dang = math.atan2(math.sin(ang(meas[t])-ang(law[t])), math.cos(ang(meas[t])-ang(law[t])))
        print(f"  t={T:5.1f} sep_meas={sep(meas[t]):.3f} sep_law={sep(law[t]):.3f} dsep={sep(meas[t])-sep(law[t]):+.3f} dangle={dang:+.3f} rad")
    ms = [sep(meas[t]) for t in meas]; ls = [sep(law[t]) for t in law if t in meas]
    print(f"  meas sep range {min(ms):.2f}-{max(ms):.2f}; law sep range {min(ls):.2f}-{max(ls):.2f}")
