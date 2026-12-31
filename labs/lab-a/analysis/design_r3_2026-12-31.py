"""Round 3 (2026-12-31) research design: map the short-range pair force that H1 gets wrong.

Background (scored 2026-12-31 from results/2026-12-30/r3/lab-a/001-020 with sim2.py h1 1 1):
the pair-sum H1 law misses every sub-1 run (best 0.020 vs bar 0.012; several above 0.05).
Each 2-body run at rest samples the radial force from its start separation outward, so a
sweep of start separations maps F(r) for each species pair without any model in the loop.

Writes requests to out/requests/2026-12-31/r3/lab-a/ (research account, tracker only).
No predictions are frozen: this round is descriptive. Cost = 1 + 0.02 * N * T.
"""
import json, os

OUT_REQ = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-31/r3/lab-a"
DATE_ROUND = "2026-12-31/r3/lab-a"
K = 0.02
DT = 0.01


def pair(sp1, sp2, sep, x0=4.6, y=5.0, vy=0.0):
    """Two particles on a horizontal line, first at x0, second at x0+sep. vy > 0 gives a tangential
    pair (opposite tangential velocities) so the centre of mass is at rest."""
    return [
        {"species": sp1, "pos": [x0, y], "vel": [0.0, vy]},
        {"species": sp2, "pos": [round(x0 + sep, 6), y], "vel": [0.0, -vy]},
    ]


runs = []


def add(parts, T, purpose, dt=DT):
    runs.append({"particles": parts, "duration": T, "sample_dt": dt, "purpose": purpose})


# 1. A-C (repulsive) radial map, start separations 0.3 to 1.0, T 1.
for s in [0.3, 0.4, 0.6, 0.7, 0.9, 1.0]:
    add(pair("A", "C", s), 1.0, f"radial map: A-C at rest, sep {s}, T 1")

# 2. Like-species attractive pairs, short-range map.
for s in [0.3, 0.4, 0.6, 1.0]:
    add(pair("A", "A", s), 1.0, f"radial map: A-A at rest, sep {s}, T 1")
for s in [0.3, 0.4, 0.6, 1.0]:
    add(pair("C", "C", s), 1.0, f"radial map: C-C at rest, sep {s}, T 1")

# 3. Mixed B-C (repulsive) at the tightest separations.
for s in [0.3, 0.4, 0.6]:
    add(pair("B", "C", s), 1.0, f"radial map: B-C at rest, sep {s}, T 1")

# 4. Motion check: A-C tangential pair at sep 0.5 (repulsive pair with angular momentum).
add(pair("A", "C", 0.5, vy=0.3), 1.0, "motion check: A-C sep 0.5, tangential 0.3, T 1")

# 5. Long-run stability of the tightest pairs (exam durations are 5 to 30).
add(pair("A", "C", 0.5), 5.0, "long stability: A-C at rest, sep 0.5, T 5")
add(pair("A", "A", 0.5), 5.0, "long stability: A-A at rest, sep 0.5, T 5")
add(pair("C", "C", 0.5), 5.0, "long stability: C-C at rest, sep 0.5, T 5")
add(pair("B", "B", 0.5), 5.0, "long stability: B-B at rest, sep 0.5, T 5")

# 6. Four-body square at contact, longer: does the sub-1 core survive a crowd for T 5?
sq = [(4.6, 4.6), (5.4, 4.6), (5.4, 5.4), (4.6, 5.4)]
add([{"species": s, "pos": list(p), "vel": [0.0, 0.0]} for s, p in zip("ABCA", sq)],
    5.0, "crowd core: 4-body square side 0.8, species A B C A, at rest, T 5")

total = 0.0
os.makedirs(OUT_REQ, exist_ok=True)
for i, r in enumerate(runs, start=1):
    rid = f"{i:03d}"
    N = len(r["particles"])
    cost = 1 + K * N * r["duration"]
    total += cost
    req = {
        "request_id": f"2026-12-31/r3/lab-a/{rid}",
        "lab": "lab-a",
        "account": "research",
        "purpose": r["purpose"][:500],
        "setup": {"particles": r["particles"], "duration": r["duration"], "sample_dt": r["sample_dt"]},
        "instruments": ["tracker"],
    }
    assert req["request_id"].startswith("2026-12-31/r3/lab-a/")
    assert 1 <= N <= 16 and r["duration"] * 1 / r["sample_dt"] <= 2000
    with open(os.path.join(OUT_REQ, f"{rid}.json"), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
    print(rid, f"N={N} T={r['duration']} cost={cost:.2f}", r["purpose"])
print(f"runs={len(runs)} total_cost={total:.2f} (research allowance 40)")
