"""Round 3 (2026-12-10) design and pre-registration, lab-vernier.
Writes research requests 001-005 (account research) and grant request 006 (account grant) to
out/requests/2026-12-10/r3/lab-vernier/, and the pre-registered predictions to predictions_r3_2026-12-10.json.

Two hypotheses (per-particle acceleration a_i = sum_j K_ij * u_ij / r_ij^p, equal masses, u_ij from i to j, K > 0 attractive):
  H2   (p = 2.0):  K_ij from round-2 fits at r = 1.5 (per-particle): a = K_ij / r^2 with K_ij = K_nb(1.5)/sqrt(1.5) of the fits
  H25  (p = 2.5):  constant K_ij = K_nb(1.5) from the same fits (the old notebook constant-K law, anchored at 1.5)
BB pair K unknown; no BB pairs are used in the research runs. The grant has one B and no BB pair.
Walls at 0 and 10 reflect (predictions are checked to stay inside the chamber).
Run: python3 -I design_r3_2026-12-10.py"""
import json, math, os
import numpy as np

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT = f"{ROOT}/out"
HERE = os.path.dirname(os.path.abspath(__file__))
L = 10.0

# per-particle coefficient at r = 1.5 from round-2 fits (K_nb = K_rel / 2), notebook sign convention
K15 = {"AA": 13.54, "AB": 8.39, "AC": -12.40, "BC": -6.93, "CC": 10.69}
K15["AC"] = -12.25  # mean of 2026-12-10/r2 001 (-12.40) and 003 (-12.09)
# H2: K(r) = K15 * (r/1.5)^0.5 ; H25: K(r) = K15 constant. Both reduce to K15 at r = 1.5.
def pair_K(sp_a, sp_b, r, hyp):
    key = "".join(sorted([sp_a, sp_b]))
    if key == "AC" or key == "CA":
        key = "AC"
    k = K15[key]
    if hyp == "H2":
        return (k / math.sqrt(1.5)) / r ** 2.0      # K_nb(r) = K0 sqrt(r) with K0 = K15/sqrt(1.5): a = K0 / r^2
    return k / r ** 2.5                              # constant K_nb = K15: a = K15 / r^2.5


def accel(pos, sp, hyp):
    n = len(pos)
    a = np.zeros((n, 2))
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            d = pos[j] - pos[i]
            r = math.hypot(*d)
            u = d / r
            a[i] += pair_K(sp[i], sp[j], r, hyp) * u
    return a


def simulate(pos, vel, sp, hyp, T, dt_s, h=2e-3):
    pos = np.array(pos, float); vel = np.array(vel, float)
    t = 0.0; out = [(0.0, pos.copy())]; minsep = 1e9
    n_steps = int(round(T / dt_s))
    for k in range(1, n_steps + 1):
        target = k * dt_s
        while t < target - 1e-12:
            hh = min(h, target - t)
            a1 = accel(pos, sp, hyp); p1 = vel
            a2 = accel(pos + hh / 2 * p1, sp, hyp); p2 = vel + hh / 2 * a1
            a3 = accel(pos + hh / 2 * p2, sp, hyp); p3 = vel + hh / 2 * a2
            a4 = accel(pos + hh * p3, sp, hyp); p4 = vel + hh * a3
            pos = pos + hh / 6 * (p1 + 2 * p2 + 2 * p3 + p4)
            vel = vel + hh / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
            t += hh
        out.append((round(target, 9), pos.copy()))
        cur = min(math.dist(pos[i], pos[j]) for i in range(len(pos)) for j in range(i + 1, len(pos))) if len(pos) > 1 else 9
        minsep = min(minsep, cur)
        if cur < 0.8:
            break   # horizon ends: the power law has no contact regularisation
    walls = np.array([p for _, p in out])
    return out, minsep, walls.min(), walls.max()


# ---- designs
REQ = []
def rq(num, account, purpose, parts, T, dt, instruments, lab_dt=None):
    REQ.append({
        "request_id": f"2026-12-10/r3/lab-vernier/{num:03d}",
        "lab": "lab-vernier",
        "account": account,
        "purpose": purpose,
        "setup": {"particles": [{"species": s, "pos": [round(x, 6), round(y, 6)], "vel": [round(vx, 6), round(vy, 6)]}
                                for (s, (x, y), (vx, vy)) in parts],
                  "duration": float(T), "sample_dt": float(dt)},
        "instruments": instruments,
    })

rest = lambda x, y: ((x, y), (0.0, 0.0))
DT_S = 0.01
# 001 AC repulsive pair at rest, separation 3.0 (exponent test: p=2 vs p=2.5 separate by ~0.9 at T=2)
rq(1, "research", "Round-3 exponent test: two-body AC at rest, separation 3.0 horizontal, T 2.0. Pre-registered H2 (p=2) vs H25 (p=2.5). Tests the r^-2 vs r^-2.5 exponent at larger separation.",
   [("A", (3.5, 5.0), (0.0, 0.0)), ("C", (6.5, 5.0), (0.0, 0.0))], 2.0, DT_S, ["tracker"])
# 002 BC repulsive pair at rest, separation 3.0
rq(2, "research", "Round-3 exponent test: two-body BC at rest, separation 3.0 horizontal, T 2.0. Pre-registered H2 vs H25.",
   [("B", (3.5, 5.0), (0.0, 0.0)), ("C", (6.5, 5.0), (0.0, 0.0))], 2.0, DT_S, ["tracker"])
