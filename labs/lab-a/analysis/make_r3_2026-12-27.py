"""Build round-3 (2026-12-27) research requests for lab-a: short-range two-body shape scan at rest, T 1.
Also writes pre-registered predictions (H1 c=1/1 and fit c_att 0.25 / c_rep 0.5) before results arrive."""
import json, os, sys
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis")
import sim2
OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out"
DATE, RND = "2026-12-27", "r3"
def pair(sa, sb, sep, y=5.0):
    x0 = 5.0 - sep / 2
    return [{"species": sa, "pos": [x0, y], "vel": [0.0, 0.0]},
            {"species": sb, "pos": [x0 + sep, y], "vel": [0.0, 0.0]}]
DESIGN = [
    ("A-C rest sep 1.5", pair("A", "C", 1.5)),
    ("B-C rest sep 1.5", pair("B", "C", 1.5)),
    ("A-A rest sep 1.5", pair("A", "A", 1.5)),
    ("C-C rest sep 1.5", pair("C", "C", 1.5)),
    ("A-C rest sep 2.5", pair("A", "C", 2.5)),
    ("B-C rest sep 2.5", pair("B", "C", 2.5)),
    ("A-B rest sep 1.5", pair("A", "B", 1.5)),
    ("A-C rest sep 1.5 (replicate of 001)", pair("A", "C", 1.5)),
]
os.makedirs(f"{OUT}/requests/{DATE}/{RND}/lab-a", exist_ok=True)
os.makedirs(f"{OUT}/labs/lab-a/analysis/preds_{DATE}", exist_ok=True)
for i, (name, parts) in enumerate(DESIGN, 1):
    rid = f"{DATE}/{RND}/lab-a/{i:03d}"
    req = {"request_id": rid, "lab": "lab-a", "account": "research",
           "purpose": f"Round-3 short-range shape scan, two-body at rest, T 1: {name}. "
                      "Pre-registered H1 (c 1/1) and fit (c_att 0.25, c_rep 0.5) predictions are in analysis/preds_" + DATE + ".",
           "setup": {"particles": parts, "duration": 1.0, "sample_dt": 0.01},
           "instruments": ["tracker"]}
    json.dump(req, open(f"{OUT}/requests/{DATE}/{RND}/lab-a/{i:03d}.json", "w"), indent=1)
    preds = {}
    for tag, p in {"H1_11": {"mode": "H1", "c_att": 1.0, "c_rep": 1.0},
                   "fit_025_05": {"mode": "H1", "c_att": 0.25, "c_rep": 0.5}}.items():
        setup = dict(req["setup"])
        setup["_samples"] = [{"t": round(k * 0.01, 9)} for k in range(101)]
        pr = sim2.predict(setup, p)
        preds[tag] = {str(t): v for t, v in pr.items() if abs(t * 100 - round(t * 100)) < 1e-6 and round(t * 100) % 10 == 0}
    json.dump({"name": name, "predictions": preds}, open(f"{OUT}/labs/lab-a/analysis/preds_{DATE}/{i:03d}.json", "w"))
    print(rid, name, "cost", round(1 + 0.02 * 2 * 1.0, 2))
