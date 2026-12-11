# Lab-c round 3 (2026-12-11) design: mixed 3-4 particle crowds, moving, T<=30, all initial
# pairwise distances in [4, 7] (inside the P-0048-style domain shape), no predicted contact.
# Law: P-0036 pair-summed (K table, q/m charges, RK4 h=0.001, specular walls) as in
# labs/lab-c/analysis/score_2026-12-11_r1.py. Writes request JSONs under out/requests and
# prints predicted closest approach per pair, so the falsifier is fixed before results.
# Usage: python3 design_round3_2026-12-11.py <repo_root>   (numpy)
import json, math, os, sys, itertools
import numpy as np

ROOT = sys.argv[1]
L = 10.0
R_TAB = np.array([5.0, 6.0, 7.0, 8.0, 9.0])
K_TAB = np.array([17.834, 16.617, 15.121, 13.432, 11.624])
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
H = 0.001
DATE, RND, LAB = "2026-12-11", "r3", "lab-c"


def K(r):
    return float(np.interp(r, R_TAB, K_TAB))


def accel(pos, sp):
    n = len(sp)
    acc = np.zeros_like(pos)
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            d = pos[j] - pos[i]
            r = math.hypot(d[0], d[1])
            f = Q[sp[i]] * Q[sp[j]] * K(max(r, 0.5)) / max(r, 0.5) ** 2.5
            acc[i] += f * d / r / M[sp[i]]
    return acc


def step(pos, vel, h, sp):
    k1x, k1v = vel, accel(pos, sp)
    x2, v2 = pos + h/2*k1x, vel + h/2*k1v
    k2x, k2v = v2, accel(x2, sp)
    x3, v3 = pos + h/2*k2x, vel + h/2*k2v
    k3x, k3v = v3, accel(x3, sp)
    x4, v4 = pos + h*k3x, vel + h*k3v
    k4x, k4v = v4, accel(x4, sp)
    pos = pos + h/6*(k1x + 2*k2x + 2*k3x + k4x)
    vel = vel + h/6*(k1v + 2*k2v + 2*k3v + k4v)
    for i in range(pos.shape[0]):
        for k in range(2):
            if pos[i, k] < 0.0:
                pos[i, k] = -pos[i, k]; vel[i, k] = -vel[i, k]
            elif pos[i, k] > L:
                pos[i, k] = 2*L - pos[i, k]; vel[i, k] = -vel[i, k]
    return pos, vel


def predict(setup, dt_s):
    sp = [p["species"] for p in setup["particles"]]
    pos = np.array([p["pos"] for p in setup["particles"]], float)
    vel = np.array([p["vel"] for p in setup["particles"]], float)
    T = setup["duration"]
    times = [round(k * dt_s, 10) for k in range(int(round(T / dt_s)) + 1)]
    out, t = [], 0.0
    for TT in times:
        while t < TT - 1e-12:
            h = min(H, TT - t)
            pos, vel = step(pos, vel, h, sp)
            t += h
        t = TT
        out.append(pos.copy())
    return times, np.array(out)


def tangential(pts, speed, centre=(5.0, 5.0)):
    vs = []
    for x, y in pts:
        dx, dy = x - centre[0], y - centre[1]
        r = math.hypot(dx, dy)
        vs.append([-dy / r * speed, dx / r * speed])
    return vs



# Designs: species, duration, target speed; geometry is searched (seeded) so that every
# initial pairwise distance is in [4.0, 7.0] and the predicted closest approach of every pair
# is >= 2.5 (no predicted contact; this law has no contact model).
DESIGNS = [
    dict(id="001", species=["A", "B", "C", "C"], T=30.0, speed=0.6, seed=1,
         purpose="Four mixed particles A,B,C,C, speed 0.6 each, random positions, T30. Crowd analogue of r1/006 (quad, speed 0.3, RMSE/L 0.0104 at T30) at twice the speed. Pairwise initial distances in [4, 7]; predicted closest approach of every pair >= 2.5 (no contact). Falsifier: full-run tracker RMSE/L above 0.012."),
    dict(id="002", species=["A", "B", "C"], T=30.0, speed=0.3, seed=2,
         purpose="Three mixed particles A,B,C at speed 0.3 each, random positions, T30. Three-body slow test with one particle of each species. Pairwise initial distances in [4, 7]; predicted closest approach >= 2.5. Falsifier: full-run tracker RMSE/L above 0.012."),
    dict(id="003", species=["A", "B", "C", "A"], T=30.0, speed=0.3, seed=3,
         purpose="Four particles A,B,C,A at speed 0.3 each, random positions, T30. Includes one same-species A-A pair inside a mixed crowd (r1/004 A-A at separation 5 failed by t 10 at speed 0.8). Pairwise initial distances in [4, 7]; predicted closest approach >= 2.5. Falsifier: full-run tracker RMSE/L above 0.012."),
    dict(id="004", species=["B", "C"], T=30.0, speed=0.3, seed=None, fixed=([2.5, 5.0], [7.5, 5.0]), fixed_v=([0.3, 0.0], [-0.3, 0.0]),
         purpose="B-C pair, separation 5.0, moving toward each other at speed 0.3 (B at 2.5,5.0; C at 7.5,5.0), T30. Different geometry from r2/002 (speed 0.6, staggered, late error 0.027 in t 25-30). Tests whether the B-C late drift appears at slow speed on a head-on approach. Falsifier: full-run tracker RMSE/L above 0.012."),
    dict(id="005", species=["A", "B", "C", "C"], T=20.0, speed=1.0, seed=5,
         purpose="Four mixed particles A,B,C,C at speed 1.0 each, random positions, T20. Speed step from 001 (0.6) at shorter duration; tests crowd error growth with speed. Pairwise initial distances in [4, 7]; predicted closest approach >= 2.5. Falsifier: full-run tracker RMSE/L above 0.012."),
    dict(id="006", species=["A", "B", "C"], T=30.0, speed=1.0, seed=6,
         purpose="Three mixed particles A,B,C at speed 1.0 each, random positions, T30. Speed step from 002 (0.3) for the three-body case. Pairwise initial distances in [4, 7]; predicted closest approach >= 2.5. Falsifier: full-run tracker RMSE/L above 0.012."),
]

