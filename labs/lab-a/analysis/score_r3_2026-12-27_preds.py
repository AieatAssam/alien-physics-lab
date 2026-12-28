"""Score 2026-12-27 r3 lab-a 001-008 against the pre-registered predictions (H1_11 and fit keys).
RMSE/L over tracker samples with t <= 1.0, L = 10."""
import json, math, sys
BASE = "/home/runner/work/alien-physics-lab/alien-physics-lab"
PRED = f"{BASE}/labs/lab-a/analysis/preds_2026-12-27"
for i in range(1, 9):
    rid = f"{i:03d}"
    req = json.load(open(f"{BASE}/requests/2026-12-27/r3/lab-a/{rid}.json"))
    res = json.load(open(f"{BASE}/results/2026-12-27/r3/lab-a/{rid}.json"))
    pred = json.load(open(f"{PRED}/{rid}.json"))
    out = []
    for key, grid in pred["predictions"].items():
        for tmax in (0.5, 1.0):
            se = n = 0
            for s in res["samples"]:
                t = round(s["t"], 6)
                if t > tmax + 1e-9 or str(t) not in grid:
                    continue
                for q, p in zip(s["particles"], grid[str(t)]):
                    for k in range(2):
                        se += (p[k] - q["pos"][k]) ** 2; n += 1
            out.append(f"{key}@T<={tmax}: {math.sqrt(se/n)/10:.4f}" if n else f"{key}: none")
    print(rid, "cost", res.get("cost"), "events", len(res.get("events", [])), "|", " ; ".join(out))
