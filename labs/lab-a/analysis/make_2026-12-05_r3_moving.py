"""Lab-a round 3, 2026-12-05: first moving-particle tests of the at-rest pair laws (research account).

Hypothesis under test (H-move): the pairwise central law used in P-0029 (A-A) and in the mass-aware
species fits (A-B, B-B) also governs particles that already have velocity. Concretely

    a_i = (q_i q_j K(r) / r^2.5) / m_i   along the separation, attractive for q_i q_j > 0,
    K(r) = piecewise-linear table of P-0029, q = {A 1, B 0.5}, m = {A 1, B 0.72}.

Nothing in the at-rest data fixes velocity dependence (drag, velocity-dependent force, or a
non-Galilean term would all be invisible at rest). This round asks the question with runs that
differ from each other only in their initial velocities.

Pre-registered rules (written before any data arrive):
  - Error budget: tracker noise 0.05 on positions gives RMSE/L about 0.005 for a correct model.
    Pass bar for one run: RMSE(pred, meas)/L <= 0.010.
  - Null: free flight (no pair force). Discrimination = RMSE(law, free flight)/L. A config counts as
    discriminating only if that is at least 0.010. Configs below 0.010 (AA_tangent, AB_moving,
    BB_approach, ABB_trio) are consistency checks only; a pass there does not confirm the law.
    Stronger layouts were tried and rejected: their predicted separation fell below 4.5.
  - Refutation: a config fails if two or more of its runs exceed 0.020 RMSE/L (2x the pass bar).
    One outlier run is treated as noise and needs its replicate to decide.
  - Mirrored runs (x -> 10 - x, vx -> -vx) test symmetry of the walls and the law.

Predictions are made here, in pure Python (math only), with the same RK4 and reflecting walls as
P-0029/model.py. Each config is checked in-domain (species in {A,B}, N <= 8, every initial pair
distance in [5, 9] with a 0.01 margin) and for predicted minimum separation above 4.5, where the
table is still trustworthy.

Run with:  python3 -I out/labs/lab-a/analysis/make_2026-12-05_r3_moving.py
"""
import json
import math
import os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT = os.path.join(ROOT, "out")
DATE, ROUND, LAB = "2026-12-05", "r3", "lab-a"
K_COST = 0.02
L = 10.0
P = 2.5
R_TAB = [5.0, 6.0, 7.0, 8.0, 9.0]
K_TAB = [17.834, 16.617, 15.121, 13.432, 11.624]
Q = {"A": 1.0, "B": 0.5}
M = {"A": 1.0, "B": 0.72}
H_INT = 0.002
DOMAIN_LO, DOMAIN_HI, MARGIN = 5.0, 9.0, 0.01
PASS_BAR, FAIL_BAR = 0.010, 0.020


def kf(r):
    """Piecewise-linear K(r), clamped at the table ends (np.interp semantics)."""
    if r <= R_TAB[0]:
        return K_TAB[0]
    if r >= R_TAB[-1]:
        return K_TAB[-1]
    for i in range(len(R_TAB) - 1):
        if R_TAB[i] <= r <= R_TAB[i + 1]:
            t = (r - R_TAB[i]) / (R_TAB[i + 1] - R_TAB[i])
            return K_TAB[i] + t * (K_TAB[i + 1] - K_TAB[i])
    raise AssertionError


def accel(pos, species, law=True):
    n = len(pos)
    a = [[0.0, 0.0] for _ in range(n)]
    if not law:
        return a
    for i in range(n):
        for j in range(i + 1, n):
            dx, dy = pos[j][0] - pos[i][0], pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy)
            g = Q[species[i]] * Q[species[j]]
            f = g * kf(r) / r ** P
            ux, uy = dx / r, dy / r
            a[i][0] += f * ux / M[species[i]]
            a[i][1] += f * uy / M[species[i]]
            a[j][0] -= f * ux / M[species[j]]
            a[j][1] -= f * uy / M[species[j]]
    return a


