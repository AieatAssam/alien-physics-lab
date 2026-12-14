# lab-b 2026-12-14 round 2: one-parameter core fit to results/2026-12-14/r1/lab-b/001.
# Core form: K(r) = K(2.5) * (r/2.5)^p for r < 2.5 (p=0 is flat-K, p=0.5 is sqrt). Scan p, report RMSE/L over t<=3
# and the same p applied to the two impact runs (r3/001, r3/002) as a held-out check (those reach contact, so they are
# a weaker test).
# Usage: python3 -I fit_core_graze_2026-12-14.py <dir_with_lawlib> <repo_root>
import sys, math, json
libdir, root = sys.argv[1], sys.argv[2]
sys.path.insert(0, libdir)
import lawlib

base_K = lawlib.K
K25 = lawlib.K_NODES[0]

def make_core(p):
    def Kf(r, mode="flat"):
        if r < 2.5:
            return K25 * (max(r, 1e-9) / 2.5) ** p
        return base_K(r, "flat")
    return Kf

def run(req, res, p, tmax=3.0):
    lawlib.K = make_core(p)
    s = lawlib.score(req, res, mode="flat", tmax=tmax)
    lawlib.K = base_K
    return s

req1 = f"{root}/requests/2026-12-14/r1/lab-b/001.json"
res1 = f"{root}/results/2026-12-14/r1/lab-b/001.json"
print("p      rmse/L(graze)  sep@2.0 pred   err@t2.5  err@t3")
best = None
for i in range(0, 31):
    p = i * 0.05
    s = run(req1, res1, p)
    lawlib.K = make_core(p)
    pos0, vel0, sp, dur, dt = lawlib.load_request(req1)
    pr = lawlib.simulate(pos0, vel0, sp, [2.0], "flat")[0]
    lawlib.K = base_K
    sep2 = math.dist(pr[0], pr[1])
    pt = dict((round(t, 2), e) for t, e in s["per_t"])
    print(f"{p:4.2f}   {s['rmse_over_L']:.4f}        {sep2:.4f}      {pt.get(2.5, float('nan')):.4f}   {pt.get(3.0, float('nan')):.4f}")
    if best is None or s["rmse_over_L"] < best[1]:
        best = (p, s["rmse_over_L"])
print("best p on graze run:", best)
# held-out check on impact runs (2026-12-13 r3/001, r3/002), at the best p
p = best[0]
for rid in ["001", "002"]:
    req = f"{root}/requests/2026-12-13/r3/lab-b/{rid}.json"
    res = f"{root}/results/2026-12-13/r3/lab-b/{rid}.json"
    for pp in [0.0, 0.5, p]:
        s = run(req, res, pp, tmax=3.0)
        print(f"impact r3/{rid} p={pp:.2f} rmse/L(t<=3)={s['rmse_over_L']:.4f} min_sep_meas={s['min_sep_meas']:.3f}")
