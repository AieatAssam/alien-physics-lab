"""Round 3 (2026-12-22) lab-c design. Stdlib only.

Writes research requests under out/requests/2026-12-22/r3/lab-c/.
Part A: 2-body knee scan (B-C, A-C at rest sep 1.25; A-B attractive at rest sep 1.25).
Part B: exam-shaped clean crowds (4 and 8 moving mixed-species particles). A layout is
        accepted only if the current stdlib pair law (P-0036 form, flat K below 5, clamp
        r>=0.5 in force magnitude) predicts that NO pair comes closer than 1.6 over the
        whole run. This keeps post-contact (non-deterministic) motion out of the test.
"""
import json, math, os, random, sys

L = 10.0
R_TAB = [5.0, 6.0, 7.0, 8.0, 9.0]
K_TAB = [17.834, 16.617, 15.121, 13.432, 11.624]
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-22/r3/lab-c"
RID = "2026-12-22/r3/lab-c/{:03d}"
CLEAN_MIN_SEP = 1.6


def K(r):
    if r <= R_TAB[0]:
        return K_TAB[0]
    if r >= R_TAB[-1]:
        return K_TAB[-1]
    for i in range(len(R_TAB) - 1):
        if R_TAB[i] <= r <= R_TAB[i + 1]:
            f = (r - R_TAB[i]) / (R_TAB[i + 1] - R_TAB[i])
            return K_TAB[i] + f * (K_TAB[i + 1] - K_TAB[i])


def accel(pos, sp):
    n = len(pos)
    acc = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = pos[j][0] - pos[i][0]
            dy = pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy)
            rr = max(r, 0.5)
            f = Q[sp[i]] * Q[sp[j]] * K(rr) / rr ** 2.5
            ux, uy = dx / r, dy / r
            acc[i][0] += f * ux / M[sp[i]]
            acc[i][1] += f * uy / M[sp[i]]
            acc[j][0] -= f * ux / M[sp[j]]
            acc[j][1] -= f * uy / M[sp[j]]
    return acc


def step(pos, vel, h, sp):
    n = len(pos)

    def add(a, b, s):
        return [[a[k][c] + s * b[k][c] for c in range(2)] for k in range(n)]

    a1 = accel(pos, sp)
    p2 = add(pos, vel, h / 2); v2 = add(vel, a1, h / 2); a2 = accel(p2, sp)
    p3 = add(pos, v2, h / 2); v3 = add(vel, a2, h / 2); a3 = accel(p3, sp)
    p4 = add(pos, v3, h); v4 = add(vel, a3, h); a4 = accel(p4, sp)
    pos = [[pos[k][c] + h / 6 * (vel[k][c] + 2 * v2[k][c] + 2 * v3[k][c] + v4[k][c]) for c in range(2)] for k in range(n)]
    vel = [[vel[k][c] + h / 6 * (a1[k][c] + 2 * a2[k][c] + 2 * a3[k][c] + a4[k][c]) for c in range(2)] for k in range(n)]
    for k in range(n):
        for c in range(2):
            if pos[k][c] < 0:
                pos[k][c] = -pos[k][c]; vel[k][c] = -vel[k][c]
            elif pos[k][c] > L:
                pos[k][c] = 2 * L - pos[k][c]; vel[k][c] = -vel[k][c]
    return pos, vel


def min_sep_over_run(parts, T, sample_dt, h=0.002, stop_below=None):
    """Minimum pairwise distance over the run, sampled at output times (model).
    Returns early once the minimum drops below stop_below (screening speed-up)."""
    sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]
    vel = [list(map(float, p["vel"])) for p in parts]
    n = len(parts)
    worst = min(math.dist(pos[a], pos[b]) for a in range(n) for b in range(a + 1, n))
    t = 0.0
    n_s = int(round(T / sample_dt))
    for i in range(1, n_s + 1):
        target = i * sample_dt
        while t < target - 1e-12:
            hh = min(h, target - t)
            pos, vel = step(pos, vel, hh, sp)
            t += hh
        for a in range(n):
            for b in range(a + 1, n):
                worst = min(worst, math.dist(pos[a], pos[b]))
        if stop_below is not None and worst < stop_below:
            return worst
    return worst


def make_request(idx, purpose, parts, T, dt):
    req = {
        "request_id": RID.format(idx),
        "lab": "lab-c",
        "account": "research",
        "purpose": purpose,
        "setup": {
            "particles": [
                {"species": p["species"], "pos": [round(p["pos"][0], 4), round(p["pos"][1], 4)],
                 "vel": [round(p["vel"][0], 4), round(p["vel"][1], 4)]}
                for p in parts
            ],
            "duration": T,
            "sample_dt": dt,
        },
        "instruments": ["tracker"],
    }
    return req


def min_pair_dist(parts):
    return min(math.dist(parts[a]["pos"], parts[b]["pos"]) for a in range(len(parts)) for b in range(a + 1, len(parts)))


