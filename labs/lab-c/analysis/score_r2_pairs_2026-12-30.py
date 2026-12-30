"""Summarise lab-c 2026-12-30/r2 requests 001-008: setups, separations at integer t, and repeat differences.
Usage: python3 -I score_r2_pairs_2026-12-30.py <repo_root>
"""
import json, math, os, sys
root = sys.argv[1]
base = os.path.join(root, "results", "2026-12-30", "r2", "lab-c")
req_base = os.path.join(root, "requests", "2026-12-30", "r2", "lab-c")

def load(p):
    with open(p) as f:
        return json.load(f)

def at(samples, t):
    best = min(samples, key=lambda s: abs(s["t"] - t))
    return best if abs(best["t"] - t) < 1e-6 else None

out = {}
for n in ["001", "002", "003", "004", "005", "006", "007", "008"]:
    req = load(os.path.join(req_base, n + ".json"))
    res = load(os.path.join(base, n + ".json"))
    parts = req["setup"]["particles"]
    print(f"== {n}: {req['purpose'][:110]}")
    print("   particles:", [(p["species"], p["pos"], p["vel"]) for p in parts],
          "T", req["setup"]["duration"], "dt", req["setup"]["sample_dt"])
    S = res["samples"]
    row = {}
    for t in [0.0, 1.0, 2.0, 3.0, 4.0, 10.0, 20.0, 30.0]:
        s = at(S, t)
        if s is None:
            continue
        ps = s["particles"]
        if len(ps) >= 2:
            row[t] = round(math.dist(ps[0]["pos"], ps[1]["pos"]), 3)
    print("   sep(0,1,2,3,4,10,20,30):", row, "| budget_remaining", res.get("budget_remaining"), "cost", res.get("cost"))
    out[n] = {int(k): v for k, v in row.items()}
# repeat comparisons: full-trajectory max deviation between paired runs
def traj(n):
    return {round(s["t"], 4): s["particles"] for s in load(os.path.join(base, n + ".json"))["samples"]}
for a, b in [("001", "002"), ("003", "004"), ("005", "006"), ("007", "008")]:
    ta, tb = traj(a), traj(b)
    common = sorted(set(ta) & set(tb))
    dev = []
    for t in common:
        pa, pb = ta[t], tb[t]
        if len(pa) != len(pb):
            continue
        d = max(math.dist(x["pos"], y["pos"]) for x, y in zip(pa, pb))
        dev.append((d, t))
    if dev:
        mx = max(dev)
        print(f"repeat {a} vs {b}: max per-particle position deviation {mx[0]:.3f} at t={mx[1]}; n_common={len(dev)}")
