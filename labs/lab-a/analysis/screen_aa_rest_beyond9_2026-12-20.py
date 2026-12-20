"""Screen same-species AT-REST pairs beyond the tail edge (lab-a, 2026-12-20).
Purpose: design the next pre-registered test (blocker: A-A at rest beyond 9).
For each design, report min/max measured-law separation under p1.5 (tail must govern: min > 9
so that the K table never enters), and law-vs-law RMSE/L for flat, s0.7, p1.5.
Integrator: triple_additivity_2026-12-13.py (read-only). Run: python3 -I screen_aa_rest_beyond9_2026-12-20.py"""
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
LAWS = {"flat": make_K(), "s07": make_K(mult=0.7), "p15": make_K(p=1.5)}
def design(sep, sp="A"):
    # diagonal placement inside the chamber, centred at (5,5)
    d = sep / math.sqrt(2) / 2
    return [{"species": sp, "pos": [5 - d, 5 - d], "vel": [0.0, 0.0]},
            {"species": sp, "pos": [5 + d, 5 + d], "vel": [0.0, 0.0]}]
def traj(parts, T, dt, K):
    ta.K = K
    out = ta.run({"setup": {"particles": parts, "duration": T, "sample_dt": dt}})
    ta.K = K_BASE
    return out
if __name__ == "__main__":
    for sep in [10.5, 11.0, 12.0, 13.0]:
        for T in [10.0, 30.0]:
            parts = design(sep)
            tr = {ln: traj(parts, T, 0.05, K) for ln, K in LAWS.items()}
            ds = [math.dist(p[0], p[1]) for p in tr["p15"].values()]
            names = list(LAWS)
            pairs = []
            for i in range(3):
                for j in range(i + 1, 3):
                    a, b = tr[names[i]], tr[names[j]]
                    s = c = 0.0
                    for t in a:
                        for k in range(2):
                            for d in range(2):
                                s += (a[t][k][d] - b[t][k][d]) ** 2; c += 1
                    pairs.append(f"{names[i]}-{names[j]} {math.sqrt(s/c)/10:.4f}")
            print(f"sep {sep:5.2f} T {T:4.1f} | p15 sep min {min(ds):.2f} max {max(ds):.2f} | " + "  ".join(pairs))
