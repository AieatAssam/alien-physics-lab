"""Grant batch 2026-12-28 r3 (lab-b, Icarus): 20 identical repeats of the funded layout.
Setup copied verbatim from grants/2026-12-28/proposals/lab-b.json. Cost per run = 1 + 0.02*8*30 = 5.8."""
import json, os, sys

OUT = sys.argv[1]
PROPOSAL = sys.argv[2]
N = 20
K = 0.02
BUDGET = 120.0

with open(PROPOSAL) as f:
    setup = json.load(f)["setup"]
assert len(setup["particles"]) == 8 and setup["duration"] == 30.0

d = os.path.join(OUT, "requests", "2026-12-28", "r3", "lab-b")
os.makedirs(d, exist_ok=True)
cost = 1 + K * 8 * setup["duration"]
assert N * cost <= BUDGET, (N * cost, BUDGET)
for i in range(1, N + 1):
    req = {
        "request_id": f"2026-12-28/r3/lab-b/{i:03d}",
        "lab": "lab-b",
        "account": "grant",
        "purpose": (f"Repeatability (grant, repeat {i} of {N}): identical 8-body exam-regime layout to T 30, "
                    "all three species. Tests whether the spread between repeats is a noise floor "
                    "(prediction: <0.02 at t<=1, >0.12 by t=10 would be a deterministic-law failure in dense crowds; "
                    "<0.03 to T 30 means the 2026-12-27 divergence was a single-run artifact)."),
        "setup": setup,
        "instruments": ["tracker", "census"],
    }
    with open(os.path.join(d, f"{i:03d}.json"), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
print("wrote", N, "requests, total cost", round(N * cost, 2), "of", BUDGET)
