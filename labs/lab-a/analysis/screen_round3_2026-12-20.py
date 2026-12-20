"""Screen two designs for lab-a round 3, 2026-12-20, before filing.
(1) A-A at rest, diagonal sep 12.73, T 15: flat vs p1.5 tail (grant design, re-screened).
(2) Lab-b Icarus crowd (grants/2026-12-20/proposals/lab-b.json): 8 mixed moving particles, T 12.
Reports min pair separation over the run and law-vs-law RMSE/L (flat vs p1.5).
Integrator read-only from labs/lab-a/analysis/triple_additivity_2026-12-13.py.
Run: python3 -I screen_round3_2026-12-20.py"""
import importlib.util, json, math
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", f"{ROOT}/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
K_BASE = ta.K
def make_K(p=0.0):
    def K(r):
        if r <= 9.0: return K_BASE(r)
        return 11.624 * (9.0 / r) ** p
    return K
def run_with(K, req):
    ta.K = K
    try: return ta.run(req)
    finally: ta.K = K_BASE
def min_sep(law, n):
    m = 1e9
    for t, pos in law.items():
        for i in range(n):
            for j in range(i + 1, n):
                m = min(m, math.dist(pos[i], pos[j]))
    return m
def rmse(a, b, n):
    s = c = 0.0
    for t in a:
        if t not in b: continue
        for i in range(n):
            s += (a[t][i][0]-b[t][i][0])**2 + (a[t][i][1]-b[t][i][1])**2; c += 2
    return math.sqrt(s / c) / ta.L
def inbox(law):
    return all(0 <= x <= ta.L and 0 <= y <= ta.L for pos in law.values() for x, y in pos)

# (1) A-A at rest, diagonal 12.73
aa = {"setup": {"particles": [{"species": "A", "pos": [0.5, 0.5], "vel": [0.0, 0.0]},
                              {"species": "A", "pos": [9.5, 9.5], "vel": [0.0, 0.0]}],
                "duration": 15.0, "sample_dt": 0.05}}
flat, p15 = run_with(make_K(0.0), aa), run_with(make_K(1.5), aa)
print("AA rest 12.73 T15: min sep flat %.3f p1.5 %.3f inbox %s" % (min_sep(flat, 2), min_sep(p15, 2), inbox(p15)))
print("  law-vs-law flat vs p1.5 RMSE/L = %.4f" % rmse(flat, p15, 2))

# (2) Icarus crowd
ic = json.load(open(f"{ROOT}/grants/2026-12-20/proposals/lab-b.json"))
req = {"setup": ic["setup"]}
flat, p15 = run_with(make_K(0.0), req), run_with(make_K(1.5), req)
print("Icarus crowd T12: min pair sep flat %.3f p1.5 %.3f inbox %s" % (min_sep(flat, 8), min_sep(p15, 8), inbox(p15)))
# first time the minimum pair separation drops below 1.0 and 0.5
for thr in (1.0, 0.5):
    first = next((t for t in sorted(p15) if any(math.dist(p15[t][i], p15[t][j]) < thr for i in range(8) for j in range(i+1, 8))), None)
    print("  first t with some pair sep < %.1f: %s" % (thr, first))
print("  law-vs-law flat vs p1.5 RMSE/L = %.4f" % rmse(flat, p15, 8))
