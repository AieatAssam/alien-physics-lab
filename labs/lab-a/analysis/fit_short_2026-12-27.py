"""Grid fit of c_att, c_rep (H1 pair law, scale below r=5) on 2026-12-26 r3 001-004 (pairs at sep 1.0), T<=T_max."""
import json, math, sys
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis")
import sim2
BASE = "/home/runner/work/alien-physics-lab/alien-physics-lab"
TMAX = float(sys.argv[1])
runs = []
for rid in ["001", "002", "003", "004"]:
    req = json.load(open(f"{BASE}/requests/2026-12-26/r3/lab-a/{rid}.json"))
    res = json.load(open(f"{BASE}/results/2026-12-26/r3/lab-a/{rid}.json"))
    runs.append((req, res))

def err(ca, cr):
    se = n = 0
    for req, res in runs:
        setup = dict(req["setup"])
        samples = [s for s in res["samples"] if s["t"] <= TMAX + 1e-9]
        setup["_samples"] = samples
        pred = sim2.predict(setup, {"mode": "H1", "c_att": ca, "c_rep": cr})
        for s in samples:
            t = round(s["t"], 9)
            if t not in pred:
                continue
            for q in s["particles"]:
                for k in range(2):
                    se += (pred[t][q["id"]][k] - q["pos"][k]) ** 2
                    n += 1
    return math.sqrt(se / n) / 10

best = None
for ca in [0.0, 0.25, 0.5, 0.75, 1.0, 1.25]:
    row = []
    for cr in [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5]:
        e = err(ca, cr); row.append(e)
        if best is None or e < best[0]:
            best = (e, ca, cr)
    print("c_att", ca, " ".join(f"{v:.4f}" for v in row))
print("best", best)
