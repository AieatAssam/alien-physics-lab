"""Score round-1 2026-12-11 research 001-010 (lawlib pair law) and review 011-017 (P-0047 predict).
Usage: python3 -I score_r1_2026-12-11.py <repo_root>
"""
import sys, os, json, math, importlib.util
root = sys.argv[1]
sys.path.insert(0, os.path.join(root, "labs/lab-b/analysis"))
import lawlib
L = 10.0

def rmse_pred(pred_samples, res_samples, tmax=None):
    se, n, mind = 0.0, 0, float("inf")
    pmap = {round(s["t"], 6): s for s in pred_samples}
    for s in res_samples:
        if tmax is not None and s["t"] > tmax + 1e-9:
            continue
        ps = pmap.get(round(s["t"], 6))
        if ps is None:
            continue
        for obs in s["particles"]:
            i = obs["id"]
            pp = ps["particles"][i]["pos"]
            dx, dy = pp[0] - obs["pos"][0], pp[1] - obs["pos"][1]
            se += dx * dx + dy * dy; n += 2
        q = s["particles"]
        for a in range(len(q)):
            for b in range(a + 1, len(q)):
                mind = min(mind, math.dist(q[a]["pos"], q[b]["pos"]))
    return (math.sqrt(se / n) / L if n else float("nan")), mind

# P-0047 predict
spec = importlib.util.spec_from_file_location("p0047", os.path.join(root, "papers/P-0047/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

rq = os.path.join(root, "requests/2026-12-11/r1/lab-b")
rs = os.path.join(root, "results/2026-12-11/r1/lab-b")

print("== research 001-010 (lawlib flat pair law)")
for n in ["%03d" % i for i in range(1, 11)]:
    req = json.load(open(os.path.join(rq, n + ".json")))
    res = json.load(open(os.path.join(rs, n + ".json")))
    if res.get("status", "ok") not in ("ok",) or not res.get("samples"):
        print(n, "status", res.get("status"), "events", len(res.get("events", []))); continue
    full = lawlib.score(os.path.join(rq, n + ".json"), os.path.join(rs, n + ".json"))
    t5 = lawlib.score(os.path.join(rq, n + ".json"), os.path.join(rs, n + ".json"), tmax=5.0)
    print(n, "N=%d T=%g full=%.4f t<=5=%.4f minsep=%.2f(t=%s) purpose=%s" % (
        len(req["setup"]["particles"]), req["setup"]["duration"], full["rmse_over_L"], t5["rmse_over_L"],
        full["min_sep_meas"], full["t_min"], req["purpose"][:60]))

print("== review 011-017 (P-0047 predict)")
for n in ["%03d" % i for i in range(11, 18)]:
    req = json.load(open(os.path.join(rq, n + ".json")))
    res = json.load(open(os.path.join(rs, n + ".json")))
    if not res.get("samples"):
        print(n, "no samples", res.get("status")); continue
    try:
        pred = m.predict(req["setup"])
    except Exception as e:
        print(n, "predict raised", e); continue
    ps = pred["samples"] if isinstance(pred, dict) else pred
    full, mind = rmse_pred(ps, res["samples"])
    print(n, "full=%.4f minsep_meas=%.2f purpose=%s" % (full, mind, req["purpose"][:50]))
