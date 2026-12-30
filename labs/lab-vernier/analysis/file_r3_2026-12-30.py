"""File round-3 (2026-12-30) requests for lab-vernier. Run: python3 -I file_r3_2026-12-30.py <repo>

001-004 grant account: the grant main event (proposal lab-vernier 2026-12-30) and three identical repeats.
005-008 research: A-A stochasticity repeats (rest, sep 1.5, T 2).
009-012 research: B-B stochasticity repeats (rest, sep 1.5, T 2).
Pre-registration is in analysis/prereg_r3_2026-12-30.json, written before filing.
"""
import json, os, sys

repo = sys.argv[1]
outdir = os.path.join(repo, "out", "requests", "2026-12-30", "r3", "lab-vernier")
os.makedirs(outdir, exist_ok=True)

prop = json.load(open(os.path.join(repo, "grants", "2026-12-30", "proposals", "lab-vernier.json")))
crowd = prop["setup"]

def pair(species, sep=1.5):
    x0 = 5.0 - sep / 2
    return {"particles": [
        {"species": species, "pos": [x0, 5.0], "vel": [0.0, 0.0]},
        {"species": species, "pos": [x0 + sep, 5.0], "vel": [0.0, 0.0]},
    ], "duration": 2.0, "sample_dt": 0.001}

GRANT_PURPOSE = ("Grant main event (proposal lab-vernier 2026-12-30): four co-orbiting A/B/C pairs, sep 1.2, "
                 "centred (3,3),(7,3),(3,7),(7,7), tangential speed 0.2 about (5,5), T 30, sample_dt 0.02, tracker. "
                 "Tests whether the 8-particle crowd decomposes into pair laws. Measurement only, no bar.")
REP_PURPOSE = ("Repeat {k} of 4 of the grant crowd, identical to 001. Pre-registered: deterministic if runs agree within "
               "tracker noise before any pair collapse; post-collapse spread measures stochasticity. Measurement only.")

def pair_purpose(sp, k):
    return (f"Stochasticity test, repeat {k} of 4: identical {sp}-{sp} pair at rest, x 4.25 and 5.75 (sep 1.5), y 5.0, "
            "T 2.0, sample_dt 0.001, tracker. Pre-registered: deterministic if the separation range across the four "
            "repeats stays below 0.3 at every t; stochastic if it exceeds 0.3 after t 0.5. Measurement only.")

reqs = []
reqs.append(("001", "grant", GRANT_PURPOSE, crowd))
for k in (2, 3, 4):
    reqs.append((f"{k:03d}", "grant", REP_PURPOSE.format(k=k), crowd))
for k, sp in enumerate(["A"] * 4 + ["B"] * 4):
    n = 5 + k
    p = pair(sp)
    reqs.append((f"{n:03d}", "research", pair_purpose(sp, k % 4 + 1), p))

for nnn, account, purpose, setup in reqs:
    assert len(purpose) <= 500, (nnn, len(purpose))
    doc = {
        "request_id": f"2026-12-30/r3/lab-vernier/{nnn}",
        "lab": "lab-vernier",
        "account": account,
        "purpose": purpose,
        "setup": setup,
        "instruments": ["tracker"],
    }
    with open(os.path.join(outdir, f"{nnn}.json"), "w") as f:
        json.dump(doc, f, indent=2)
        f.write("\n")
    print(nnn, account, len(purpose), len(setup["particles"]), setup["duration"], setup["sample_dt"])
