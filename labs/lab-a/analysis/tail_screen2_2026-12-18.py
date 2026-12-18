import importlib.util, math, sys
sys.argv = [sys.argv[0]]
src = open("out/labs/lab-a/analysis/tail_screen_2026-12-18.py").read().split("designs = {")[0]
exec(compile(src, "tail_screen_2026-12-18.py", "exec"))
designs = {
 "AC_cross_2_8": [("A", [0.5, 2.0], [0, 0]), ("C", [9.5, 8.0], [0, 0])],
 "AC_cross_1_7": [("A", [0.6, 1.5], [0, 0]), ("C", [9.6, 7.0], [0, 0])],
 "BC_cross_0.6_3": [("B", [0.6, 3.0], [0, 0]), ("C", [9.6, 7.0], [0, 0])],
 "BC_cross_0.5_2": [("B", [0.5, 2.0], [0, 0]), ("C", [9.5, 8.0], [0, 0])],
 "AB_cross_0.6_3": [("A", [0.6, 3.0], [0, 0]), ("B", [9.6, 7.0], [0, 0])],
}
alts = ["9/r", "9/r^2.5", "x1.3", "x0.7", "zero"]
for name, parts in designs.items():
    req = mk(parts, 30)
    base = run_with(req, "flat")
    seps = [math.dist(p[0], p[1]) for p in base.values()]
    frac = sum(1 for s in seps if s > 9) / len(seps)
    cols = " ".join(f"{a}:{diff(base, run_with(req, a), 30):.4f}" for a in alts)
    print(f"{name:16s} T30 sep[{min(seps):.2f},{max(seps):.2f}] frac>9={frac:.2f} | {cols}", flush=True)
