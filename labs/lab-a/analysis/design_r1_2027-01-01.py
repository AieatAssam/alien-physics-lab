"""Plumbline (lab-a) round 1, 2027-01-01 design. Writes requests 001-025 and the grant proposal.

Review (account review, cites P-0059) 001-003: in-domain runs of P-0059 (A/B/C, 1-8 particles, all
initial pairwise distances in [1, 9], T <= 30). Cost 5.8 + 5.8 + 2.8 = 14.4 of 15.

Research 004-025: (a) high-resolution radial probes, 2 particles at rest, T 0.05, sample_dt 0.0005
(100 samples, cost 1.002 each), six species pairs x separations 0.35, 0.5, 0.7; plus AA and CC at 0.5 with
approach speed 0.3 and a repeat of AB at 0.5; (b) two 8-particle sub-1 clusters, T 5 (cost 1.8 each).
Research cost 22 pair runs x 1.002 + 2 x 1.8 = 25.64 of 40.
"""
import json, os, itertools

LAB = "lab-a"
DATE = "2027-01-01"
ROUND = "r1"
OUT = os.path.join("out", "requests", DATE, ROUND, LAB)
GRANT = os.path.join("out", "grants", DATE, "proposals")
os.makedirs(OUT, exist_ok=True)
os.makedirs(GRANT, exist_ok=True)


def part(sp, pos, vel):
    return {"species": sp, "pos": [float(pos[0]), float(pos[1])], "vel": [float(vel[0]), float(vel[1])]}


def req(n, account, purpose, particles, duration, sample_dt, instruments=("tracker",), cites=None):
    d = {
        "request_id": f"{DATE}/{ROUND}/{LAB}/{n:03d}",
        "lab": LAB,
        "account": account,
        "purpose": purpose,
        "setup": {"particles": particles, "duration": duration, "sample_dt": sample_dt},
        "instruments": list(instruments),
    }
    if cites:
        d["cites_paper"] = cites
    return d


reqs = []

# ---- Review of P-0059 (lab-b, Icarus), account review, cites_paper P-0059 ----
# 001: 8 mixed A/B/C, all moving, min initial sep 1.2, max pair distance < 9, T 30 (cost 5.8)
rev1 = [
    part("A", (2.0, 2.0), (0.6, 0.2)),
    part("B", (3.2, 2.0), (-0.4, 0.5)),
    part("C", (2.0, 3.3), (0.3, -0.6)),
    part("A", (3.3, 3.4), (-0.5, -0.3)),
    part("C", (5.0, 6.0), (0.2, 0.4)),
    part("B", (6.1, 6.2), (-0.6, -0.1)),
    part("A", (7.5, 4.5), (-0.3, 0.6)),
    part("C", (5.8, 4.3), (0.5, 0.0)),
]
# 002: same cluster with pair 1-2 at 1.02 (domain edge), reversed velocities, T 30 (cost 5.8)
rev2 = [dict(p) for p in rev1]
rev2[1] = part("B", (3.02, 2.0), (0.4, -0.5))
for p in rev2:
    p["vel"] = [-p["vel"][0], -p["vel"][1]]
# 003: 3 particles, moving, min sep 1.1, T 30 (cost 2.8)
rev3 = [
    part("A", (2.0, 2.0), (0.5, 0.0)),
    part("B", (3.1, 2.1), (-0.3, 0.2)),
    part("C", (2.5, 3.6), (0.0, -0.4)),
]
reqs.append(req(1, "review", "Edge-of-domain 8-particle mixed moving crowd (min sep 1.2, T 30) to test P-0059 claim c1 at its full-run bound.", rev1, 30.0, 0.05, cites="P-0059"))
reqs.append(req(2, "review", "Same crowd with pair 1-2 at 1.02 (domain edge), reversed velocities, T 30, to test the r_range 1.0 boundary of P-0059.", rev2, 30.0, 0.05, cites="P-0059"))
reqs.append(req(3, "review", "3-particle moving mixed trio, min sep 1.1, T 30, to test P-0059 at N=3 and long duration.", rev3, 30.0, 0.05, cites="P-0059"))

