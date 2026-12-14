# lab-b 2026-12-14 (round 2): score results/2026-12-14/r1/lab-b/001 (clean grazing A-B pass, offset 2.5)
# under flat-K, sqrt core and 1.5x core. Pre-registered falsifiers from the grant proposal:
#   flat-K falsified if RMSE/L > 0.02 over t<=3.
#   sqrt holds if RMSE/L <= 0.01 and |sep(2.0) - 1.393| <= 0.1; 1.5x holds if RMSE/L <= 0.01 and |sep(2.0) - 1.643| <= 0.1.
# Usage: python3 -I score_graze_2026-12-14.py <dir_with_lawlib> <repo_root>
import sys, math, json
libdir, root = sys.argv[1], sys.argv[2]
sys.path.insert(0, libdir)
import lawlib

base_K = lawlib.K
def strong(r, mode="flat"):
    return base_K(r, mode) * (1.5 if r < 2.5 else 1.0)

req = f"{root}/requests/2026-12-14/r1/lab-b/001.json"
res = f"{root}/results/2026-12-14/r1/lab-b/001.json"
d = json.load(open(res))
print("cost", d.get("cost"), "budget_remaining", d.get("budget_remaining"), "events", d.get("events"))
for name, mode, Kf in [("flat", "flat", base_K), ("sqrt", "sqrt", base_K), ("1.5x", "flat", strong)]:
    lawlib.K = Kf
    s = lawlib.score(req, res, mode=mode)
    lawlib.K = base_K
    print(f"{name:6s} rmse/L(t<=3)={s['rmse_over_L']:.4f} min_sep_meas={s['min_sep_meas']:.3f} at t={s['t_min']}")
    # sep at t=2 and t=3 predicted
    for t in (1.0, 2.0, 3.0):
        pass
# measured separations at key times
for smp in d["samples"]:
    if round(smp["t"], 6) in (0.0, 1.0, 2.0, 3.0):
        ps = smp["particles"]
        print(f"measured t={smp['t']:.2f} sep={math.dist(ps[0]['pos'], ps[1]['pos']):.4f}")
# predicted separations at t=1,2,3 for each variant
times = [1.0, 2.0, 3.0]
pos0, vel0, sp, dur, dt = lawlib.load_request(req)
for name, mode, Kf in [("flat", "flat", base_K), ("sqrt", "sqrt", base_K), ("1.5x", "flat", strong)]:
    lawlib.K = Kf
    pred = lawlib.simulate(pos0, vel0, sp, times, mode)
    lawlib.K = base_K
    print(name, ["%.4f" % math.dist(p[0], p[1]) for p in pred])
# per-time RMSE/L on a coarse grid for flat
lawlib.K = base_K
s = lawlib.score(req, res, mode="flat")
print("flat per_t:", [(round(t, 2), round(e, 4)) for t, e in s["per_t"] if abs(t * 10 - round(t * 10)) < 1e-9 and round(t * 10) % 5 == 0])
