"""Design long-duration moving tests (round 1, 2026-12-06) under the P-0029-style law.

Keeps every run in domain: species A/B, N <= 4, every initial pair distance in [5.0, 9.0] with margin,
and predicted minimum pair separation over the run >= 5.2 (inside the table's trusted range).
Prints candidates; does not write requests.
Run: python3 -I out/labs/lab-a/analysis/design_2026-12-06_long.py
"""
import importlib.util
import math
import os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location(
    "m", os.path.join(ROOT, "labs/lab-a/analysis/make_2026-12-05_r3_moving.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def run(name, parts, T, dt=0.01):
    d = m.pair_dists(parts)
    ok_dom = min(d) >= 5.01 and max(d) <= 8.99
    pred = m.simulate(parts, T, dt, law=True)
    null = m.simulate(parts, T, dt, law=False)
    mps = m.min_pair_sep(pred)
    mxs = max(math.dist(pred[k][1][i], pred[k][1][j]) for k in range(len(pred))
              for i in range(len(parts)) for j in range(i + 1, len(parts)))
    disc = m.rmse_over_L(null, pred)
    cost = m.cost(len(parts), T)
    print(f"{name:22s} r0 {min(d):.2f}..{max(d):.2f} dom={ok_dom} minsep {mps:.2f} maxsep {mxs:.2f} "
          f"disc {disc:.4f} cost {cost:.2f} {'CANDIDATE' if ok_dom and mps >= 5.2 else ''}")
    return ok_dom and mps >= 5.2, disc


if __name__ == "__main__":
    P = m.part
    # AA tangential pair, separation 7 along x, velocities perpendicular (orbit-like), vary speed
    for v in (0.2, 0.3, 0.4, 0.5):
        run(f"AA_orbit v={v} T30", [P("A", 2.0, 5.0, 0.0, v), P("A", 9.0, 5.0, 0.0, -v)], 30.0, 0.02)
    # A-B pair tangential
    for v in (0.2, 0.3, 0.4):
        run(f"AB_orbit v={v} T30", [P("A", 2.0, 5.0, 0.0, v), P("B", 9.0, 5.0, 0.0, -v)], 30.0, 0.02)
    # B-B tangential
    for v in (0.3, 0.5):
        run(f"BB_orbit v={v} T30", [P("B", 2.0, 5.0, 0.0, v), P("B", 9.0, 5.0, 0.0, -v)], 30.0, 0.02)
    # 3-particle mixed, equilateral-ish, rotating
    run("ABB_tri T15", [P("A", 1.5, 2.0, 0.2, 0.0), P("B", 7.5, 2.0, -0.2, 0.0), P("B", 4.5, 7.2, 0.0, -0.2)], 15.0, 0.02)
    run("AABB_sq T10", [P("A", 2.0, 2.0, 0.3, -0.3), P("A", 8.0, 2.0, 0.3, 0.3),
                        P("B", 8.0, 8.0, -0.3, 0.3), P("B", 2.0, 8.0, -0.3, -0.3)], 10.0, 0.01)
    run("AA_comove T10", [P("A", 5.0, 1.0, 0.6, 0.0), P("A", 5.0, 9.0, 0.6, 0.0)], 10.0, 0.01)
