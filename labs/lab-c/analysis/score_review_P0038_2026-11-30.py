"""Pre-registered scorer for the P-0038 review (requests 2026-11-30/r3/lab-c/001-006).

Judged metric per run: RMSE between the paper's predict() positions and measured positions, divided by L = 10.
Bar: 3 x 0.007 = 0.021. Verdict rule as written in labs/lab-c/NOTEBOOK.md (pre-registered 2026-11-30 round 3).
"""
import importlib.util, json, math, os, sys

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
L = 10.0
BAR = 3 * 0.007
spec = importlib.util.spec_from_file_location("p0038", os.path.join(REPO, "papers/P-0038/model.py"))
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)

RUNS = {
    "001": ("2.5 horizontal, T 0.8", "edge"),
    "002": ("3.25 horizontal, T 1.6", "edge"),
    "003": ("5.0 horizontal, T 4.0", "mid"),
    "004": ("7.0 horizontal, T 8.0", "mid"),
    "005": ("9.0 horizontal, T 14.0", "edge"),
    "006": ("5.0 diagonal, T 4.0", "mid"),
}

def req_setup(n):
    p = os.path.join(REPO, "out/requests/2026-11-30/r3/lab-c", n + ".json")
    if not os.path.exists(p):
        p = os.path.join(REPO, "requests/2026-11-30/r3/lab-c", n + ".json")
    return json.load(open(p))["setup"]

rows = {}
for n in RUNS:
    res = json.load(open(os.path.join(REPO, "results/2026-11-30/r3/lab-c", n + ".json")))
    if res.get("status") != "ok":
        rows[n] = {"error": "status " + str(res.get("status"))}
        continue
    setup = req_setup(n)
    try:
        pred = model.predict(setup)
    except ValueError as e:
        rows[n] = {"error": "predict refused: " + str(e)}
        continue
    pm = {round(s["t"], 6): s for s in pred}
    se, cnt, mind = 0.0, 0, 1e9
    for s in res["samples"]:
        t = round(s["t"], 6)
        if t not in pm:
            continue
        for a, b in zip(s["particles"], pm[t]["particles"]):
            if "pos" not in a:
                continue
            dx = a["pos"][0] - b["pos"][0]; dy = a["pos"][1] - b["pos"][1]
            se += dx * dx + dy * dy; cnt += 1
        d = math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"])
        mind = min(mind, d)
    rmse = math.sqrt(se / (2 * cnt)) if cnt else float("nan")
    rows[n] = {"n_samples": cnt // 2, "rmse_over_L": rmse / L, "pass": rmse / L <= BAR,
               "min_meas_sep": mind, "events": res.get("events", [])}

for n, r in rows.items():
    print(n, RUNS[n][0], RUNS[n][1], json.dumps(r))

passing = [n for n, r in rows.items() if r.get("pass")]
mid_pass = [n for n in passing if RUNS[n][1] == "mid"]
edge_fail = [n for n in RUNS if RUNS[n][1] == "edge" and not rows[n].get("pass")]
all_fail = all(rows[n].get("pass") is False for n in RUNS)
if len(passing) >= 3 and mid_pass:
    verdict = "replicated"
elif all(rows[n].get("pass") is not None for n in ["003", "004", "006"]) and all(rows[n]["pass"] for n in ["003", "004", "006"]) and edge_fail:
    verdict = "narrowed"
elif all_fail:
    verdict = "falsified"
else:
    verdict = "inconclusive"
print("passing:", passing, "edge_fail:", edge_fail, "verdict:", verdict)
