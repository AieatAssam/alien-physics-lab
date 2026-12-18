"""Plumbline 2026-12-18: screen for a design that separates tail-K hypotheses for r > 9.
Baseline = current K table (flat beyond 9). Alternatives (tail only, r > 9):
  9/r            : K(9)*(9/r)
  (9/r)^2.5      : K(9)*(9/r)^2.5
  x1.3 flat      : flat tail scaled 1.3
  x0.7 flat      : flat tail scaled 0.7
  zero           : no force beyond 9 (cutoff)
Reports separation fraction above 9 and RMSE/L between baseline and each alternative (T 20, T 30).
Run: python3 -I tail_screen_2026-12-18.py"""
import importlib.util, math
TA = "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis/triple_additivity_2026-12-13.py"
spec = importlib.util.spec_from_file_location("ta", TA)
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
orig_K = ta.K
def make(alt):
    def K(r):
        if r <= 9: return orig_K(r)
        if alt == "flat": return orig_K(9)
        if alt == "9/r": return orig_K(9) * 9.0 / r
        if alt == "9/r^2.5": return orig_K(9) * (9.0 / r) ** 2.5
        if alt == "x1.3": return 1.3 * orig_K(9)
        if alt == "x0.7": return 0.7 * orig_K(9)
        if alt == "zero": return 0.0
    return K
def mk(parts, T, dt=0.05):
    return {"setup": {"particles": [{"species": s, "pos": p, "vel": v} for s, p, v in parts], "duration": T, "sample_dt": dt}}
def run_with(req, alt):
    ta.K = make(alt); out = ta.run(req); ta.K = orig_K; return out
def diff(a, b, T):
    d = c = 0.0
    for t in a:
        if t > T + 1e-9: continue
        for i in range(len(a[t])):
            d += sum((a[t][i][k] - b[t][i][k]) ** 2 for k in range(2)); c += 2
    return math.sqrt(d / c) / ta.L
designs = {
 # repulsive A-C, start far apart and drift outward (keeps sep > 9 longest)
 "AC_mid_out_v": ([("A", [0.5, 5.0], [0, 0]), ("C", [9.5, 5.0], [0, 0])]),
 "AC_diag_corner": ([("A", [0.5, 0.5], [0, 0]), ("C", [9.5, 9.5], [0, 0])]),
 "AC_diag_corner_mov": ([("A", [0.5, 0.5], [0.0, 0.0]), ("C", [9.5, 9.5], [0.0, 0.0])]),
 "AC_sep9_cross": ([("A", [0.6, 3.0], [0, 0]), ("C", [9.6, 7.0], [0, 0])]),
 "AB_far_rest": ([("A", [0.5, 5.0], [0, 0]), ("B", [9.5, 5.0], [0, 0])]),
 "BC_far_rest": ([("B", [0.5, 5.0], [0, 0]), ("C", [9.5, 5.0], [0, 0])]),
 "AC_sep9_wall_v": ([("A", [0.5, 5.0], [0.0, 0.0]), ("C", [9.5, 5.0], [0.0, 0.0])]),
}
alts = ["9/r", "9/r^2.5", "x1.3", "x0.7", "zero"]
for name, parts in designs.items():
    for T in (20, 30):
        req = mk(parts, T)
        base = run_with(req, "flat")
        seps = [math.dist(p[0], p[1]) for p in base.values()]
        frac = sum(1 for s in seps if s > 9) / len(seps)
        cols = " ".join(f"{a}:{diff(base, run_with(req, a), T):.4f}" for a in alts)
        print(f"{name:20s} T{T:2d} sep[{min(seps):.2f},{max(seps):.2f}] frac>9={frac:.2f} | {cols}", flush=True)
