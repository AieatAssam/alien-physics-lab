"""Design lab-vernier's review runs of P-0047 (A-C repulsive pair law, sep 4-7, moving, T<=30).

Writes out/requests/2026-12-11/r2/lab-vernier/00N.json (account review, cites_paper P-0047) and
out/labs/lab-vernier/analysis/predictions_p0047_review_2026-12-11.json (P-0047 predict() output summary,
pre-registered before any result). Run: python3 -I design_p0047_review_2026-12-11.py <repo_root>
"""
import importlib.util
import json
import math
import os
import sys

root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p0047", os.path.join(root, "papers/P-0047/model.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

DATE, ROUND, LAB = "2026-12-11", "r2", "lab-vernier"
c30 = 30.0
dt30 = 0.015  # 2000 samples
dt10 = 0.01

def A(pos, vel):
    return {"species": "A", "pos": pos, "vel": vel}

def C(pos, vel):
    return {"species": "C", "pos": pos, "vel": vel}

th = math.radians(30)
runs = [
    ("Edge sep 4.0, parting motion at 0.3, walls in play, T30: lower edge, long run with reflections.",
     [A([3.0, 3.0], [0.0, -0.3]), C([3.0, 7.0], [0.0, 0.3])], c30, dt30),
    ("Head-on approach at speed 1.5 from sep 4.0, T30: repulsive rebound after closest approach, then wall returns.",
     [A([3.0, 5.0], [1.5, 0.0]), C([7.0, 5.0], [-1.5, 0.0])], c30, dt30),
    ("Upper edge sep 7.0, opposite perpendicular motion at 0.6, T30: edge of the separation range while moving.",
     [A([1.5, 5.0], [0.0, 0.6]), C([8.5, 5.0], [0.0, -0.6])], c30, dt30),
    ("Oblique motion at sep 5.5 (30 deg), unequal velocities, T30: mid-range, both particles moving.",
     [A([2.0, 2.0], [0.8, 0.2]), C([2.0 + 5.5 * math.cos(th), 2.0 + 5.5 * math.sin(th)], [-0.4, 0.6])], c30, dt30),
    ("Fast tangential pair at sep 6.0 with speed 1.0, T30: velocity-dependent residual at larger separation.",
     [A([2.0, 5.0], [0.0, 1.0]), C([8.0, 5.0], [0.0, -1.0])], c30, dt30),
    ("Sep 4.0 oblique approach at speed 1.0, T10: short run at the lower edge with an approach component.",
     [A([3.0, 3.0], [0.6, 0.8]), C([3.0 + 4.0 * math.cos(math.radians(90)), 3.0 + 4.0], [-0.6, -0.8])], 10.0, dt10),
]

os.makedirs(os.path.join(root, "out/requests", DATE, ROUND, LAB), exist_ok=True)
preds = []
total = 0.0
for i, (purpose, parts, dur, dt) in enumerate(runs, start=1):
    rid = f"{DATE}/{ROUND}/{LAB}/{i:03d}"
    d0 = math.dist(parts[0]["pos"], parts[1]["pos"])
    assert 4.0 <= d0 <= 7.0, (rid, d0)
    req = {
        "request_id": rid,
        "lab": LAB,
        "account": "review",
        "cites_paper": "P-0047",
        "purpose": "Review of P-0047 (moving, long run, in domain): " + purpose,
        "setup": {"particles": parts, "duration": dur, "sample_dt": dt},
        "instruments": ["tracker"],
    }
    total += 1 + 0.02 * len(parts) * dur
    path = os.path.join(root, "out/requests", DATE, ROUND, LAB, f"{i:03d}.json")
    with open(path, "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
    samples = mod.predict(req["setup"])
    last = samples[-1]["particles"]
    seps = [math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]) for s in samples]
    preds.append({
        "request_id": rid, "initial_sep": round(d0, 4), "duration": dur,
        "predicted_min_sep": round(min(seps), 4), "predicted_final_pos": [last[0]["pos"], last[1]["pos"]],
    })
print("review cost (estimate):", round(total, 2), "of 15.0")
with open(os.path.join(root, "out/labs/lab-vernier/analysis/predictions_p0047_review_2026-12-11.json"), "w") as f:
    json.dump({"claim": "P-0047-c1", "predicted_error_bar": 0.024, "runs": preds}, f, indent=2)
    f.write("\n")
for p in preds:
    print(p["request_id"], p["initial_sep"], p["duration"], p["predicted_min_sep"])