def step(pos, vel, species, h, law=True):
    def deriv(p, v):
        return v, accel(p, species, law)

    def add(p, v, s):
        return ([[p[i][k] + s * v[i][k] for k in range(2)] for i in range(len(p))],)

    k1p, k1v = deriv(pos, vel)
    p2 = [[pos[i][k] + h / 2 * k1p[i][k] for k in range(2)] for i in range(len(pos))]
    v2 = [[vel[i][k] + h / 2 * k1v[i][k] for k in range(2)] for i in range(len(pos))]
    k2p, k2v = deriv(p2, v2)
    p3 = [[pos[i][k] + h / 2 * k2p[i][k] for k in range(2)] for i in range(len(pos))]
    v3 = [[vel[i][k] + h / 2 * k2v[i][k] for k in range(2)] for i in range(len(pos))]
    k3p, k3v = deriv(p3, v3)
    p4 = [[pos[i][k] + h * k3p[i][k] for k in range(2)] for i in range(len(pos))]
    v4 = [[vel[i][k] + h * k3v[i][k] for k in range(2)] for i in range(len(pos))]
    k4p, k4v = deriv(p4, v4)
    newp, newv = [], []
    for i in range(len(pos)):
        pp, vv = [0.0, 0.0], [0.0, 0.0]
        for k in range(2):
            pp[k] = pos[i][k] + h / 6 * (k1p[i][k] + 2 * k2p[i][k] + 2 * k3p[i][k] + k4p[i][k])
            vv[k] = vel[i][k] + h / 6 * (k1v[i][k] + 2 * k2v[i][k] + 2 * k3v[i][k] + k4v[i][k])
            if pp[k] < 0.0:
                pp[k], vv[k] = -pp[k], -vv[k]
            elif pp[k] > L:
                pp[k], vv[k] = 2 * L - pp[k], -vv[k]
        newp.append(pp)
        newv.append(vv)
    return newp, newv


