"""Round-3 (2026-12-06) requests for lab-vernier. Written 2026-12-06.

Research account (budget 40; planned ~37):
  001-012  close-range species-pair map, 4 pairs at rest per run (8 particles), tracker only.
           AA, CC, AB at r0 0.85 (T 0.12) and 0.6 (T 0.06) (attractive; short T avoids contact);
           AC, BC at r0 0.85, 0.6, 0.5 (T 0.2, repulsive).
  013-020  mixed species, 8 particles in 4 close pairs (r 0.6-1.1), moving, T 5.
  021-024  same generator, moving, T 10.
Grant account (budget 120; planned 115.4 = 17 x 5.8 + 4 x 4.2):
  025      the pre-registered primary run from grants/2026-12-06 proposal (T 30, dt 0.015).
  026-041  16 random mixed close-pair crowds, T 30, dt 0.015 (tracker + census).
  042-045  4 random mixed close-pair crowds, T 20, dt 0.01 (tracker + census).
Usage: python3 -I make_requests_2026-12-06.py <repo_root>
"""
import json
import math
import os
import random
import sys

repo = sys.argv[1]
OUT = os.path.join(repo, "out", "requests", "2026-12-06", "r3", "lab-vernier")
os.makedirs(OUT, exist_ok=True)
K_COST = 0.02
L = 10.0
RID = "2026-12-06/r3/lab-vernier/{:03d}"


def cost(n, T):
    return 1 + K_COST * n * T


def pair_layout(species_pairs, r0_list):
    """Four horizontal pairs at rest. species_pairs: list of 4 (sa, sb); r0 shared."""
    centers = [(2.5, 2.5), (7.5, 2.5), (2.5, 7.5), (7.5, 7.5)]
    parts = []
    for (cx, cy), (sa, sb), r0 in zip(centers, species_pairs, r0_list):
        parts.append({"species": sa, "pos": [round(cx - r0 / 2, 6), cy], "vel": [0.0, 0.0]})
        parts.append({"species": sb, "pos": [round(cx + r0 / 2, 6), cy], "vel": [0.0, 0.0]})
    return parts


def random_crowd(seed, vmax=0.3, rmin=0.6, rmax=1.1):
    """Four close pairs with random centres (>= 2.5 apart), orientation, separation, species, velocity."""
    rng = random.Random(seed)
    centres = []
    while len(centres) < 4:
        c = (rng.uniform(1.5, 8.5), rng.uniform(1.5, 8.5))
        if all(math.dist(c, d) >= 2.5 for d in centres):
            centres.append(c)
    parts = []
    species_all = []
    for cx, cy in centres:
        r = rng.uniform(rmin, rmax)
        th = rng.uniform(0, 2 * math.pi)
        dx, dy = r / 2 * math.cos(th), r / 2 * math.sin(th)
        for sgn in (-1, 1):
            sp = rng.choice(["A", "B", "C"])
            species_all.append(sp)
            parts.append({"species": sp,
                          "pos": [round(cx + sgn * dx, 6), round(cy + sgn * dy, 6)],
                          "vel": [round(rng.uniform(-vmax, vmax), 6), round(rng.uniform(-vmax, vmax), 6)]})
    # ensure at least two species in the run
    if len(set(species_all)) < 2:
        parts[0]["species"] = "A" if parts[0]["species"] != "A" else "B"
    return parts


def request(num, account, purpose, parts, T, dt, instruments):
    return {
        "request_id": RID.format(num),
        "lab": "lab-vernier",
        "account": account,
        "purpose": purpose[:500],
        "setup": {"particles": parts, "duration": T, "sample_dt": round(dt, 9)},
        "instruments": instruments,
    }


def check(req):
    s = req["setup"]
    n = len(s["particles"])
    assert 1 <= n <= 16
    assert s["duration"] > 0 and s["sample_dt"] > 0
    assert s["duration"] / s["sample_dt"] <= 2000 + 1e-6, req["request_id"]
    for p in s["particles"]:
        assert p["species"] in "ABCDE" and len(p["species"]) == 1
        assert len(p["pos"]) == 2 and len(p["vel"]) == 2
        assert all(0.0 <= c <= L for c in p["pos"]), (req["request_id"], p["pos"])
    d = [math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"])
         for i in range(n) for j in range(i + 1, n)]
    assert min(d) > 0.3, (req["request_id"], min(d))
    return cost(n, s["duration"])


