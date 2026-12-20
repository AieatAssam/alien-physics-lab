"""Screen moving same-species pairs beyond the tail edge (lab-a, 2026-12-20).
Requires: tail governs (p1.5 measured separation min > 9 over run). Reports law-vs-law RMSE/L.
Integrator: triple_additivity_2026-12-13.py (read-only). Run: python3 -I screen_aa_moving_beyond9_2026-12-20.py"""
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
def traj(parts, T, dt, K):
    ta.K = K
    out = ta.run({"setup": {"particles": parts, "duration": T, "sample_dt": dt}})
    ta.K = K_BASE
    return out
def pair_on_axis(sep, va, sp="A"):
    # x-axis centred at (5,5); va = radial velocity of each (+ = outward)
    return [{"species": sp, "pos": [5 - sep/2, 5.0], "vel": [-va, 0.0]},
            {"species": sp, "pos": [5 + sep/2, 5.0], "vel": [va, 0.0]}]
def diag_pair(sep, va, sp="A"):
    d = sep / math.sqrt(2) / 2; u = 1/math.sqrt(2)
    return [{"species": sp, "pos": [5 - d, 5 - d], "vel": [-va*u, -va*u]},
            {"species": sp, "pos": [5 + d, 5 + d], "vel": [va*u, va*u]}]
DESIGNS = {
    "x-axis sep9.5 out v0.3 T10": (pair_on_axis(9.5, 0.3), 10.0),
    "x-axis sep9.5 out v0.3 T20": (pair_on_axis(9.5, 0.3), 20.0),
    "diag sep11 in v0.2 T10":     (diag_pair(11.0, -0.2), 10.0),
    "diag sep11 out v0.2 T10":    (diag_pair(11.0, 0.2), 10.0),
    "diag sep11 out v0.3 T10":    (diag_pair(11.0, 0.3), 10.0),
    "diag sep11 at rest T15":     (diag_pair(11.0, 0.0), 15.0),
}
if __name__ == "__main__":
    for name, (parts, T) in DESIGNS.items():
        tr = {ln: traj(parts, T, 0.05, K) for ln, K in LAWS.items()}
        ds = [math.dist(p[0], p[1]) for p in tr["p15"].values()]
        wall = min(min(p[0], p[1]) for p in tr["p15"][max(tr["p15"])] ) if False else None
        names = list(LAWS); pairs = []
        for i in range(3):
            for j in range(i+1, 3):
                a, b = tr[names[i]], tr[names[j]]
                s = c = 0.0
                for t in a:
                    for k in range(2):
                        for d in range(2):
                            s += (a[t][k][d]-b[t][k][d])**2; c += 1
                pairs.append(f"{names[i]}-{names[j]} {math.sqrt(s/c)/10:.4f}")
        print(f"{name:28s} p15 sep min {min(ds):5.2f} max {max(ds):5.2f} | " + "  ".join(pairs))
