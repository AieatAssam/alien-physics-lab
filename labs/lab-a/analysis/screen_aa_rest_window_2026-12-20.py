"""Tail-window screen for same-species at-rest pairs on the diagonal (lab-a, 2026-12-20).
Scores law-vs-law RMSE/L over t <= t9, the first sample where the p1.5 separation drops below 9.
Integrator: triple_additivity_2026-12-13.py (read-only).
Run: python3 -I screen_aa_rest_window_2026-12-20.py"""
import importlib.util, math

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", f"{ROOT}/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
K_BASE = ta.K


def make_K(mult=1.0, p=0.0):
    def K(r):
        if r <= 9.0:
            return K_BASE(r)
        return 11.624 * mult * (9.0 / r) ** p
    return K


LAWS = {"flat": make_K(), "s07": make_K(mult=0.7), "p15": make_K(p=1.5)}


def traj(parts, T, dt, K):
    ta.K = K
    out = ta.run({"setup": {"particles": parts, "duration": T, "sample_dt": dt}})
    ta.K = K_BASE
    return out


def diag_rest(sep, sp="A"):
    d = sep / math.sqrt(2) / 2
    return [{"species": sp, "pos": [5 - d, 5 - d], "vel": [0.0, 0.0]},
            {"species": sp, "pos": [5 + d, 5 + d], "vel": [0.0, 0.0]}]


def window_rmse(a, b, W):
    s = c = 0.0
    for t in a:
        if t > W + 1e-9:
            continue
        for k in range(2):
            for d in range(2):
                s += (a[t][k][d] - b[t][k][d]) ** 2; c += 1
    return math.sqrt(s / c) / 10.0


if __name__ == "__main__":
    for sep in [11.0, 12.0, 12.73]:
        parts = diag_rest(sep)
        tr = {ln: traj(parts, 15.0, 0.05, K) for ln, K in LAWS.items()}
        ts = sorted(tr["p15"])
        t9 = next((t for t in ts if math.dist(tr["p15"][t][0], tr["p15"][t][1]) < 9.0), None)
        W = t9 if t9 is not None else 15.0
        print(f"sep {sep}: t9 (p15 sep<9) = {t9}; window t<={W:.2f}: "
              f"flat-p15 {window_rmse(tr['flat'], tr['p15'], W):.4f}  "
              f"s07-p15 {window_rmse(tr['s07'], tr['p15'], W):.4f}  "
              f"flat-s07 {window_rmse(tr['flat'], tr['s07'], W):.4f}")
