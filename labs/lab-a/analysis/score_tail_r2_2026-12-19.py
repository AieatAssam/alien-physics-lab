"""Score the pre-registered tail test (2026-12-19 r2 lab-a 001-006) for three K(r>9) laws.
Laws: flat (current, s=1), flat x0.7 (s0.7), power (9/r)^1.5 (p1.5). Integrator and loader are
reused read-only from labs/lab-a/analysis/triple_additivity_2026-12-13.py (N-body pair sum).
Pre-registered rule (NOTEBOOK): holds if RMSE/L t<=30 <= 0.012; fails if > 0.02; else inconclusive.
Primary: 001/002 (A-C), 003/004 (B-C). Secondary: 005/006 (A-C far tail).
Run: python3 -I score_tail_r2_2026-12-19.py"""
import importlib.util

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", f"{ROOT}/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
K_BASE = ta.K

RIDS = {
    "AC-001": "2026-12-19/r2/lab-a/001", "AC-002": "2026-12-19/r2/lab-a/002",
    "BC-003": "2026-12-19/r2/lab-a/003", "BC-004": "2026-12-19/r2/lab-a/004",
    "AC-rest-005": "2026-12-19/r2/lab-a/005", "AC-rest-006": "2026-12-19/r2/lab-a/006",
}
DATA = {k: ta.load(v) for k, v in RIDS.items()}

def make_K(mult=1.0, p=0.0):
    def K(r):
        if r <= 9.0:
            return K_BASE(r)
        return 11.624 * mult * (9.0 / r) ** p
    return K

LAWS = {"flat": make_K(), "s0.7": make_K(mult=0.7), "p1.5": make_K(p=1.5)}

def score_all(K):
    ta.K = K
    out = {}
    for name, (req, meas) in DATA.items():
        law = ta.run(req)
        out[name] = ta.rmse_upto(law, meas, range(2), 30)
    ta.K = K_BASE
    return out

def verdict(x):
    if x <= 0.012: return "HOLDS"
    if x > 0.02: return "FAILS"
    return "inconc."

if __name__ == "__main__":
    res = {lname: score_all(K) for lname, K in LAWS.items()}
    names = list(RIDS)
    print("run".ljust(14) + "".join(f"{l:>22}" for l in LAWS))
    for n in names:
        print(n.ljust(14) + "".join(f"{res[l][n]:>14.4f} {verdict(res[l][n]):>7}" for l in LAWS))
    print()
    for l in LAWS:
        prim = [res[l][n] for n in ["AC-001", "AC-002", "BC-003", "BC-004"]]
        sec = [res[l][n] for n in ["AC-rest-005", "AC-rest-006"]]
        print(f"{l}: primary holds on {sum(v <= 0.012 for v in prim)}/4, fails on {sum(v > 0.02 for v in prim)}/4; "
              f"secondary {[round(v, 4) for v in sec]}")
