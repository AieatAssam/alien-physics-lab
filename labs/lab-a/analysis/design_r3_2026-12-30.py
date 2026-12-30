"""Round 3 (2026-12-30) research design: sub-1 core and small crowds.
Writes requests to out/requests/2026-12-30/r3/lab-a/ and frozen H1 predictions to
out/labs/lab-a/analysis/preds_r3_2026-12-30.json BEFORE any result lands."""
import json, os, sys
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis")
import sim2

OUT_REQ = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-30/r3/lab-a"
OUT_PRED = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-a/analysis/preds_r3_2026-12-30.json"
P = {"mode": "h1", "c_att": 1, "c_rep": 1}

def pair(sp1, sp2, sep, y=5.0, x0=4.6, v=(0.0, 0.0), tang=False):
    x1 = x0; x2 = round(x0 + sep, 6)
    v1 = (0.0, v[1]) if tang else (0.0, 0.0)
    v2 = (0.0, -v[1]) if tang else (0.0, 0.0)
    return [{"species": sp1, "pos": [x1, y], "vel": list(v1)},
            {"species": sp2, "pos": [x2, y], "vel": list(v2)}]

grid_pos = [[0.9888, 1.9373], [4.1064, 2.0022], [7.0313, 1.9783], [0.9958, 4.9967],
            [4.0104, 4.9759], [7.0249, 5.0137], [1.0547, 7.9366], [4.0019, 7.957]]
grid_sp = ["A", "B", "C", "A", "B", "C", "A", "B"]

reqs = []
def add(parts, T, dt, purpose):
    reqs.append({"particles": parts, "duration": T, "sample_dt": dt, "purpose": purpose})

PAIRS = [("A","A"),("B","B"),("C","C"),("A","B"),("A","C"),("B","C")]
for a,b in PAIRS:
    add(pair(a,b,0.8), 1.0, 0.01, f"sub-1 core: {a}-{b} at rest, sep 0.8, T 1")
for a,b in PAIRS:
    add(pair(a,b,0.5), 1.0, 0.01, f"contact core: {a}-{b} at rest, sep 0.5, T 1")
add(pair("A","A",0.8), 1.0, 0.01, "determinism: repeat of A-A sep 0.8 rest")
add(pair("A","A",0.8,v=(0,0.3),tang=True), 1.0, 0.01, "A-A sep 0.8, tangential 0.3 (moving)")
add(pair("A","B",0.8,v=(0,0.3),tang=True), 1.0, 0.01, "A-B sep 0.8, tangential 0.3 (moving)")
sq = [(4.6,4.6),(5.4,4.6),(5.4,5.4),(4.6,5.4)]
add([{"species":s,"pos":list(p),"vel":[0.0,0.0]} for s,p in zip("ABCA",sq)], 1.0, 0.01,
    "4-body square side 0.8 at rest, species A B C A, T 1")
add([{"species":s,"pos":list(p),"vel":[0.0,0.0]} for s,p in zip("CBAC",sq)], 1.0, 0.01,
    "4-body square side 0.8 at rest, species C B A C, T 1")
add([{"species":"A","pos":list(p),"vel":[0.0,0.0]} for p in grid_pos], 2.0, 0.01,
    "8-body round-2 grid positions, all species A, T 2 (species dependence)")
add([{"species":"C","pos":list(p),"vel":[0.0,0.0]} for p in grid_pos], 2.0, 0.01,
    "8-body round-2 grid positions, all species C, T 2 (species dependence)")

add([{"species":s,"pos":list(p),"vel":[0.0,0.0]} for s,p in zip(grid_sp, grid_pos)], 2.0, 0.01,
    "8-body round-2 grid positions, species A B C A B C A B (as r2/001), T 2 early window; repeat-style check of r2/001")
preds = {}
total = 0.0
for i, r in enumerate(reqs, start=1):
    rid = f"{i:03d}"
    N = len(r["particles"])
    cost = 1 + 0.02 * N * r["duration"]
    total += cost
    req = {"request_id": f"2026-12-30/r3/lab-a/{rid}", "lab": "lab-a", "account": "research",
           "purpose": r["purpose"][:500],
           "setup": {"particles": r["particles"], "duration": r["duration"], "sample_dt": r["sample_dt"]},
           "instruments": ["tracker"]}
    with open(os.path.join(OUT_REQ, f"{rid}.json"), "w") as f:
        json.dump(req, f, indent=2)
    setup = dict(req["setup"]); setup["_samples"] = [{"t": round(k * r["sample_dt"], 9)} for k in range(1, int(round(r["duration"]/r["sample_dt"]))+1)]
    pr = sim2.predict(setup, P)
    preds[rid] = {"purpose": r["purpose"], "cost": round(cost, 2),
                  "min_pair_sep": None,
                  "pos_at_T": pr[round(r["duration"], 9)]}
    # min pair separation over the run (H1 frozen)
    ms = 1e9
    for t in pr:
        pos = pr[t]
        for a in range(N):
            for b in range(a+1, N):
                d = ((pos[a][0]-pos[b][0])**2 + (pos[a][1]-pos[b][1])**2) ** 0.5
                ms = min(ms, d)
    preds[rid]["min_pair_sep"] = round(ms, 4)
with open(OUT_PRED, "w") as f:
    json.dump(preds, f, indent=1)
print("n requests", len(reqs), "total cost", round(total, 2))
for k, v in preds.items():
    print(k, v["cost"], v["min_pair_sep"], v["purpose"][:70])
