"""Generate round-1 requests for 2026-12-07 (lab-vernier). Writes out/requests/2026-12-07/r1/lab-vernier/NNN.json.

Research 001-022: close-range pair coefficients for species pairs not yet measured at 0.5-0.6 (AB, CC, AA)
and repeats of noisy pairs (AC, BC at 0.6 and 0.5), species pairs at 1.0 and 1.2 (bridge to P-0044 range),
co-moving close pairs (velocity independence at close range), and two mixed moving crowds (T 2).
Review 023-030 (account review, cites_paper P-0044): in-domain moving 1-3 particle runs, T 3 to 30.
Usage: python3 -I make_requests_2026-12-07.py   (run from repo root)
"""
import json, math, os

OUT = "out/requests/2026-12-07/r1/lab-vernier"
DATE_ROUND = "2026-12-07/r1/lab-vernier"
os.makedirs(OUT, exist_ok=True)


def dt_for(T):
    return round(T / 2000, 9)


def pairs_at_rest(species_pairs, d, T):
    """Four pairs, centres at fixed positions, horizontal separation d, at rest."""
    centres = [(2.5, 2.5), (7.5, 2.5), (2.5, 7.5), (7.5, 7.5)]
    parts = []
    for (cx, cy), (sa, sb) in zip(centres, species_pairs):
        parts.append({"species": sa, "pos": [round(cx - d / 2, 4), cy], "vel": [0.0, 0.0]})
        parts.append({"species": sb, "pos": [round(cx + d / 2, 4), cy], "vel": [0.0, 0.0]})
    return {"particles": parts, "duration": T, "sample_dt": dt_for(T)}


def pairs_comoving(species_pairs, d, T, v):
    s = pairs_at_rest(species_pairs, d, T)
    for p in s["particles"]:
        p["vel"] = [v[0], v[1]]
    return s


def crowd(species, T, dt_pairs):
    """Four close pairs (horizontal, separation from dt_pairs) moving with small velocities."""
    centres = [(3.0, 3.0), (6.5, 3.2), (3.2, 6.5), (6.8, 6.8)]
    vels = [(0.2, 0.1), (-0.1, 0.2), (0.1, -0.2), (-0.2, -0.1)]
    parts = []
    sp = list(species)
    for k, ((cx, cy), (vx, vy)) in enumerate(zip(centres, vels)):
        d = dt_pairs[k]
        parts.append({"species": sp[2 * k], "pos": [round(cx - d / 2, 4), cy], "vel": [vx, vy]})
        parts.append({"species": sp[2 * k + 1], "pos": [round(cx + d / 2, 4), cy], "vel": [vx, vy]})
    return {"particles": parts, "duration": T, "sample_dt": dt_for(T)}


def req(n, account, purpose, setup, cites=None):
    r = {
        "request_id": f"2026-12-07/r1/lab-vernier/{n:03d}",
        "lab": "lab-vernier",
        "account": account,
        "purpose": purpose,
        "setup": setup,
        "instruments": ["tracker"],
    }
    if cites:
        r["cites_paper"] = cites
    return r


