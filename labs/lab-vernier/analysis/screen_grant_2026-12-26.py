"""Frozen-model timing screen for tonight's grant candidates (lab-vernier, 2026-12-26).
Usage: python3 -I screen_grant_2026-12-26.py <path-to-charge_mass_model.py>
Reports, per candidate, the min pair separation vs time under the frozen model (contact times only; not a score)."""
import sys, math, importlib.util

spec = importlib.util.spec_from_file_location("cmm", sys.argv[1])
cmm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cmm)


def tri(center, side, speed, species):
    # equilateral triangle, tangential (CCW) velocity about the centre
    R = side / math.sqrt(3)
    out = []
    for k, sp in enumerate(species):
        th = math.pi / 2 + 2 * math.pi * k / 3
        x, y = center[0] + R * math.cos(th), center[1] + R * math.sin(th)
        vx, vy = -speed * math.sin(th), speed * math.cos(th)
        out.append({"species": sp, "pos": [x, y], "vel": [vx, vy]})
    return out


def pair_min_sep(setup, T):
    # sample predicted positions and report min separation per pair vs time
    s = dict(setup)
    s["duration"] = T
    s["sample_dt"] = 0.05
    res = cmm.predict(s)
    return res


cands = {
    "tri3_ABC_side1.5_v0.2_T6": dict(particles=tri((5, 5), 1.5, 0.2, "ABC"), duration=6.0, sample_dt=0.01),
    "tri3_ABC_side1.2_v0.1_T3": dict(particles=tri((5, 5), 1.2, 0.1, "ABC"), duration=3.0, sample_dt=0.01),
    "tri3_ABC_side2.0_v0.2_T6": dict(particles=tri((5, 5), 2.0, 0.2, "ABC"), duration=6.0, sample_dt=0.01),
}
for name, setup in cands.items():
    res = cmm.predict(setup)
    print(name, type(res), (list(res.keys())[:5] if isinstance(res, dict) else len(res)))


def report(name, setup):
    res = cmm.predict(setup)
    T = setup["duration"]
    dt = T / (len(res) - 1)
    n = len(setup["particles"])
    first_below = {}
    worst = []
    for k, fr in enumerate(res):
        frame = [p["pos"] for p in fr["particles"]]
        t = k * dt
        for i in range(n):
            for j in range(i + 1, n):
                r = math.dist(frame[i], frame[j])
                for thr in (1.5, 1.2, 1.0):
                    key = (i, j, thr)
                    if r < thr and key not in first_below:
                        first_below[key] = t
        worst.append((t, min(math.dist(frame[i], frame[j]) for i in range(n) for j in range(i + 1, n))))
    print(name, "min sep over run:", round(min(w[1] for w in worst), 3))
    for key in sorted(first_below):
        print("   pair", key[0], key[1], "first r<", key[2], "at t", round(first_below[key], 2))
    if not first_below:
        print("   no pair below 1.5")


for name, setup in cands.items():
    report(name, setup)
