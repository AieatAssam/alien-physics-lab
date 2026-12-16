import math, random, sys, json
adir = sys.argv[1]
sys.path.insert(0, adir)
import lawlib as lw
base_K = lw.K
def scaled(s): return lambda r, mode="flat": s * base_K(r, "flat")
def pred_sep(sp, s, pos0, vel0, times):
    lw.K = scaled(s)
    pred = lw.simulate(pos0, vel0, sp, times, "flat", 0.004)
    mn, mx = 99, 0
    for pp in pred:
        d = math.dist(pp[0], pp[1]); mn = min(mn, d); mx = max(mx, d)
    return mn, mx, pred
T = [0.02 * k for k in range(1, 1501)]
random.seed(7)
def search(sp, s_pred, s_alt, want_disc, n=500):
    best = None
    for _ in range(n):
        r0 = random.uniform(4.5, 8.0)
        cx, cy = random.uniform(3.0, 7.0), random.uniform(3.0, 7.0)
        ang = random.uniform(0, math.pi)
        p0 = [cx - r0/2*math.cos(ang), cy - r0/2*math.sin(ang)]
        p1 = [cx + r0/2*math.cos(ang), cy + r0/2*math.sin(ang)]
        if not all(0.5 < v < 9.5 for v in p0+p1): continue
        tang = random.uniform(-0.8, 0.8); perp = random.uniform(-0.2, 0.2)
        v0 = [-tang*math.sin(ang)+perp*math.cos(ang), tang*math.cos(ang)+perp*math.sin(ang)]
        v1 = [-v0[0], -v0[1]]
        pos0 = [p0, p1]; vel0 = [v0, v1]
        mn, mx, _ = pred_sep(sp, s_pred, pos0, vel0, T)
        if mn < 3.0 or mx > 9.6: continue
        # discrimination: predicted difference between s_pred and s_alt
        _, _, pa = pred_sep(sp, s_pred, pos0, vel0, T)
        _, _, pb = pred_sep(sp, s_alt, pos0, vel0, T)
        d = 0
        for a, b in zip(pa, pb):
            d += math.sqrt(sum((a[i][k]-b[i][k])**2 for i in range(2) for k in range(2))/4)
        d = d/len(T)/10
        if best is None or d > best[0]:
            best = (d, pos0, vel0, mn, mx)
    return best
out = {}
for name, sp, sp_pred, sp_alt in [("AA", ["A","A"], 0.9925, 1.0), ("AB", ["A","B"], 0.995, 1.0), ("BB", ["B","B"], 1.0, 0.9925)]:
    b = search(sp, sp_pred, sp_alt, None)
    if b is None:
        print(name, "no candidate"); continue
    out[name] = {"disc": b[0], "pos0": b[1], "vel0": b[2], "minsep": b[3], "maxsep": b[4]}
    print(name, "disc=%.4f minsep=%.2f maxsep=%.2f pos0=%s vel0=%s" % (b[0], b[3], b[4], [[round(x,3) for x in p] for p in b[1]], [[round(x,3) for x in v] for v in b[2]]))
json.dump(out, open(sys.argv[2], "w"), indent=1)
