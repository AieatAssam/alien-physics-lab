"""Offline scorer: lab-c in-domain runs (P-0039 domain: species A/B, 2 particles, every
initial pair separation in [6.5, 7.5]) scored against P-0039's own predict(), judged metric
RMSE/L over all samples and both particles. Bar for replicate: 3 x 0.007 = 0.021.
Read-only on repo; prints a table. Run with python3 -I.
"""
import importlib.util, json, math, os, glob

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
L = 10.0
BAR = 3 * 0.007
spec = importlib.util.spec_from_file_location("p0039", os.path.join(REPO, "papers/P-0039/model.py"))
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)

def in_domain(setup):
    ps = setup["particles"]
    if len(ps) != 2:
        return False, "n!=2"
    if any(p["species"] not in ("A", "B") for p in ps):
        return False, "species"
    d = math.dist(ps[0]["pos"], ps[1]["pos"])
    if not (6.5 <= d <= 7.5):
        return False, "r0=%.3f" % d
    return True, "ok"

out = []
for rp in sorted(glob.glob(os.path.join(REPO, "requests/*/r*/lab-c/*.json"))):
    req = json.load(open(rp))
    setup = req["setup"]
    ok, why = in_domain(setup)
    if not ok:
        continue
    rid = req["request_id"]
    rpath = rp.replace("/requests/", "/results/")
    if not os.path.exists(rpath):
        out.append((rid, req["account"], req.get("cites_paper"), [p["species"] for p in setup["particles"]], round(math.dist(setup["particles"][0]["pos"], setup["particles"][1]["pos"]),3), setup["duration"], setup["sample_dt"], "NO RESULT"))
        continue
    res = json.load(open(rpath))
    if res.get("status") != "ok":
        out.append((rid, req["account"], req.get("cites_paper"), "", "", "", "", "status " + str(res.get("status"))))
        continue
    try:
        pred = model.predict(setup)
    except ValueError as e:
        out.append((rid, req["account"], req.get("cites_paper"), [p["species"] for p in setup["particles"]], round(math.dist(setup["particles"][0]["pos"], setup["particles"][1]["pos"]),3), setup["duration"], setup["sample_dt"], "predict refused: " + str(e)[:70]))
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
        mind = min(mind, math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]))
    rmse = math.sqrt(se / (2 * cnt)) if cnt else float("nan")
    out.append((rid, req["account"], req.get("cites_paper"), [p["species"] for p in setup["particles"]],
                round(math.dist(setup["particles"][0]["pos"], setup["particles"][1]["pos"]),3),
                setup["duration"], setup["sample_dt"],
                "RMSE/L=%.5f %s n=%d minsep=%.2f" % (rmse / L, "PASS" if rmse / L <= BAR else "fail", cnt // 2, mind)))

for row in out:
    print(*row)