def simulate(parts, duration, dt, law=True):
    """Return list of (t, positions) at t = 0, dt, 2dt, ... duration."""
    species = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]
    vel = [list(map(float, p["vel"])) for p in parts]
    n_samp = int(round(duration / dt))
    out = [(0.0, [list(x) for x in pos])]
    t = 0.0
    for i in range(1, n_samp + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            h = min(H_INT, target - t)
            pos, vel = step(pos, vel, species, h, law)
            t += h
        t = target
        out.append((t, [list(x) for x in pos]))
    return out


def min_pair_sep(traj):
    best = float("inf")
    for _, pos in traj:
        for i in range(len(pos)):
            for j in range(i + 1, len(pos)):
                best = min(best, math.dist(pos[i], pos[j]))
    return best


def rmse_over_L(pred, meas):
    """RMSE over all particles and samples, divided by the chamber side (judge metric)."""
    s, n = 0.0, 0
    for (_, pp), (_, mm) in zip(pred, meas):
        for a, b in zip(pp, mm):
            s += (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
            n += 2
    return math.sqrt(s / n) / L


def part(sp, x, y, vx=0.0, vy=0.0):
    return {"species": sp, "pos": [float(x), float(y)], "vel": [float(vx), float(vy)]}


def mirror(parts):
    """x -> 10 - x and vx -> -vx (reflection symmetry of the chamber)."""
    return [{"species": p["species"], "pos": [L - p["pos"][0], p["pos"][1]],
             "vel": [-p["vel"][0], p["vel"][1]]} for p in parts]


def pair_dists(parts):
    out = []
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            out.append(math.dist(parts[i]["pos"], parts[j]["pos"]))
    return out


# ---- configurations: each is a moving-particle geometry, chosen to differ from the at-rest data -----
# Geometries chosen by a scan of predicted minimum separation (all >= 5.0 over the run, so the
# table stays in its trusted range; r0 in [5, 9] with margin). See notebook "Round 3 design".
CONFIGS = {
    # co-moving A-A pair, vertical separation 8, both moving +x at 0.6. Galilean test.
    "AA_comove": dict(
        parts=[part("A", 5.0, 1.0, 0.6, 0.0), part("A", 5.0, 9.0, 0.6, 0.0)], T=3.0, dt=0.01),
    # A moving toward a resting A, separation 8. Relative-velocity test.
    "AA_approach": dict(
        parts=[part("A", 1.0, 5.0, 0.5, 0.0), part("A", 9.0, 5.0, 0.0, 0.0)], T=3.0, dt=0.01),
    # off-axis A-A pair with different velocities, separation 7.21.
    "AA_offaxis": dict(
        parts=[part("A", 2.0, 2.0, 0.3, -0.2), part("A", 8.0, 6.0, -0.2, 0.0)], T=3.0, dt=0.01),
    # tangential A-A pair (velocities perpendicular to the line of centres), separation 7.
    "AA_tangent": dict(
        parts=[part("A", 2.0, 5.0, 0.0, 0.5), part("A", 9.0, 5.0, 0.0, -0.5)], T=2.0, dt=0.005),
    # A-B moving pair, separation 8.6. Mass-aware species test.
    "AB_moving": dict(
        parts=[part("A", 1.0, 2.0, 0.3, 0.3), part("B", 8.0, 7.0, -0.1, 0.1)], T=3.0, dt=0.01),
    # B-B approach, separation 8. Weak (K scale 0.35), a real displacement test.
    "BB_approach": dict(
        parts=[part("B", 1.0, 5.0, 0.6, 0.0), part("B", 9.0, 5.0, 0.0, 0.0)], T=3.0, dt=0.01),
    # three moving particles, mixed species (A, B, B), all in motion.
    "ABB_trio": dict(
        parts=[part("A", 1.0, 1.0, 0.3, 0.0), part("B", 8.0, 1.0, -0.3, 0.0),
               part("B", 4.5, 8.5, 0.0, -0.3)],
        T=2.0, dt=0.005),
    # four moving particles on a 6 x 6 square, rotating about its centre. A, A, B, B.
    "AABB_square": dict(
        parts=[part("A", 2.0, 2.0, 0.3, -0.3), part("A", 8.0, 2.0, 0.3, 0.3),
               part("B", 8.0, 8.0, -0.3, 0.3), part("B", 2.0, 8.0, -0.3, -0.3)],
        T=2.0, dt=0.005),
    # long co-moving A-A pair (T = 5, beyond the claim window). Duration check, research only.
    "AA_comove_T5": dict(
        parts=[part("A", 5.0, 1.0, 0.6, 0.0), part("A", 5.0, 9.0, 0.6, 0.0)], T=5.0, dt=0.01),
}


def cost(n, t):
    return 1.0 + K_COST * n * t


def check_config(name, cfg):
    parts = cfg["parts"]
    d = pair_dists(parts)
    problems = []
    if any(p["species"] not in Q for p in parts):
        problems.append("species outside A/B")
    if len(parts) > 8:
        problems.append("N > 8")
    if min(d) < DOMAIN_LO + MARGIN or max(d) > DOMAIN_HI - MARGIN:
        problems.append(f"initial pair distance {min(d):.3f}..{max(d):.3f} outside [5,9] with margin")
    for p in parts:
        x, y = p["pos"]
        if not (0.01 <= x <= L - 0.01 and 0.01 <= y <= L - 0.01):
            problems.append("start too near wall")
    traj = simulate(parts, cfg["T"], cfg["dt"], law=True)
    mps = min_pair_sep(traj)
    if mps < 4.5:
        problems.append(f"predicted min separation {mps:.3f} < 4.5 (table untrustworthy)")
    # wall check: any particle clamped by reflection within the run?
    return problems, mps, d


def make_request(idx, purpose, parts, T, dt):
    return {
        "request_id": f"{DATE}/{ROUND}/{LAB}/{idx:03d}",
        "lab": LAB,
        "account": "research",
        "purpose": purpose[:500],
        "setup": {
            "particles": parts,
            "duration": float(T),
            "sample_dt": float(dt),
        },
        "instruments": ["tracker"],
    }


def validate(req):
    """Minimal structural check against protocol/request.schema.json (no jsonschema installed)."""
    import re
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}/r\d+/lab-[a-z0-9-]+/\d{3}", req["request_id"])
    assert req["account"] in ("research", "review", "grant")
    s = req["setup"]
    assert 1 <= len(s["particles"]) <= 16
    for p in s["particles"]:
        assert re.fullmatch(r"[A-E]", p["species"])
        assert len(p["pos"]) == 2 and len(p["vel"]) == 2
    assert s["duration"] > 0 and s["sample_dt"] > 0
    assert s["duration"] / s["sample_dt"] <= 2000 + 1e-9
    assert req["instruments"] == ["tracker"]
    assert len(req["purpose"]) <= 500


def main():
    # ---- the run plan: each config twice, each config mirrored once, long T=5 pair twice, square twice --
    plan = []  # (config name, variant label, parts, T, dt)
    for name, cfg in CONFIGS.items():
        reps = 2 if name != "AA_comove_T5" else 2
        for r in range(reps):
            plan.append((name, f"rep{r + 1}", cfg["parts"], cfg["T"], cfg["dt"]))
        if name not in ("AA_comove_T5",):
            plan.append((name, "mirror", mirror(cfg["parts"]), cfg["T"], cfg["dt"]))

    # ---- checks and predictions -----------------------------------------------------------------------
    print("config checks (in domain, predicted min separation):")
    for name, cfg in CONFIGS.items():
        problems, mps, d = check_config(name, cfg)
        tag = "OK" if not problems else "; ".join(problems)
        print(f"  {name:14s} r0 {min(d):.3f}..{max(d):.3f}  pred min sep {mps:.3f}  "
              f"cost/run {cost(len(cfg['parts']), cfg['T']):.3f}  {tag}")

    total = 0.0
    reqs, pred_log = [], []
    for k, (name, variant, parts, T, dt) in enumerate(plan, start=1):
        cfg = CONFIGS[name]
        purpose = (
            f"Moving-particle test, config {name} ({variant}). Pre-registered H-move: pairwise law of "
            f"P-0029 (A-A) and mass-aware species law (A-B, B-B) with particles already in motion. "
            f"Pass if RMSE/L <= 0.010 vs prediction (free-flight null reported; config discriminates only "
            f"if law-vs-null >= 0.010). Tracker."
        )
        req = make_request(k, purpose, parts, T, dt)
        validate(req)
        reqs.append(req)
        total += cost(len(parts), T)
        pred = simulate(parts, T, dt, law=True)
        null = simulate(parts, T, dt, law=False)
        pred_log.append({
            "request_id": req["request_id"], "config": name, "variant": variant,
            "T": T, "dt": dt, "cost": round(cost(len(parts), T), 4),
            "pred_min_sep": round(min_pair_sep(pred), 4),
            "parts": parts,
            "pred_final": [[round(c, 5) for c in p] for p in pred[-1][1]],
            "null_final": [[round(c, 5) for c in p] for p in null[-1][1]],
        })

    print(f"\nplanned requests: {len(reqs)}   total research cost (k=0.02): {total:.2f} of 40.0")

    out_dir = os.path.join(OUT, "requests", DATE, ROUND, LAB)
    os.makedirs(out_dir, exist_ok=True)
    for req in reqs:
        idx = int(req["request_id"].rsplit("/", 1)[1])
        path = os.path.join(out_dir, f"{idx:03d}.json")
        with open(path, "w") as fh:
            json.dump(req, fh, indent=2)
            fh.write("\n")

    ana_dir = os.path.join(OUT, "labs", LAB, "analysis")
    os.makedirs(ana_dir, exist_ok=True)
    with open(os.path.join(ana_dir, "predictions_2026-12-05_r3_moving.json"), "w") as fh:
        json.dump({"plan": pred_log, "pass_bar": PASS_BAR, "fail_bar": FAIL_BAR}, fh, indent=2)
        fh.write("\n")
    for row in pred_log:
        print(f"  {row['request_id']} {row['config']:14s} {row['variant']:8s} T={row['T']} "
              f"pred_min_sep={row['pred_min_sep']}")


if __name__ == "__main__":
    main()
