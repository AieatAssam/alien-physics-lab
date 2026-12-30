"""Compare separations at t = 0..4 across the four runs of the A-B offset-0.4 speed-1 input.
Usage: python3 -I compare_offset04_family_2026-12-30.py <repo_root>
"""
import json, math, os, sys
root = sys.argv[1]
RUNS = [("2026-12-29", "r2", "001"), ("2026-12-29", "r3", "001"),
        ("2026-12-30", "r2", "001"), ("2026-12-30", "r2", "002")]
def load(p):
    with open(p) as f:
        return json.load(f)
for d, r, n in RUNS:
    req = load(os.path.join(root, "requests", d, r, "lab-c", n + ".json"))
    res = load(os.path.join(root, "results", d, r, "lab-c", n + ".json"))
    p = req["setup"]["particles"]
    S = {round(s["t"], 4): s["particles"] for s in res["samples"]}
    seps = {}
    for t in [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0]:
        k = round(t, 4)
        if k in S and len(S[k]) >= 2:
            seps[t] = round(math.dist(S[k][0]["pos"], S[k][1]["pos"]), 2)
    print(f"{d}/{r}/{n} setup={[(q['species'], q['pos'], q['vel']) for q in p]} T={req['setup']['duration']} dt={req['setup']['sample_dt']}")
    print("   sep:", seps)
