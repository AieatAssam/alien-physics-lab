"""Scan speeds for bound tangential orbits (A-A, A-B, B-B) at r0 = 7 over T = 30 under the law.
Bound = predicted min separation >= 5.2 and max separation <= 9.5 over the whole run.
Run: python3 -I out/labs/lab-a/analysis/scan_orbit_2026-12-06.py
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


def ext(traj, n):
    mn, mx = 1e9, 0.0
    for _, pos in traj:
        for i in range(n):
            for j in range(i + 1, n):
                d = math.dist(pos[i], pos[j])
                mn, mx = min(mn, d), max(mx, d)
    return mn, mx


def scan(label, sp1, sp2, r0=7.0):
    print(label)
    for v in [0.55 + 0.02 * k for k in range(0, 11)]:
        parts = [P(sp1, 5.5 - r0 / 2, 5.0, 0.0, v), P(sp2, 5.5 + r0 / 2, 5.0, 0.0, -v)]
        traj = m.simulate(parts, 30.0, 0.02, law=True)
        mn, mx = ext(traj, 2)
        flag = "BOUND" if mn >= 5.2 and mx <= 9.5 else ""
        print(f"  v={v:.2f} minsep {mn:.3f} maxsep {mx:.3f} {flag}")


scan("AA tangential orbit, r0=7", "A", "A")
scan("AB tangential, r0=7", "A", "B")
scan("BB tangential, r0=7", "B", "B")
