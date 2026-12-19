"""Screen separate tail-test designs (2 particles, T 30) for discrimination between tail laws:
flat (p=0), flat x0.7 (s=0.7), power p=1.5. Reports law-vs-law RMSE/L and separation span.
Run: python3 -I screen_tail_designs_2026-12-19.py"""
import importlib.util, math
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", f"{ROOT}/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
BASE = ta.K
def mk(mult=1.0, p=0.0):
    def K(r):
        return BASE(r) if r <= 9.0 else 11.624 * mult * (9.0 / r) ** p
    return K
LAWS = {"flat": mk(), "s0.7": mk(mult=0.7), "p1.5": mk(p=1.5)}

def traj(req, K):
    ta.K = K
    law = ta.run(req)
    ta.K = BASE
    return law

def diff(la, lb, n=2, w=30):
    s = c = 0.0
    for t in la:
        if t > w + 1e-9 or t not in lb: continue
        for i in range(n):
            s += (la[t][i][0]-lb[t][i][0])**2 + (la[t][i][1]-lb[t][i][1])**2; c += 2
    return math.sqrt(s/c)/10.0 if c else float("nan")

def design(sp, p1, v1, p2, v2, T=30.0, dt=0.05):
    return {"setup": {"particles": [
        {"species": sp[0], "pos": p1, "vel": v1},
        {"species": sp[1], "pos": p2, "vel": v2}], "duration": T, "sample_dt": dt}}

CANDS = {}
# A-C and B-C at rest, various starts with separation > 10 at t=0
for sp in [("A","C"), ("B","C")]:
    for p1, p2 in [((0.5,0.5),(9.5,9.5)), ((0.5,5.0),(9.8,5.0)), ((0.5,1.0),(9.5,9.0)),
                   ((1.0,0.5),(9.6,8.5)), ((0.5,0.5),(9.0,9.8)), ((2.0,2.0),(9.8,9.8))]:
        CANDS[f"{sp[0]}{sp[1]} rest {p1}-{p2}"] = design(sp, list(p1), [0,0], list(p2), [0,0])
    # C launched outward, A at rest
    for vC in [(0.3,0.0),(0.0,0.3),(-0.3,0.0)]:
        p1, p2 = (0.6,1.5), (9.6,7.0)
        CANDS[f"{sp[0]}{sp[1]} C v{vC}"] = design(sp, list(p1), [0,0], list(p2), list(vC))

rows = []
for name, req in CANDS.items():
    trajs = {k: traj(req, K) for k, K in LAWS.items()}
    sepsT = [math.dist(trajs["flat"][t][0], trajs["flat"][t][1]) for t in trajs["flat"]]
    span = (min(sepsT), max(sepsT))
    # separation of law after t>10 for scoring relevance
    d_fs = diff(trajs["flat"], trajs["s0.7"])
    d_fp = diff(trajs["flat"], trajs["p1.5"])
    d_sp = diff(trajs["s0.7"], trajs["p1.5"])
    rows.append((min(d_fs, d_fp) and d_sp, name, span, d_fs, d_fp, d_sp))
for score, name, span, d_fs, d_fp, d_sp in sorted(rows, reverse=True):
    print(f"{name:40s} sep {span[0]:.2f}-{span[1]:.2f}  flat-s0.7 {d_fs:.4f}  flat-p1.5 {d_fp:.4f}  s0.7-p1.5 {d_sp:.4f}")
