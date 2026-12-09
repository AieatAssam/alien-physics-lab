# Verdict on pre-registered H1-H3 for 2026-12-08/r3 runs 001-003 (contact replicas).
# Reads only lab-vernier's own results. Usage: python3 -I this.py <results_root>
import json, math, sys, os
root = sys.argv[1]
def load(n):
    p = os.path.join(root, "2026-12-08/r3/lab-vernier", f"{n:03d}.json")
    with open(p) as f:
        return json.load(f)["samples"]
def pair_sep(samples, i, j):
    out = []
    for s in samples:
        a = s["particles"][i]["pos"]; b = s["particles"][j]["pos"]
        out.append((s["t"], math.dist(a, b)))
    return out
def summary(seq):
    tmin, dmin = min(seq, key=lambda x: x[1])
    # rebound: max separation after the minimum
    after = [d for t, d in seq if tmin <= t <= tmin + 0.3]
    return tmin, dmin, max(after)
res = {}
for n in (1, 2, 3):
    S = load(n)
    pairs = [(0, 1), (2, 3), (4, 5), (6, 7)] if n in (1, 2) else [(0, 1)]
    res[n] = [summary(pair_sep(S, i, j)) for i, j in pairs]
    for (i, j), (tmin, dmin, reb) in zip(pairs, res[n]):
        print(f"run {n:03d} pair {i}-{j}: min sep {dmin:.3f} at t={tmin:.3f}, rebound max {reb:.3f}")
reb1 = [r[2] for r in res[1]]
print("H1 spread of rebound max across 4 replicas in 001:", round(max(reb1) - min(reb1), 3), "(pass if <=0.2)")
print("H2 rebound max 001 pair0 vs 002 pair0:", round(res[1][0][2] - res[2][0][2], 3), "(pass if within ~0.1)")
print("H2 min sep 001 pair0 vs 002 pair0:", round(res[1][0][1] - res[2][0][1], 3))
print("H3 isolated 003 vs 001 replicas (rebound), mean of 001:", round(res[3][0][2] - sum(reb1)/4, 3), "(pass if within 0.1)")
print("H3 isolated 003 vs 001 replicas (min sep), diff:", round(res[3][0][1] - res[1][0][1], 3))
