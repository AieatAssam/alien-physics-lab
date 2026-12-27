"""Score pending 2026-12-26 r3 lab-a runs (001-004, 007) with the H1/H2 pair law, truncated at several times."""
import json, math, sys
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis")
import sim2
BASE = "/home/runner/work/alien-physics-lab/alien-physics-lab"

def trunc_score(req, res, p, tmax):
    setup = dict(req["setup"])
    samples = [s for s in res["samples"] if s["t"] <= tmax + 1e-9]
    setup["_samples"] = samples
    pred = sim2.predict(setup, p)
    se = n = 0
    for s in samples:
        t = round(s["t"], 9)
        if t not in pred:
            continue
        for q in s["particles"]:
            for k in range(2):
                se += (pred[t][q["id"]][k] - q["pos"][k]) ** 2
                n += 1
    return math.sqrt(se / n) / 10 if n else float("nan")

models = {"H1": {"mode": "H1", "c_att": 1.0, "c_rep": 1.0},
          "H2": {"mode": "H1", "c_att": 1.0, "c_rep": 0.6}}
for rid in sys.argv[1:]:
    req = json.load(open(f"{BASE}/requests/2026-12-26/r3/lab-a/{rid}.json"))
    res = json.load(open(f"{BASE}/results/2026-12-26/r3/lab-a/{rid}.json"))
    T = req["setup"]["duration"]
    print(rid, "T", T, "cost", res.get("cost"), "events", len(res.get("events", [])))
    for name, p in models.items():
        vals = [trunc_score(req, res, p, t) for t in (0.5, 1.0, 2.0, T)]
        print("  ", name, " ".join(f"T<={t}:{v:.4f}" for t, v in zip((0.5, 1.0, 2.0, T), vals)))
