"""Round-1 (2026-12-06) design: moving, mixed-species tests for the wider moving-law claim.

Each candidate: species A/B only, N <= 4, every initial pair distance in [5.0, 9.0] (margin 0.01),
predicted minimum pair separation over the run >= 5.2, and law-vs-free-flight discrimination reported.
Writes nothing; prints the table used to choose requests.
Run: python3 -I out/labs/lab-a/analysis/design_2026-12-06_r1.py
"""
import importlib.util
import math
import os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location(
    "m", os.path.join(ROOT, "labs/lab-a/analysis/make_2026-12-05_r3_moving.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
P = m.part

CANDS = {
    # 4 particles, all A, moving, rotating square side 6 (N=4 all-A)
    "AAAA_sq": ([P("A", 2, 2, 0.3, -0.3), P("A", 8, 2, 0.3, 0.3), P("A", 8, 8, -0.3, 0.3), P("A", 2, 8, -0.3, -0.3)], 3.0),
    # 4 particles, mixed, rhombus-like with crossing velocities
    "ABAB_rect": ([P("A", 2, 3, 0.4, 0.0), P("B", 8, 3, -0.4, 0.0), P("A", 2, 7, 0.0, -0.4), P("B", 8, 7, 0.0, 0.4)], 3.0),
    # 3 particles, A A B, all moving, triangle side ~6
    "AAB_tri": ([P("A", 2, 2, 0.4, 0.2), P("A", 8, 2, -0.4, 0.2), P("B", 5, 7.2, 0.0, -0.4)], 3.0),
    # 2 A-A co-moving, T = 6 (duration extension)
    "AA_comove_T6": ([P("A", 5, 1, 0.6, 0), P("A", 5, 9, 0.6, 0)], 6.0),
    # 2 A-B approach, long-ish
    "AB_approach_T4": ([P("A", 1, 5, 0.6, 0), P("B", 9, 5, -0.2, 0)], 4.0),
    # 4 mixed, 1 vs 3, across centre
    "ABBB_cross": ([P("A", 1.5, 1.5, 0.5, 0.5), P("B", 8.5, 8.5, -0.5, -0.5), P("B", 1.5, 8.5, 0.3, -0.3), P("B", 8.5, 1.5, -0.3, 0.3)], 3.0),
}

if __name__ == "__main__":
    for name, (parts, T) in CANDS.items():
        d = m.pair_dists(parts)
        pred = m.simulate(parts, T, 0.01, law=True)
        null = m.simulate(parts, T, 0.01, law=False)
        mps = m.min_pair_sep(pred)
        disc = m.rmse_over_L(null, pred)
        dom = min(d) >= 5.01 and max(d) <= 8.99
        ok = dom and mps >= 5.2
        print(f"{name:14s} N={len(parts)} T={T:<4} r0 {min(d):.2f}..{max(d):.2f} dom={dom} "
              f"minsep {mps:.3f} disc {disc:.4f} cost {m.cost(len(parts), T):.2f} {'OK' if ok else 'REJECT'}")
