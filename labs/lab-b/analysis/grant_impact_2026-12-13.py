# lab-b grant design 2026-12-13: AB impact pair through r 1-2.5 band.
# Usage: python3 -I grant_impact_2026-12-13.py <dir_with_lawlib>
import sys, math
sys.path.insert(0, sys.argv[1])
import lawlib

pos0 = [[2.0, 5.0], [5.0, 5.6]]
vel0 = [[1.0, 0.0], [-1.0, 0.0]]
sp = ["A", "B"]
times = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0]

base_K = lawlib.K
def variant(name):
    if name == "flat":
        return base_K
    if name == "sqrt":
        return lambda r, mode="flat": base_K(r, "sqrt")
    if name == "strong1.5":
        return lambda r, mode="flat": base_K(r, mode) * (1.5 if r < 2.5 else 1.0)

res = {}
for name in ["flat", "sqrt", "strong1.5"]:
    lawlib.K = variant(name)
    pred = lawlib.simulate(pos0, vel0, sp, times, "flat")
    res[name] = pred
    print(name)
    for t, p in zip(times, pred):
        d = math.dist(p[0], p[1])
        print(f"  t={t:.1f} A=({p[0][0]:.3f},{p[0][1]:.3f}) B=({p[1][0]:.3f},{p[1][1]:.3f}) sep={d:.3f}")

# discrimination: RMSE/L between variants, pairwise
def rmse(a, b):
    se = n = 0
    for pa, pb in zip(a, b):
        for i in range(2):
            se += (pa[i][0]-pb[i][0])**2 + (pa[i][1]-pb[i][1])**2
            n += 2
    return math.sqrt(se/n)/lawlib.L
print("rmse/L flat vs sqrt  ", round(rmse(res["flat"], res["sqrt"]), 4))
print("rmse/L flat vs strong", round(rmse(res["flat"], res["strong1.5"]), 4))
