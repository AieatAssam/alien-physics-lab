"""Design and pre-register round-3 requests for lab-keystone (2026-12-28).

Question: how does P-0055-c1 error grow with duration in its own domain (N 3-4, A/B/C, all pairs in [3.5, 9])?
R1 (2026-12-28/r1/lab-keystone/001) missed the 0.12 clean bar at 0.150 with a late C-C collapse (t ~28).
This batch measures the error distribution at T 30 on random in-domain layouts, before any claim revision.

Writes requests to out/requests/2026-12-28/r3/lab-keystone/NNN.json and the pre-registration to
out/labs/lab-keystone/analysis/preregister_r3_2026-12-28.json. Run: python3 -B -I design_r3_2026-12-28.py
"""
import importlib.util
import json
import math
import os
import random

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT = REPO + "/out"
DATE = "2026-12-28"
ROUND = "r3"
LAB = "lab-keystone"
SAMPLE_DT = 0.1
DURATION = 30.0

spec = importlib.util.spec_from_file_location("p55", REPO + "/papers/P-0055/model.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

RUNS = [4] * 8 + [3] * 2
rng = random.Random(20261228 + 3)


def layout(n):
    for _ in range(20000):
        sp = [rng.choice("ABC") for _ in range(n)]
        pos = [[rng.uniform(1.0, 9.0), rng.uniform(1.0, 9.0)] for _ in range(n)]
        vel = [[rng.uniform(-0.6, 0.6), rng.uniform(-0.6, 0.6)] for _ in range(n)]
        pos = [[round(x, 3), round(y, 3)] for x, y in pos]
        ok = all(3.5 <= math.dist(pos[i], pos[j]) <= 9.0 for i in range(n) for j in range(i + 1, n))
        if ok and len(set(sp)) >= 2:
            return [{"species": s, "pos": p, "vel": [round(v[0], 3), round(v[1], 3)]} for s, p, v in zip(sp, pos, vel)]
    raise RuntimeError("no layout")


def minsep(samples):
    best = (1e9, None, None)
    for s in samples:
        p = s["particles"]
        for i in range(len(p)):
            for j in range(i + 1, len(p)):
                d = math.dist(p[i]["pos"], p[j]["pos"])
                if d < best[0]:
                    best = (d, s["t"], p[i]["species"] + p[j]["species"])
    return best


def first_below(samples, thr=2.5):
    for s in samples:
        p = s["particles"]
        for i in range(len(p)):
            for j in range(i + 1, len(p)):
                if math.dist(p[i]["pos"], p[j]["pos"]) < thr:
                    return s["t"]
    return None


os.makedirs(f"{OUT}/requests/{DATE}/{ROUND}/{LAB}", exist_ok=True)
os.makedirs(f"{OUT}/labs/{LAB}/analysis", exist_ok=True)
prereg = {}
total = 0.0
for k, n in enumerate(RUNS, start=1):
    rid = f"{DATE}/{ROUND}/{LAB}/{k:03d}"
    parts = layout(n)
    setup = {"particles": parts, "duration": DURATION, "sample_dt": SAMPLE_DT}
    samples = m.predict(setup)
    ms, tm, pair = minsep(samples)
    fb = first_below(samples)
    cost = 1 + 0.02 * n * DURATION
    total += cost
    req = {
        "request_id": rid,
        "lab": LAB,
        "account": "research",
        "purpose": (f"Pre-registered in-domain duration test of P-0055-c1 (A/B/C, {n} particles, all pairs in [3.5, 9]), "
                    f"T {DURATION:g}, random layout. Predicted min sep {ms:.3f} at t {tm:.2f} ({pair}), "
                    f"first below 2.5: {fb}. Tests whether error grows past 0.12 on long clean runs (R1 missed at 0.150)."),
        "setup": setup,
        "instruments": ["tracker", "census"],
    }
    with open(f"{OUT}/requests/{DATE}/{ROUND}/{LAB}/{k:03d}.json", "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
    prereg[rid] = {
        "n": n,
        "species": "".join(p["species"] for p in parts),
        "init_pair_dist_min": round(min(math.dist(parts[i]["pos"], parts[j]["pos"]) for i in range(n) for j in range(i + 1, n)), 3),
        "init_pair_dist_max": round(max(math.dist(parts[i]["pos"], parts[j]["pos"]) for i in range(n) for j in range(i + 1, n)), 3),
        "pred_min_sep": round(ms, 3),
        "pred_min_t": round(tm, 2),
        "pred_min_pair": pair,
        "pred_first_below_2.5": fb,
        "cost": cost,
    }

prereg["_total_cost"] = round(total, 2)
prereg["_budget_remaining_before"] = 36.6
with open(f"{OUT}/labs/{LAB}/analysis/preregister_r3_2026-12-28.json", "w") as f:
    json.dump(prereg, f, indent=2)
    f.write("\n")
print("filed", len(RUNS), "requests; total cost", round(total, 2))