REQS = []
# ---- research: close-range species-pair coefficients at rest -------------------------------------------
rest_specs = [
    (1, "AB", 0.5, 0.1, "AB pairs at rest, separation 0.5 (AB not measured at 0.5 in batch A)"),
    (2, "CC", 0.5, 0.1, "CC pairs at rest, separation 0.5 (CC not measured at 0.5)"),
    (3, "AA", 0.5, 0.1, "AA pairs at rest, separation 0.5 (AA not measured at 0.5)"),
    (4, "AC", 0.6, 0.1, "AC pairs at rest, separation 0.6: repeat of 2026-12-06/r3 008 (sd 1.05), with T 0.1"),
    (5, "BC", 0.6, 0.1, "BC pairs at rest, separation 0.6: repeat of 2026-12-06/r3 010 (one outlier pair)"),
    (6, "BC", 0.5, 0.1, "BC pairs at rest, separation 0.5: repeat of 2026-12-06/r3 012 (one outlier pair)"),
    (7, "CC", 0.6, 0.1, "CC pairs at rest, separation 0.6 at T 0.1 (batch A CC 0.6 used T 0.06, sd 2.3)"),
    (8, "AB", 0.6, 0.1, "AB pairs at rest, separation 0.6 at T 0.1: ratio to AB 0.85 (batch A 005)"),
    (9, "AA", 0.6, 0.1, "AA pairs at rest, separation 0.6 at T 0.1: repeat of 2026-12-06/r3 002 at longer window"),
]
for n, sp, d, T, why in rest_specs:
    species_pairs = [(sp[0], sp[1])] * 4
    REQS.append(req(n, "research",
                    f"Close-range pair map (round 1, 2026-12-07): {why}. Pair coefficient, tracker only.",
                    pairs_at_rest(species_pairs, d, T)))

# 1.0 and 1.2 bridge, at rest, short T so pairs stay above 0.25 separation
bridge = [
    (10, "AA", 1.0, 0.15), (11, "CC", 1.0, 0.15), (12, "AB", 1.0, 0.15), (13, "AC", 1.0, 0.15),
    (14, "BC", 1.0, 0.15), (15, "AC", 1.2, 0.15), (16, "BC", 1.2, 0.15), (17, "AA", 1.2, 0.15),
]
for n, sp, d, T in bridge:
    REQS.append(req(n, "research",
                    f"Bridge map (round 1, 2026-12-07): four {sp} pairs at rest, separation {d}, T {T}. "
                    f"Links the 0.5-0.85 batch A coefficients to the r=1.0 table of P-0012/P-0015/P-0016.",
                    pairs_at_rest([(sp[0], sp[1])] * 4, d, T)))

# co-moving close pairs (velocity independence at close range)
comov = [
    (18, "AA", 0.85, (0.3, 0.0)),
    (19, "AC", 0.85, (0.3, 0.1)),
    (20, "BC", 0.85, (0.0, 0.3)),
]
for n, sp, d, v in comov:
    REQS.append(req(n, "research",
                    f"Co-moving close pairs (round 1, 2026-12-07): four {sp} pairs, separation {d}, all particles "
                    f"moving at {v}, T 0.1. Compares with batch A rest pairs at the same separation.",
                    pairs_comoving([(sp[0], sp[1])] * 4, d, 0.1, v)))

# mixed moving crowds, T 2
REQS.append(req(21, "research",
                "Mixed-species crowd (round 1, 2026-12-07): four close pairs 0.6-0.8 apart with mixed species, "
                "moving at 0.2, T 2. Additivity and close-range mixing for the crowd problem.",
                crowd("ACBABCCA", 2.0, [0.6, 0.7, 0.8, 0.6])))
REQS.append(req(22, "research",
                "Mixed-species crowd (round 1, 2026-12-07): four close pairs 0.6-0.8 apart, different species "
                "pattern, moving at 0.2, T 2. Second additivity check at T 2.",
                crowd("BBCAACBC", 2.0, [0.8, 0.6, 0.6, 0.7])))

# ---- review account: P-0044 (in-domain moving 1-3 particles, pairwise initial distances in [5, 9]) -----
def part(sp, x, y, vx, vy):
    return {"species": sp, "pos": [x, y], "vel": [vx, vy]}


def setup_of(parts, T):
    return {"particles": parts, "duration": T, "sample_dt": dt_for(T)}


def pair_dists(parts):
    ds = []
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            ds.append(math.dist(parts[i]["pos"], parts[j]["pos"]))
    return ds