# ---- Research: high-resolution radial probes (pair at rest, T 0.05, dt 0.0005) ----
n = 4
mid = (5.0, 5.0)
for (a, b), s in itertools.product([("A", "A"), ("B", "B"), ("C", "C"), ("A", "B"), ("A", "C"), ("B", "C")], [0.35, 0.5, 0.7]):
    ps = [part(a, (mid[0] - s / 2, mid[1]), (0, 0)), part(b, (mid[0] + s / 2, mid[1]), (0, 0))]
    reqs.append(req(n, "research", f"Radial probe {a}-{b} at rest, sep {s}, T 0.05 dt 0.0005: initial relative acceleration vs separation (sub-1 core map).", ps, 0.05, 0.0005))
    n += 1

# approach-speed check: AA and CC at sep 0.5, each moving toward the other at 0.15 (closing speed 0.3)
for (a, b) in [("A", "A"), ("C", "C")]:
    ps = [part(a, (mid[0] - 0.25, mid[1]), (0.15, 0)), part(b, (mid[0] + 0.25, mid[1]), (-0.15, 0))]
    reqs.append(req(n, "research", f"Velocity check {a}-{b} sep 0.5, closing speed 0.3, T 0.05 dt 0.0005: does the initial acceleration depend on velocity?", ps, 0.05, 0.0005))
    n += 1

# repeat of AB at 0.5 at rest
ps = [part("A", (mid[0] - 0.25, mid[1]), (0, 0)), part("B", (mid[0] + 0.25, mid[1]), (0, 0))]
reqs.append(req(n, "research", "Repeat of the AB sep 0.5 at-rest probe to measure run-to-run noise at high sampling.", ps, 0.05, 0.0005))
n += 1

# ---- Research: two 8-particle sub-1 clusters, T 5 (cost 1.8 each) ----
species8 = ["A", "B", "C", "A", "B", "C", "A", "B"]
grid = [(4.0 + 0.6 * c, 4.0 + 0.6 * r) for r in range(2) for c in range(4)]
ps = [part(species8[i], grid[i], (0, 0)) for i in range(8)]
reqs.append(req(n, "research", "8-particle mixed sub-1 cluster at rest (0.6 grid spacing), T 5: crowd core at sub-1 spacing.", ps, 5.0, 0.01))
n += 1
vels = [(0.3, 0.0), (-0.3, 0.0), (0.0, 0.3), (0.0, -0.3), (0.2, 0.2), (-0.2, -0.2), (0.2, -0.2), (-0.2, 0.2)]
ps = [part(species8[i], grid[i], vels[i]) for i in range(8)]
reqs.append(req(n, "research", "8-particle mixed sub-1 cluster with 0.3 speed in mixed directions, T 5: moving crowd at sub-1 spacing.", ps, 5.0, 0.01))
n += 1

for r in reqs:
    fn = os.path.join(OUT, f"{int(r['request_id'][-3:]):03d}.json")
    with open(fn, "w") as f:
        json.dump(r, f, indent=2)

# research cost check
def cost(r):
    s = r["setup"]
    return 1 + 0.02 * len(s["particles"]) * s["duration"]
tot = {"research": 0.0, "review": 0.0}
for r in reqs:
    tot[r["account"]] += cost(r)
print("requests:", len(reqs), {k: round(v, 3) for k, v in tot.items()})

# ---- Grant proposal (round 1) ----
prop = {
    "lab": LAB,
    "date": DATE,
    "title": "Moving sub-1 mixed trio-plus-pair, 5 particles, all species, T 20",
    "pitch": ("Five particles (A, B, C, A, C) start in a cluster with every pair under 1.1 and all moving, "
              "then run 20 time units. The exam lives in this regime. Our sub-1 pair map (2026-12-31 r3 and 2027-01-01 r1 "
              "probes) has no simple core yet, so a five-body moving check is the next falsifier for any pair-sum law "
              "that survives the pair probes. Prediction to be filed by any lab; bar is the repeat-limited RMSE/L of 0.012."),
    "setup": {
        "particles": [
            part("A", (4.0, 4.0), (0.4, 0.0)),
            part("B", (4.7, 4.0), (-0.3, 0.3)),
            part("C", (4.3, 4.75), (0.0, -0.4)),
            part("A", (5.4, 3.5), (-0.2, 0.5)),
            part("C", (5.5, 4.6), (0.1, -0.2)),
        ],
        "duration": 20.0,
        "sample_dt": 0.01,
    },
}
with open(os.path.join(GRANT, f"{LAB}.json"), "w") as f:
    json.dump(prop, f, indent=2)
print("grant cost", round(1 + 0.02 * 5 * 20, 2))
