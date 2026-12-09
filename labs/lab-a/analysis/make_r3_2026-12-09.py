"""Round 3 (2026-12-09) lab-a requests: B-B pairs for the B-only claim (P-0045).

Question: does the B-B pair law hold for moving, non-circular pairs at T = 30 across r0 in [7, 9],
and at r0 = 8 (the untested gap between the passing 7 and 8.5 runs)?

Budget: 18.0 credits left today (research 40, 22.0 used in round 2). Each run is 1 + 0.02 * 2 * 30 = 2.2.
Eight runs = 17.6. File order is priority order (budget is rejected in file order).

Velocity convention (equal-mass B-B pair, centre of mass at rest):
  particle 0 at (5 - r0/2, 5) with vel (a, b); particle 1 at (5 + r0/2, 5) with vel (-a, -b).
  Relative velocity = (-2a, -2b). Circular: a = 0, b = v_c / 2 with v_c = sqrt(c K(r0) / r0^1.5),
  c = 2 q_B^2 / m_B = 0.6944 (checked against 2026-12-08 r3 005, v_rel 0.7530 at r0 = 7).
  Eccentric (mild): tangential relative speed 1.02-1.05 v_c and inward radial relative speed 0.06 (a = 0.03).
A 0.9 v_c design was rejected: its screened pericentre fell to 2.2, outside the claim region.

Screen: integrate the P-0044 law for each design and print the min and max pair separation over the run.
Run: python3 -I out/labs/lab-a/analysis/make_r3_2026-12-09.py
"""
import importlib.util
import json
import math
import os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
DAY, RND, LAB = "2026-12-09", 3, "lab-a"
OUT_DIR = os.path.join(ROOT, f"out/requests/{DAY}/r{RND}/{LAB}")

spec = importlib.util.spec_from_file_location("p44", os.path.join(ROOT, "papers/P-0044/model.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
K = m.K_TAB
C_BB = 2 * m.Q["B"] ** 2 / m.M["B"]  # 0.6944


def k_of(r):
    return m._k(r)


def vc(r0):
    return math.sqrt(C_BB * k_of(r0) / r0 ** 1.5)


def design(r0, a, b_frac):
    b = b_frac * vc(r0) / 2.0
    pos = [[5.0 - r0 / 2, 5.0], [5.0 + r0 / 2, 5.0]]
    vel = [[a, b], [-a, -b]]
    return pos, vel


def screen(pos, vel, dur=30.0, dt=0.05):
    species = ["B", "B"]
    p, v = [list(x) for x in pos], [list(x) for x in vel]
    lo, hi = math.dist(p[0], p[1]), math.dist(p[0], p[1])
    t = 0.0
    n = int(round(dur / dt))
    for i in range(1, n + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            h = min(m.H, target - t)
            p, v = m._step(p, v, species, h)
            t += h
        d = math.dist(p[0], p[1])
        lo, hi = min(lo, d), max(hi, d)
    return lo, hi


def request(idx, pos, vel, purpose):
    return {
        "request_id": f"{DAY}/r{RND}/{LAB}/{idx:03d}",
        "lab": LAB,
        "account": "research",
        "purpose": purpose,
        "setup": {
            "particles": [
                {"species": "B", "pos": [round(pos[0][0], 6), round(pos[0][1], 6)],
                 "vel": [round(vel[0][0], 6), round(vel[0][1], 6)]},
                {"species": "B", "pos": [round(pos[1][0], 6), round(pos[1][1], 6)],
                 "vel": [round(vel[1][0], 6), round(vel[1][1], 6)]},
            ],
            "duration": 30.0,
            "sample_dt": 0.05,
        },
        "instruments": ["tracker"],
    }


PLAN = [
    # (label, r0, a, b_frac, repeat)
    ("BB_ecc_r7_T30", 7.0, 0.03, 1.05, False),
    ("BB_ecc_r7_T30_rep", 7.0, 0.03, 1.05, True),
    ("BB_ecc_r8_T30", 8.0, 0.03, 1.02, False),
    ("BB_ecc_r8_T30_rep", 8.0, 0.03, 1.02, True),
    ("BB_ecc_r9_T30", 9.0, 0.03, 1.02, False),
    ("BB_ecc_r9_T30_rep", 9.0, 0.03, 1.02, True),
    ("BB_circ_r8_T30", 8.0, 0.0, 1.0, False),
    ("BB_circ_r8_T30_rep", 8.0, 0.0, 1.0, True),
]


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    total = 0.0
    for idx, (label, r0, a, bf, rep) in enumerate(PLAN, start=1):
        pos, vel = design(r0, a, bf)
        lo, hi = screen(pos, vel)
        d0 = math.dist(pos[0], pos[1])
        purpose = (
            f"[{label}] B-B pair, r0={r0}, relative velocity ({-2*a:.3f}, {-bf*vc(r0):.4f}), "
            f"T=30, tracker only. {'Exact repeat of the ' + label[:-4] + ' run. ' if rep else ''}"
            f"{'Circular control' if a == 0 else 'Mild eccentric orbit'} at T=30 (moving pair; the claim's velocity regime is only tested for circular and mild eccentric orbits). "
            f"Pre-registered: law RMSE/L <= 0.010 over 30 units and zero-K null >= 0.010 worse. "
            f"Screen (P-0044 law): separation {lo:.2f} to {hi:.2f}."
        )
        req = request(idx, pos, vel, purpose[:500])
        assert math.isclose(d0, r0, abs_tol=1e-9)
        path = os.path.join(OUT_DIR, f"{idx:03d}.json")
        with open(path, "w") as f:
            json.dump(req, f, indent=2)
            f.write("\n")
        cost = 1 + 0.02 * 2 * 30.0
        total += cost
        print(f"{idx:03d} {label:20s} r0={r0} a={a} bf={bf}  screen sep {lo:.3f}..{hi:.3f}  cost {cost:.1f}")
    print(f"total cost {total:.1f} of 18.0 remaining")


if __name__ == "__main__":
    main()
