"""Fit a tail law for K(r > 9) to 2026-12-18 r3 001-004 (A-C and B-C at rest, sep > 10, T 30).
Family 1: K = K(9) * s            (flat multiplier)
Family 2: K = K(9) * (9/r)^p      (power-law tail, p=0 is the flat tail)
Uses the pair integrator from labs/lab-a/analysis/triple_additivity_2026-12-13.py (loaded read-only by path).
Scores RMSE/L t<=30 per run. Run: python3 -I tail_fit_2026-12-19.py"""
import importlib.util, math
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", f"{ROOT}/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
K_FLAT_BASE = ta.K
RIDS = ["2026-12-18/r3/lab-a/001", "2026-12-18/r3/lab-a/002", "2026-12-18/r3/lab-a/003", "2026-12-18/r3/lab-a/004"]
DATA = {rid: ta.load(rid) for rid in RIDS}

def make_K(mult=1.0, p=0.0):
    def K(r):
        if r <= 9.0:
            return K_FLAT_BASE(r)
        return 11.624 * mult * (9.0 / r) ** p
    return K

def score(K):
    ta.K = K
    out = []
    for rid in RIDS:
        req, meas = DATA[rid]
        law = ta.run(req)
        out.append(ta.rmse_upto(law, meas, range(2), 30))
    ta.K = K_FLAT_BASE
    return out

if __name__ == "__main__":
    print("flat tail (p=0, s=1):", " ".join(f"{x:.4f}" for x in score(make_K())))
    print("\nFamily 1: flat multiplier s")
    best = None
    for s in [0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3]:
        sc = score(make_K(mult=s))
        ac = (sc[0] + sc[1]) / 2; bc = (sc[2] + sc[3]) / 2
        print(f"  s={s:.2f}  A-C {ac:.4f} (reps {sc[0]:.4f} {sc[1]:.4f})  B-C {bc:.4f} (reps {sc[2]:.4f} {sc[3]:.4f})")
    print("\nFamily 2: power-law tail p (K(9)*(9/r)^p)")
    for p in [-1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0]:
        sc = score(make_K(p=p))
        ac = (sc[0] + sc[1]) / 2; bc = (sc[2] + sc[3]) / 2
        print(f"  p={p:+.1f}  A-C {ac:.4f} (reps {sc[0]:.4f} {sc[1]:.4f})  B-C {bc:.4f} (reps {sc[2]:.4f} {sc[3]:.4f})")