if __name__ == "__main__":
    reqs = []
    # Research batch A: close-range species-pair map
    A = [
        ("AA r0 0.85", [("A", "A")] * 4, [0.85] * 4, 0.12),
        ("AA r0 0.6", [("A", "A")] * 4, [0.6] * 4, 0.06),
        ("CC r0 0.85", [("C", "C")] * 4, [0.85] * 4, 0.12),
        ("CC r0 0.6", [("C", "C")] * 4, [0.6] * 4, 0.06),
        ("AB r0 0.85", [("A", "B")] * 4, [0.85] * 4, 0.12),
        ("AB r0 0.6", [("A", "B")] * 4, [0.6] * 4, 0.06),
        ("AC r0 0.85", [("A", "C")] * 4, [0.85] * 4, 0.2),
        ("AC r0 0.6", [("A", "C")] * 4, [0.6] * 4, 0.2),
        ("BC r0 0.85", [("B", "C")] * 4, [0.85] * 4, 0.2),
        ("BC r0 0.6", [("B", "C")] * 4, [0.6] * 4, 0.2),
        ("AC r0 0.5", [("A", "C")] * 4, [0.5] * 4, 0.2),
        ("BC r0 0.5", [("B", "C")] * 4, [0.5] * 4, 0.2),
    ]
    num = 1
    for name, sp, r0s, T in A:
        parts = pair_layout(sp, r0s)
        purpose = (f"Close-range pair map (round 3, 2026-12-06): four {sp[0][0]}-{sp[0][1]} pairs at rest, "
                   f"{name.split('r0 ')[1]} initial separation, T {T}. Pair coefficient at close range for species "
                   f"{sp[0][0]}{sp[0][1]}. Tracker only.")
        reqs.append(request(num, "research", purpose, parts, T, T / 2000, ["tracker"]))
        num += 1
    # Research batch B: 8 mixed, moving, T 5 (num 013-020)
    for k in range(8):
        parts = random_crowd(seed=1000 + k)
        reqs.append(request(num, "research",
                            f"Mixed-species crowd, moving: four close pairs (r 0.6-1.1), random species, speeds up to 0.3, T 5. "
                            f"Tests pairwise additivity and velocity independence for mixed species (run {k + 1} of 8).",
                            parts, 5.0, 5.0 / 2000, ["tracker"]))
        num += 1
    # Research batch C: 4 mixed, moving, T 10 (num 021-024)
    for k in range(4):
        parts = random_crowd(seed=2000 + k)
        reqs.append(request(num, "research",
                            f"Mixed-species crowd, moving, T 10: four close pairs (r 0.6-1.1), random species, speeds up to 0.3 (run {k + 1} of 4). "
                            f"Longer-run check of the pairwise model on mixed species.",
                            parts, 10.0, 10.0 / 2000, ["tracker"]))
        num += 1
    # Grant: primary pre-registered run (num 025)
    prop = json.load(open(os.path.join(repo, "grants", "2026-12-06", "proposals", "lab-vernier.json")))
    prim = prop["setup"]["particles"]
    reqs.append(request(num, "grant",
                        "Grant primary run (proposal pre-registered): eight moving A/B/C particles, four close pairs 0.8-1.1 apart, T 30. "
                        "Judged against a model's predicted positions in a later round; zero-force null reported.",
                        prim, 30.0, 0.015, ["tracker", "census"]))
    num += 1
    # Grant: 16 random T 30 crowds (num 026-041)
    for k in range(16):
        reqs.append(request(num, "grant",
                            f"Grant crowd {k + 1} of 16: eight moving A/B/C particles, four close pairs (0.6-1.1 apart), "
                            f"speeds up to 0.3, T 30. Builds the long-run crowd data set for a pairwise model.",
                            random_crowd(seed=3000 + k), 30.0, 0.015, ["tracker", "census"]))
        num += 1
    # Grant: 4 random T 20 crowds (num 042-045)
    for k in range(4):
        reqs.append(request(num, "grant",
                            f"Grant crowd {k + 1} of 4 at T 20: eight moving A/B/C particles, four close pairs, speeds up to 0.3.",
                            random_crowd(seed=4000 + k), 20.0, 0.01, ["tracker", "census"]))
        num += 1
    # Costs and validation
    tot = {"research": 0.0, "grant": 0.0}
    for r in reqs:
        tot[r["account"]] += check(r)
    print({k: round(v, 3) for k, v in tot.items()}, "requests:", len(reqs))
    for r in reqs:
        path = os.path.join(OUT, r["request_id"].split("/")[-1] + ".json")
        with open(path, "w") as f:
            json.dump(r, f, indent=2)
            f.write("\n")
    print("wrote", len(reqs), "to", OUT)
