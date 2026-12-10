"""Screen moving B-B pair designs (lab-a) with the P-0046 law (full K table, walls). Run: python3 -I design_bb_moving_2026-12-10.py"""
import importlib.util, math, json
spec = importlib.util.spec_from_file_location("sg", "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis/score_generic_2026-12-10.py")
sg = importlib.util.module_from_spec(spec); spec.loader.exec_module(sg)
def req(name, p0, v0, p1, v1, dur):
    return {"request_id": name, "setup": {"particles": [{"species": "B", "pos": p0, "vel": v0}, {"species": "B", "pos": p1, "vel": v1}], "duration": dur, "sample_dt": 0.05}}
C = {
 "fast_tan_r8": req("fast_tan_r8", [1.0, 5.0], [0.0, 0.55], [9.0, 5.0], [0.0, -0.55], 30.0),
 "slow_tan_r8": req("slow_tan_r8", [1.0, 5.0], [0.0, 0.20], [9.0, 5.0], [0.0, -0.20], 30.0),
 "comove_r8": req("comove_r8", [1.0, 5.0], [0.4, 0.0], [9.0, 5.0], [0.4, 0.0], 30.0),
 "headon_r8": req("headon_r8", [1.0, 5.0], [0.25, 0.0], [9.0, 5.0], [-0.25, 0.0], 10.0),
 "ecc_hi_r7": req("ecc_hi_r7", [1.5, 5.0], [0.03, 0.50], [8.5, 5.0], [-0.03, -0.50], 30.0),
}
for k, r in C.items():
    law = sg.simulate(r, False)
    seps = [math.dist(p[0], p[1]) for p in law.values()]
    xs = [p[i][0] for p in law.values() for i in range(2)]
    ys = [p[i][1] for p in law.values() for i in range(2)]
    print(f"{k:12s} dur={r['setup']['duration']:4.0f} sep {min(seps):.2f}-{max(seps):.2f}  x[{min(xs):.2f},{max(xs):.2f}] y[{min(ys):.2f},{max(ys):.2f}]")