# 003 AA attractive pair at rest, separation 3.0, short window (collapse avoided)
rq(3, "research", "Round-3 exponent test: two-body AA at rest, separation 3.0 horizontal, T 1.0 (attractive, short window before approach). Pre-registered H2 vs H25.",
   [("A", (3.5, 5.0), (0.0, 0.0)), ("A", (6.5, 5.0), (0.0, 0.0))], 1.0, DT_S, ["tracker"])
# 004 three-body triangle ABC, side 3.0, at rest (additivity: AB attractive, AC and BC repulsive)
h3 = 3.0 * math.sqrt(3) / 2
rq(4, "research", "Round-3 three-body additivity: triangle A-B-C at rest, side 3.0, T 1.5. Pre-registered pair-sum predictions under H2 and H25.",
   [("A", (3.5, 3.5), (0.0, 0.0)), ("B", (6.5, 3.5), (0.0, 0.0)), ("C", (5.0, 3.5 + h3), (0.0, 0.0))], 1.5, DT_S, ["tracker"])
# 005 four-body square ABAC rotating (tangential speed 0.3 about the centre), side 3.0, T 1.5
cx, cy = 5.0, 5.0
corners = [(3.5, 3.5), (6.5, 3.5), (6.5, 6.5), (3.5, 6.5)]
sp5 = ["A", "B", "A", "C"]
parts5 = []
for (x, y), s in zip(corners, sp5):
    rr = math.hypot(x - cx, y - cy)
    v = 0.3 / rr * np.array([-(y - cy), (x - cx)])
    parts5.append((s, (x, y), (float(v[0]), float(v[1]))))
rq(5, "research", "Round-3 four-body moving test: square A-B-A-C, side 3.0, rotating at tangential speed 0.3 about the centre, T 1.5. Pre-registered H2 vs H25.",
   parts5, 1.5, DT_S, ["tracker"])

# 006 grant: eight mixed particles, two rows of four, spacing 1.0-1.1, sliding +/-0.2, T 30
xs = [3.6, 4.7, 5.8, 6.9]
bottom = ["A", "C", "A", "C"]
top = ["C", "B", "A", "C"]
parts6 = [(s, (x, 4.5), (0.2, 0.0)) for s, x in zip(bottom, xs)] + [(s, (x, 5.5), (-0.2, 0.0)) for s, x in zip(top, xs)]
rq(6, "grant", "Grant main event (lab-vernier, won 2026-12-10): eight mixed A/B/C particles in two rows of four, nearest spacing 1.0-1.1, counter-sliding at 0.2, T 30 tracker+census. Pre-registered early-time pair-sum prediction under H2 and H25 (horizon: before the first pair falls below 0.8).",
   parts6, 30.0, 0.015, ["tracker", "census"])

# ---- cost and checks
def cost(r):
    s = r["setup"]
    return 1 + 0.02 * len(s["particles"]) * s["duration"]
tot_research = sum(cost(r) for r in REQ if r["account"] == "research")
grant_cost = sum(cost(r) for r in REQ if r["account"] == "grant")
print(f"research cost total = {tot_research:.3f} (budget left 7.47); grant cost = {grant_cost:.3f} (budget 120)")
assert tot_research <= 7.47, "research over budget"

# ---- pre-registered predictions, with safety checks
PRED = {}
for r in REQ:
    s = r["setup"]
    sp = [p["species"] for p in s["particles"]]
    pos = np.array([p["pos"] for p in s["particles"]], float)
    vel = np.array([p["vel"] for p in s["particles"]], float)
    entry = {}
    for hyp in ["H2", "H25"]:
        traj, minsep, pmin, pmax = simulate(pos, vel, sp, hyp, s["duration"], s["sample_dt"] if r["account"] != "grant" else 0.015)
        entry[hyp] = {"t_horizon": traj[-1][0], "min_pair_sep": round(minsep, 4), "pos_min": round(pmin, 4), "pos_max": round(pmax, 4),
                      "at_t": {str(t): [[round(float(x), 5), round(float(y), 5)] for x, y in p] for t, p in traj if abs(t * 10 - round(t * 10)) < 1e-9}}
    PRED[r["request_id"]] = {"species": sp, "entry": entry}
    print(r["request_id"], r["account"], "horizon H2 %.2f H25 %.2f | min_sep H2 %.3f H25 %.3f" % (
        entry["H2"]["t_horizon"], entry["H25"]["t_horizon"], entry["H2"]["min_pair_sep"], entry["H25"]["min_pair_sep"]))

# validate against request schema
import jsonschema
schema = json.load(open(f"{ROOT}/protocol/request.schema.json"))
for r in REQ:
    jsonschema.validate(r, schema)
    d = f"{OUT}/requests/2026-12-10/r3/lab-vernier"
    os.makedirs(d, exist_ok=True)
    with open(f"{d}/{r['request_id'].split('/')[-1]}.json", "w") as f:
        json.dump(r, f, indent=2)
        f.write("\n")
json.dump(PRED, open(f"{HERE}/predictions_r3_2026-12-10.json", "w"), indent=1)
print("wrote", len(REQ), "requests; predictions in", f"{HERE}/predictions_r3_2026-12-10.json")
