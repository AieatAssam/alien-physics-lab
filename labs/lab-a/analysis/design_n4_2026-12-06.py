"""Hand-built N=4 square layouts (side 6, diagonal 8.49) with mixed species, small rotation.
Checks the same acceptance rules as the round-1 search. Run: python3 -I out/labs/lab-a/analysis/design_n4_2026-12-06.py
"""
import importlib.util
import os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location(
    "m", os.path.join(ROOT, "labs/lab-a/analysis/make_2026-12-05_r3_moving.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
P = m.part

CANDS = {}
for w in (0.1, 0.2, 0.3):
    CANDS[f"ABBA_rot{w}"] = ([P("A", 2, 2, w, -w), P("B", 8, 2, w, w), P("B", 8, 8, -w, w), P("A", 2, 8, -w, -w)], 2.0)
    CANDS[f"AABB_rot{w}"] = ([P("A", 2, 2, w, -w), P("A", 8, 2, w, w), P("B", 8, 8, -w, w), P("B", 2, 8, -w, -w)], 2.0)
    CANDS[f"ABAB_rot{w}"] = ([P("A", 2, 2, w, -w), P("B", 8, 2, w, w), P("A", 8, 8, -w, w), P("B", 2, 8, -w, -w)], 2.0)
CANDS["ABBA_T3_w0.2"] = (CANDS["ABBA_rot0.2"][0], 3.0)

if __name__ == "__main__":
    for name, (parts, T) in CANDS.items():
        d = m.pair_dists(parts)
        traj = m.simulate(parts, T, 0.01, law=True)
        null = m.simulate(parts, T, 0.01, law=False)
        mps = m.min_pair_sep(traj)
        disc = m.rmse_over_L(null, traj)
        dom = min(d) >= 5.2 and max(d) <= 8.8
        print(f"{name:14s} r0 {min(d):.2f}..{max(d):.2f} dom={dom} minsep {mps:.3f} disc {disc:.4f} "
              f"{'OK' if dom and mps >= 5.3 else 'REJECT'}")
