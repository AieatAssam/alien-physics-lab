# lab-b 2026-12-14: score r3/001 and r3/002 (impact pairs) under flat, sqrt and 1.5x-core K.
# Usage: python3 -I score_impact_2026-12-14.py <dir_with_lawlib> <repo_root>
import sys, math, json
libdir, root = sys.argv[1], sys.argv[2]
sys.path.insert(0, libdir)
import lawlib

base_K = lawlib.K
def strong(r, mode="flat"):
    return base_K(r, mode) * (1.5 if r < 2.5 else 1.0)

for rid in ["001", "002"]:
    req = f"{root}/requests/2026-12-13/r3/lab-b/{rid}.json"
    res = f"{root}/results/2026-12-13/r3/lab-b/{rid}.json"
    print(f"== 2026-12-13/r3/lab-b/{rid}")
    for name, mode, Kf in [("flat", "flat", base_K), ("sqrt", "sqrt", base_K), ("strong1.5", "flat", strong)]:
        lawlib.K = Kf
        s = lawlib.score(req, res, mode=mode)
        lawlib.K = base_K
        print(f"  {name:10s} rmse/L full={s['rmse_over_L']:.4f} min_sep_meas={s['min_sep_meas']:.3f} at t={s['t_min']}")
        for t, e in s["per_t"]:
            if abs(t - round(t * 2) / 2) < 1e-9 and t > 0:
                print(f"     t={t:.2f} err/L={e:.4f}")
    d = json.load(open(res))
    for smp in d["samples"]:
        if abs(smp["t"] - 1.0) < 1e-9:
            ps = smp["particles"]
            print(f"  measured t=1.0 sep={math.dist(ps[0]['pos'], ps[1]['pos']):.3f}")
