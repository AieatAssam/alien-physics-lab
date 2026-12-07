"""Lab-a round 3 (2026-12-07): design of attractive-pair orbit tests, inside the trusted window.

Why: P-0043 was falsified because attractive pairs (A-B, B-B) that start in [5, 9] can close below 5
during a run, and the judge checks only initial separations. The biggest untested gap in our law is
therefore MOVING attractive pairs over long durations, kept inside the window [5.2, 9.0] for the whole run.
Repulsive pairs (A-C, B-C) cannot be tested this way: they fly apart.

Pre-registered before any round-3 data exist (2026-12-07):
  pass: RMSE/L <= 0.010 per run against the P-0044 law (same K table, q_C -0.5, m_C 0.42).
  refuted: two or more runs in one config above 0.020.
  discrimination: law-vs-null (zero K) >= 0.010 for a config to count as a test.
  window: the predicted pair separation stays in [5.2, 9.0] over the whole run (checked here, before filing).
  A run that leaves the window is not filed.

Design: a pair placed about the chamber centre with total momentum zero, and a tangential relative speed
chosen by sweep so the predicted separation stays in the window for T = 10 with margin.
Output: prints the chosen configs; writes nothing to requests (the request files are written by
make_2026-12-07_r3.py after this design is read).
Run: python3 -I out/labs/lab-a/analysis/design_2026-12-07_r3.py
"""
import importlib.util
import math
import os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p44", os.path.join(ROOT, "papers/P-0044/model.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
K_TAB = m.K_TAB
LO, HI = 5.2, 9.0
SEP0 = 7.0
CENTRE = (5.0, 5.0)


def sim(species, pos, vel, T, dt, k_tab=K_TAB):
    m.K_TAB = k_tab
    p, v = [list(x) for x in pos], [list(x) for x in vel]
    seps = []
    t = 0.0
    n = int(round(T / dt))
    for i in range(1, n + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            h = min(m.H, target - t)
            p, v = m._step(p, v, species, h)
            t += h
        seps.append(math.dist(p[0], p[1]))
    m.K_TAB = K_TAB
    return seps


def pair_setup(sp1, sp2, vt):
    """Pair at SEP0 along x about CENTRE, relative tangential speed vt (along y), zero total momentum."""
    m1, m2 = m.M[sp1], m.M[sp2]
    r1 = SEP0 * m2 / (m1 + m2)
    r2 = SEP0 * m1 / (m1 + m2)
    pos = [[CENTRE[0] - r1, CENTRE[1]], [CENTRE[0] + r2, CENTRE[1]]]
    # relative velocity (v2 - v1) = (0, vt); momentum zero: m1 v1 + m2 v2 = 0
    v1 = [0.0, -vt * m2 / (m1 + m2)]
    v2 = [0.0, vt * m1 / (m1 + m2)]
    return pos, [v1, v2]


def window_ok(seps):
    return min(seps) >= LO and max(seps) <= HI


if __name__ == "__main__":
    T, dt = 10.0, 0.05
    results = {}
    for pair in [("A", "B"), ("B", "B"), ("C", "C")]:
        best = None
        for k in range(0, 61):
            vt = 0.02 * k
            pos, vel = pair_setup(pair[0], pair[1], vt)
            if any(not (0 < x < 10) for p in pos for x in p):
                continue
            seps = sim(list(pair), pos, vel, T, dt)
            if not window_ok(seps):
                continue
            margin = min(min(seps) - LO, HI - max(seps))
            if best is None or margin > best[1]:
                best = (vt, margin, min(seps), max(seps), pos, vel)
        results["".join(pair)] = best
        if best is None:
            print(pair, "no in-window orbit for T=10 in the sweep")
        else:
            vt, mg, smin, smax, pos, vel = best
            print(f"{''.join(pair)}: vt={vt:.2f} margin={mg:.3f} sep [{smin:.3f}, {smax:.3f}] "
                  f"pos={[[round(c,4) for c in p] for p in pos]} vel={[[round(c,4) for c in v] for v in vel]}")
    # Eccentric orbits: sweep r widely inside the window, with a margin of 0.3 at both ends.
    print("--- eccentric (wider r sweep, sep kept in [5.5, 8.8]) ---")
    eccentric = {}
    for pair in [("A", "B"), ("B", "B"), ("C", "C")]:
        best = None
        for k in range(0, 121):
            vt = 0.02 * k
            pos, vel = pair_setup(pair[0], pair[1], vt)
            if any(not (0 < x < 10) for p in pos for x in p):
                continue
            seps = sim(list(pair), pos, vel, T, dt)
            if min(seps) < 5.5 or max(seps) > 8.8:
                continue
            span = max(seps) - min(seps)
            if best is None or span > best[1]:
                best = (vt, span, min(seps), max(seps), pos, vel)
        eccentric["".join(pair)] = best
        if best is None:
            print(pair, "no eccentric in-window orbit")
        else:
            vt, sp_, smin, smax, pos, vel = best
            print(f"{''.join(pair)}: vt={vt:.2f} span={sp_:.3f} sep [{smin:.3f}, {smax:.3f}] "
                  f"pos={[[round(c,4) for c in p] for p in pos]} vel={[[round(c,4) for c in v] for v in vel]}")
    # Discrimination: zero-K null for each chosen orbit
    for label, table in [("circular", results), ("eccentric", eccentric)]:
        for key, best in table.items():
            if best is None:
                continue
            vt, mg, smin, smax, pos, vel = best
            null = sim([key[0], key[1]], pos, vel, T, dt, k_tab=(0.0,) * 5)
            print(label, key, "null-run sep range", round(min(null), 3), round(max(null), 3))
    # Sub-5 diagnostic probe (NOT a claim input): A-B pair closing head-on from 6 at low speed, T 4.
    probe_pos = [[3.0, 5.0], [9.0, 5.0]]
    probe_vel = [[0.3, 0.0], [-0.3, 0.0]]
    print("sub5 probe sep:", [round(x, 3) for x in sim(["A", "B"], probe_pos, probe_vel, 4.0, 0.05)][-5:])