def find_clean_layout(rng, n, T, dt, species_mix, tries=400):
    for _ in range(tries):
        parts = []
        ok = True
        for k in range(n):
            placed = False
            for _ in range(200):
                x = rng.uniform(1.0, 9.0); y = rng.uniform(1.0, 9.0)
                if all(math.dist((x, y), p["pos"]) >= 2.0 for p in parts):
                    placed = True
                    break
            if not placed:
                ok = False
                break
            sp = species_mix[k % len(species_mix)]
            sp = sp if rng.random() < 0.7 else rng.choice(["A", "B", "C"])
            speed = rng.uniform(0.0, 0.3)
            th = rng.uniform(0, 2 * math.pi)
            parts.append({"species": sp, "pos": [x, y], "vel": [speed * math.cos(th), speed * math.sin(th)]})
        if not ok:
            continue
        if len({p["species"] for p in parts}) < 3:
            continue
        ms = min_sep_over_run(parts, T, dt, stop_below=CLEAN_MIN_SEP)
        if ms >= CLEAN_MIN_SEP:
            return parts, ms
    return None, None


def main():
    os.makedirs(OUT, exist_ok=True)
    reqs = []

    # Part A: knee scan (pre-registered bars in notebook).
    reqs.append(make_request(
        1,
        "Round-3 knee scan. B-C repulsive pair at rest, separation 1.25, T 1.0, dt 0.01. "
        "Bars (t<=1 RMSE/L vs stdlib P-0036 pair law): <=0.01 flat K holds at r 1.25 for B-C; >=0.03 deficit above 1.25. "
        "Brackets 001 (1.5, 0.0097) and 002 (1.0, 0.0212).",
        [{"species": "B", "pos": [4.375, 5.0], "vel": [0.0, 0.0]},
         {"species": "C", "pos": [5.625, 5.0], "vel": [0.0, 0.0]}],
        1.0, 0.01))
    reqs.append(make_request(
        2,
        "Round-3 knee scan. A-C repulsive pair at rest, separation 1.25, T 1.0, dt 0.01. "
        "Bars (t<=1 RMSE/L): <=0.01 flat K holds at r 1.25 for A-C; >=0.03 deficit above 1.25. "
        "A-C has failed at 1.0 (2026-12-21/r3/002 at 0.6, 001 at 1.0 scored 0.028).",
        [{"species": "A", "pos": [4.375, 5.0], "vel": [0.0, 0.0]},
         {"species": "C", "pos": [5.625, 5.0], "vel": [0.0, 0.0]}],
        1.0, 0.01))
    reqs.append(make_request(
        3,
        "Round-3 knee scan. A-B attractive pair at rest, separation 1.25, T 0.5, dt 0.01. "
        "Pre-contact window t<=0.3 (pair collapses to contact near t 0.4 in model). "
        "Bars (RMSE/L at t<=0.3): <=0.01 attractive short-range term holds at 1.25; >=0.03 attractive term off or wrong at 1.25.",
        [{"species": "A", "pos": [4.375, 5.0], "vel": [0.0, 0.0]},
         {"species": "B", "pos": [5.625, 5.0], "vel": [0.0, 0.0]}],
        0.5, 0.01))

    # Part B: exam-shaped clean crowds, chosen by the model's own no-contact prediction.
    rng = random.Random(20261222)
    layouts = []
    p4, ms4 = find_clean_layout(rng, 4, 10.0, 0.05, ["A", "B", "C"])
    if p4:
        layouts.append(("4-body mixed moving, clean by prediction (min predicted pair sep %.2f over T 10)" % ms4, p4, 10.0, 0.05))
    p8a, ms8a = find_clean_layout(rng, 8, 2.0, 0.05, ["A", "B", "C"], tries=3000)
    if p8a:
        layouts.append(("8-body mixed moving, clean by prediction (min predicted pair sep %.2f over T 2)" % ms8a, p8a, 2.0, 0.05))
    p8b, ms8b = find_clean_layout(rng, 8, 2.0, 0.05, ["B", "C", "A"], tries=3000)
    if p8b:
        layouts.append(("8-body mixed moving, clean by prediction (min predicted pair sep %.2f over T 2)" % ms8b, p8b, 2.0, 0.05))

    idx = 4
    for label, parts, T, dt in layouts:
        reqs.append(make_request(
            idx,
            "Round-3 exam-shaped crowd. " + label + ". Pre-registered: t<=1.5 RMSE/L <= 0.012 supports pre-contact law "
            "for moving mixed species; t<=10 RMSE/L <= 0.03 supports; >= 0.05 falsifies at the claimed domain. Tracker only.",
            parts, T, dt))
        idx += 1

    for r in reqs:
        path = os.path.join(OUT, r["request_id"].split("/")[-1] + ".json")
        with open(path, "w") as f:
            json.dump(r, f, indent=2)
        cost = 1 + 0.02 * len(r["setup"]["particles"]) * r["setup"]["duration"]
        print(path, "N", len(r["setup"]["particles"]), "T", r["setup"]["duration"], "cost %.2f" % cost)


if __name__ == "__main__":
    main()