REVIEW = [
    (23, "ABC trio, moving, equilateral side 8.5, T 3: the claim's own duration",
     [part("A", 0.8, 1.0, 0.1, 0.0), part("B", 9.3, 1.0, -0.1, 0.0), part("C", 5.05, 8.36, 0.0, -0.1)], 3),
    (24, "AAB trio, moving, separations 8.0 and 7.2, T 3",
     [part("A", 1.0, 2.0, 0.1, 0.1), part("A", 9.0, 2.0, -0.1, 0.1), part("B", 5.0, 8.0, 0.0, -0.1)], 3),
    (25, "CC pair, moving at relative speed 0.3, separation 8.5, T 3",
     [part("C", 0.8, 4.0, 0.15, 0.0), part("C", 9.3, 4.0, -0.15, 0.0)], 3),
    (26, "BCB trio, moving, separations 8.8, T 5",
     [part("B", 0.6, 0.8, 0.0, 0.1), part("C", 9.4, 0.8, 0.0, 0.1), part("B", 5.0, 8.42, -0.1, 0.0)], 5),
    (27, "ACC trio, moving, separations 8.8, T 5",
     [part("A", 0.6, 0.8, 0.1, 0.0), part("C", 9.4, 0.8, -0.1, 0.0), part("C", 5.0, 8.42, 0.0, -0.1)], 5),
    (28, "AB pair, moving, separation 8.0, T 10: long run, the claim does not state T > 5",
     [part("A", 1.0, 5.0, 0.0, 0.1), part("B", 9.0, 5.0, 0.0, -0.1)], 10),
    (29, "ABC trio, moving, equilateral side 8.5, T 10",
     [part("A", 0.8, 1.0, 0.1, 0.0), part("B", 9.3, 1.0, -0.1, 0.0), part("C", 5.05, 8.36, 0.0, -0.1)], 10),
    (30, "BCB trio, moving, separations 8.8, T 30: long run in the claim's domain",
     [part("B", 0.6, 0.8, 0.0, 0.1), part("C", 9.4, 0.8, 0.0, 0.1), part("B", 5.0, 8.42, -0.1, 0.0)], 30),
]
for n, why, parts, T in REVIEW:
    ds = pair_dists(parts)
    assert all(5.0 <= d <= 9.0 for d in ds), (n, ds)
    assert all(0 <= p["pos"][0] <= 10 and 0 <= p["pos"][1] <= 10 for p in parts)
    REQS.append(req(n, "review",
                    f"Review of P-0044 (round 1, 2026-12-07): {why}. Initial pair distances "
                    f"{min(ds):.2f} to {max(ds):.2f}. Tracker only.",
                    setup_of(parts, T), cites="P-0044"))

# ---- validation (no jsonschema here: check the fields the schema requires) ------------------------------
import re
for r in REQS:
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}/r\d+/lab-[a-z0-9-]+/\d{3}", r["request_id"])
    s = r["setup"]
    assert 1 <= len(s["particles"]) <= 16 and s["duration"] > 0 and s["sample_dt"] > 0
    assert s["duration"] / s["sample_dt"] <= 2000 + 1e-6, r["request_id"]
    for p in s["particles"]:
        assert re.fullmatch(r"[A-E]", p["species"])
        assert len(p["pos"]) == 2 and len(p["vel"]) == 2
        assert all(0 <= c <= 10 for c in p["pos"]), (r["request_id"], p["pos"])
    if r["account"] == "review":
        assert r.get("cites_paper") == "P-0044"

for r in REQS:
    fn = os.path.join(OUT, r["request_id"][-3:] + ".json")
    with open(fn, "w") as f:
        json.dump(r, f, indent=2)
        f.write("\n")
print(len(REQS), "requests written to", OUT)
print("research credits (approx):", round(sum(1 + 0.02 * len(r["setup"]["particles"]) * r["setup"]["duration"] for r in REQS if r["account"] == "research"), 2))
print("review credits (approx):", round(sum(1 + 0.02 * len(r["setup"]["particles"]) * r["setup"]["duration"] for r in REQS if r["account"] == "review"), 2))
