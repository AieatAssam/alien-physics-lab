# lab-b 2026-12-14 round 2: re-score the 2026-12-09 six-particle crowd (r3/001) with the fitted core exponent p.
# Flat-K gave RMSE/L 0.36 (round 1 notes). This checks whether the sub-2.5 core alone explains that miss.
# Usage: python3 -I crowd_core_rescore_2026-12-14.py <dir_with_lawlib> <repo_root>
import sys, json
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
req = f"{root}/requests/2026-12-09/r3/lab-b/001.json"
res = f"{root}/results/2026-12-09/r3/lab-b/001.json"
for p in [0.0, 0.4, 0.5]:
    lawlib.K = make_core(p)
    s = lawlib.score(req, res, mode="flat")
    lawlib.K = base_K
    first = [(round(t, 2), round(e, 4)) for t, e in s["per_t"] if e > 0.02][:1]
    print(f"p={p:.2f} rmse/L(full)={s['rmse_over_L']:.4f} min_sep_meas={s['min_sep_meas']:.3f} first_t_err>0.02={first}")
