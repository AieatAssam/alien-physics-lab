import json, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out"
DATE, RND, LAB = "2026-12-26", "r1", "lab-a"
SLOTS = [(2.5, 2.5), (7.5, 2.5), (2.5, 7.5), (7.5, 7.5)]

def pairs_setup(assign, sep, T, dt):
    # assign: list of 4 species tuples, one per slot
    parts = []
    for (sa, sb), (cx, cy) in zip(assign, SLOTS):
        parts.append({"species": sa, "pos": [round(cx - sep/2, 4), cy], "vel": [0.0, 0.0]})
        parts.append({"species": sb, "pos": [round(cx + sep/2, 4), cy], "vel": [0.0, 0.0]})
    return {"particles": parts, "duration": T, "sample_dt": dt}

def single(sp, pos, vel, T, dt):
    return {"particles": [{"species": sp, "pos": pos, "vel": vel}], "duration": T, "sample_dt": dt}

exps = []
# sub-1 short windows, four pair types per run
exps.append(("001", "Short-window force map, sep 0.5, pair types AC BC AB AA at rest, T 0.1. Initial acceleration only; no wall contact expected.",
  pairs_setup([("A","C"),("B","C"),("A","B"),("A","A")], 0.5, 0.1, 0.002)))
exps.append(("002", "Short-window force map, sep 0.75, pair types AC BC AB AA at rest, T 0.1.",
  pairs_setup([("A","C"),("B","C"),("A","B"),("A","A")], 0.75, 0.1, 0.002)))
exps.append(("003", "Short-window force map, sep 0.5, same-species BB and CC at rest, T 0.1. Tests same-species short-range force.",
  pairs_setup([("B","B"),("C","C"),("B","B"),("C","C")], 0.5, 0.1, 0.002)))
exps.append(("004", "Short-window force map, sep 1.0, pair types AC BC AB AA at rest, T 0.3. Tests the sep 1.0 shape where round-3 001 already diverged by t 0.5.",
  pairs_setup([("A","C"),("B","C"),("A","B"),("A","A")], 1.0, 0.3, 0.003)))
exps.append(("005", "Short-window force map, sep 1.5, pair types AC BC AB AA at rest, T 0.3.",
  pairs_setup([("A","C"),("B","C"),("A","B"),("A","A")], 1.5, 0.3, 0.003)))
exps.append(("006", "Contact probe, sep 0.3, pair types AC BC AB AA at rest, T 0.05. Tests whether the force is floored below r 0.5 (sep 0.3 vs 0.5 should differ if not).",
  pairs_setup([("A","C"),("B","C"),("A","B"),("A","A")], 0.3, 0.05, 0.001)))
exps.append(("007", "Same-species short window at sep 1.0, BB and CC at rest, T 0.3.",
  pairs_setup([("B","B"),("C","C"),("B","B"),("C","C")], 1.0, 0.3, 0.003)))
# repeats with slots permuted (placement check)
perm = [SLOTS[3], SLOTS[2], SLOTS[1], SLOTS[0]]
def permuted(setup):
    # reassign: pair index k moves to slot perm[k]
    parts = setup["particles"]
    new = []
    for k in range(4):
        cx, cy = perm[k]
        a, b = parts[2*k], parts[2*k+1]
        sep = b["pos"][0] - a["pos"][0]
        new.append({"species": a["species"], "pos": [round(cx - sep/2, 4), cy], "vel": [0.0, 0.0]})
        new.append({"species": b["species"], "pos": [round(cx + sep/2, 4), cy], "vel": [0.0, 0.0]})
    return {"particles": new, "duration": setup["duration"], "sample_dt": setup["sample_dt"]}
exps.append(("008", "Repeat of 001 with pairs moved to other slots (placement and cross-pair check).", permuted(exps[0][2])))
exps.append(("009", "Repeat of 004 with pairs moved to other slots (placement and cross-pair check).", permuted(exps[3][2])))
exps.append(("010", "Single particle free flight with two wall bounces, species B, T 12. Tests the wall model for a fast particle.",
  single("B", [1.0, 3.0], [2.3, 1.7], 12.0, 0.01)))
exps.append(("011", "Single particle free flight with wall bounces, species C, T 12. Second speed and direction for the free-flight claim.",
  single("C", [8.0, 8.5], [-3.1, -1.4], 12.0, 0.01)))

os.makedirs(f"{ROOT}/requests/{DATE}/{RND}/{LAB}", exist_ok=True)
for rid, purpose, setup in exps:
    assert len(setup["particles"]) <= 16
    for p in setup["particles"]:
        assert 0 <= p["pos"][0] <= 10 and 0 <= p["pos"][1] <= 10, (rid, p)
    assert setup["duration"] / setup["sample_dt"] <= 2000
    req = {"request_id": f"{DATE}/{RND}/{LAB}/{rid}", "lab": LAB, "account": "research",
           "purpose": purpose, "setup": setup, "instruments": ["tracker"]}
    with open(f"{ROOT}/requests/{DATE}/{RND}/{LAB}/{rid}.json", "w") as f:
        json.dump(req, f, indent=2); f.write("\n")
    cost = 1 + 0.02 * len(setup["particles"]) * setup["duration"]
    print(rid, len(setup["particles"]), setup["duration"], round(cost, 3))
print("total est", round(sum(1 + 0.02*len(s["particles"])*s["duration"] for _, _, s in exps), 2))

# grant proposal (round 1): main event
grant_setup = pairs_setup([("A","C"),("B","C"),("A","B"),("A","A")], 1.0, 2.0, 0.01)
grant = {"lab": LAB, "date": DATE,
  "title": "Four mixed pairs at rest, sep 1.0, T 2: does the sep-1.0 repulsive shape hold in a 2x2 layout?",
  "pitch": "Round-3 A-C at rest, sep 1.0, T 8 (2026-12-25 r3 001/005): frozen law error 0.10 (bar 0.012) and it already diverges by t 0.5 (0.0115). At sep 2.0 the same law holds to T 8 (0.012). This main event puts four pair types (AC, BC, AB, AA) at rest at sep 1.0 in a 2x2 layout, T 2, sample 0.01. Pre-registered: RMSE/L <= 0.012 for every pair type holds the sep-1.0 shape and the pair additivity; > 0.03 for any pair type means the sep-1.0 shape is wrong for that channel. Pairs are 4 units apart, so cross-pair terms are included in the model comparison.",
  "setup": grant_setup}
os.makedirs(f"{ROOT}/grants/{DATE}/proposals", exist_ok=True)
with open(f"{ROOT}/grants/{DATE}/proposals/{LAB}.json", "w") as f:
    json.dump(grant, f, indent=2); f.write("\n")
print("grant pitch chars", len(grant["pitch"]), "title chars", len(grant["title"]))