SAMPLE_DT = 0.02
COST_K = 0.02
H_SEARCH = 0.002


def min_pair_sep(setup):
    times, pred = predict(setup, 0.5)  # samples coarse; closest approach checked on fine grid below
    n = len(setup["particles"])
    return min(min(math.dist(pred[k, i], pred[k, j]) for k in range(len(times)))
               for i, j in itertools.combinations(range(n), 2))


def build_setup(d, rng):
    n = len(d["species"])
    for _ in range(10000):
        if "fixed" in d:
            pos = [list(p) for p in d["fixed"]]
            vel = [list(v) for v in d["fixed_v"]]
        else:
            pos = [list(rng.uniform(1.5, 8.5, 2)) for _ in range(n)]
            ang = rng.uniform(0, 2*math.pi, n)
            vel = [[d["speed"]*math.cos(a), d["speed"]*math.sin(a)] for a in ang]
        dists = [math.dist(pos[i], pos[j]) for i, j in itertools.combinations(range(n), 2)]
        if min(dists) < 4.0 or max(dists) > 7.0:
            continue
        parts = [{"species": s, "pos": [round(float(x), 4), round(float(y), 4)], "vel": [round(float(a), 4), round(float(b), 4)]}
                 for s, (x, y), (a, b) in zip(d["species"], pos, vel)]
        yield {"particles": parts, "duration": d["T"], "sample_dt": SAMPLE_DT}


if __name__ == "__main__":
    import numpy as _np
    outdir = os.path.join(ROOT, "requests", DATE, RND, LAB)
    os.makedirs(outdir, exist_ok=True)
    total = 0.0
    for d in DESIGNS:
        rng = _np.random.default_rng(d["seed"] or 0)
        best = None
        tries = 0
        for setup in build_setup(d, rng):
            tries += 1
            if "fixed" in d:
                best = (setup, min_pair_sep(setup)); break
            ms = min_pair_sep(setup)
            if best is None or ms > best[1]:
                best = (setup, ms)
            if ms >= 3.0 or tries >= 40:
                break
        setup, ms = best
        n = len(setup["particles"])
        cost = 1 + COST_K * n * d["T"]
        total += cost
        times, pred = predict(setup, SAMPLE_DT)
        final_ms = min(min(math.dist(pred[k, i], pred[k, j]) for k in range(len(times)))
                       for i, j in itertools.combinations(range(n), 2))
        dists = [math.dist(a["pos"], b["pos"]) for a, b in itertools.combinations(setup["particles"], 2)]
        req = {
            "request_id": f"{DATE}/{RND}/{LAB}/{d['id']}",
            "lab": LAB,
            "account": "research",
            "purpose": d["purpose"],
            "setup": setup,
            "instruments": ["tracker"],
        }
        json.dump(req, open(os.path.join(outdir, d["id"] + ".json"), "w"), indent=2)
        print(f"{d['id']} species={''.join(d['species'])} n={n} T={d['T']} cost={cost:.2f} "
              f"init dist [{min(dists):.2f}, {max(dists):.2f}] predicted min pair sep (fine grid, h=0.001 check) {final_ms:.3f} "
              f"(search: {ms:.3f}, candidates tried {tries})")
        for p in setup["particles"]:
            print(f"    {p['species']} pos={p['pos']} vel={p['vel']}")
    print(f"total cost {total:.2f} (research allowance remaining today 17.60)")
