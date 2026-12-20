"""Score the pre-registered same-species tail test (2026-12-19 r3 lab-a 001-004).
AA circular at sep 9.4: 001/002. BB circular at sep 9.4: 003/004. T 30.
Pre-registered rule: holds if RMSE/L t<=30 <= 0.012; fails if > 0.02; else inconclusive.
Laws (tail only, sep > 9): flat, s0.7, p1.5 = (9/r)^1.5. Integrator reused read-only.
Run: python3 -I score_samespecies_tail_2026-12-19.py"""
import importlib.util, math
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", f"{ROOT}/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
K_BASE = ta.K
def make_K(mult=1.0, p=0.0):
    def K(r):
        if r <= 9.0: return K_BASE(r)
        return 11.624 * mult * (9.0 / r) ** p
    return K
LAWS = {"flat": make_K(), "s0.7": make_K(mult=0.7), "p1.5": make_K(p=1.5)}
RIDS = {"AA-001": "2026-12-19/r3/lab-a/001", "AA-002": "2026-12-19/r3/lab-a/002",
        "BB-003": "2026-12-19/r3/lab-a/003", "BB-004": "2026-12-19/r3/lab-a/004"}
DATA = {k: ta.load(v) for k, v in RIDS.items()}
def verdict(x):
    if x <= 0.012: return "HOLDS"
    if x > 0.02: return "FAILS"
    return "inconc."
if __name__ == "__main__":
    res = {}
    for ln, K in LAWS.items():
        ta.K = K
        res[ln] = {}
        for n, (req, meas) in DATA.items():
            law = ta.run(req)
            res[ln][n] = ta.rmse_upto(law, meas, range(2), 30)
        ta.K = K_BASE
    print("run".ljust(9) + "".join(f"{l:>20}" for l in LAWS))
    for n in RIDS:
        print(n.ljust(9) + "".join(f"{res[l][n]:>12.4f} {verdict(res[l][n]):>7}" for l in LAWS))
    for n in RIDS:
        req, meas = DATA[n]
        ds = [math.dist(meas[t][0], meas[t][1]) for t in meas]
        print(n, "measured sep min %.2f max %.2f" % (min(ds), max(ds)))
