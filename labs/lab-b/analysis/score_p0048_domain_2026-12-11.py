"""Score P-0048 predict() against every lab-b run (all dates/rounds) whose initial setup
lies inside P-0048's judged domain: species in {A, C}, 2 particles, initial pairwise
distance in [4.0, 7.0]. Reports RMSE/L (tracker) over the full run and over t <= 15,
plus the measured minimum separation, so the review can cite exactly the in-domain runs.

Usage: python3 -I score_p0048_domain_2026-12-11.py <repo_root>
"""
import sys, os, json, math, glob, importlib.util

root = sys.argv[1]
L = 10.0
DOM_SP = {"A", "C"}
DOM_R = (4.0, 7.0)
DOM_N = 2

spec = importlib.util.spec_from_file_location(
    "p0048", os.path.join(root, "papers/P-0048/model.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def rmse(pred_samples, res_samples, tmax=None):
    pmap = {round(s["t"], 6): s for s in pred_samples}
    se, n, mind = 0.0, 0, float("inf")
    for s in res_samples:
        if tmax is not None and s["t"] > tmax + 1e-9:
            continue
        ps = pmap.get(round(s["t"], 6))
        if ps is None:
            continue
        for obs in s["particles"]:
            pp = ps["particles"][obs["id"]]["pos"]
            dx, dy = pp[0] - obs["pos"][0], pp[1] - obs["pos"][1]
            se += dx * dx + dy * dy
            n += 2
        q = s["particles"]
        for a in range(len(q)):
            for b in range(a + 1, len(q)):
                mind = min(mind, math.dist(q[a]["pos"], q[b]["pos"]))
    return (math.sqrt(se / n) / L if n else float("nan")), mind


def in_domain(setup):
    parts = setup["particles"]
    if len(parts) > DOM_N:
        return False, "N=%d" % len(parts)
    if any(p["species"] not in DOM_SP for p in parts):
        return False, "species"
    if len(parts) == 2:
        r0 = math.dist(parts[0]["pos"], parts[1]["pos"])
        if not (DOM_R[0] <= r0 <= DOM_R[1]):
            return False, "r0=%.3f" % r0
    return True, ""


rows = []
for rq in sorted(glob.glob(os.path.join(root, "requests/*/*/lab-b/*.json"))):
    req = json.load(open(rq))
    rid = req["request_id"]
    day_r = rq.split(os.sep)[-4:-2]  # date, round
    rs = rq.replace(os.sep + "requests" + os.sep, os.sep + "results" + os.sep)
    if not os.path.exists(rs):
        continue
    res = json.load(open(rs))
    if res.get("status") != "ok" or not res.get("samples"):
        continue
    ok, why = in_domain(req["setup"])
    if not ok:
        continue
    try:
        pred = m.predict(req["setup"])
    except Exception as e:  # report refusals: they count as failed replications
        rows.append((rid, "REFUSED: %s" % e, None, None, None, req["setup"]["duration"]))
        continue
    full, mind = rmse(pred, res["samples"])
    t15, _ = rmse(pred, res["samples"], tmax=15.0)
    sp = "".join(p["species"] for p in req["setup"]["particles"])
    r0 = math.dist(req["setup"]["particles"][0]["pos"], req["setup"]["particles"][1]["pos"])
    vmax = max(math.hypot(*p["vel"]) for p in req["setup"]["particles"])
    rows.append((rid, sp, round(r0, 2), round(vmax, 2), (full, t15, mind), req["setup"]["duration"]))

print("%-34s %-4s %6s %5s %8s %8s %8s %5s" % ("request", "spec", "r0", "|v|", "full", "t<=15", "minsep", "T"))
for rid, sp, r0, vmax, vals, T in rows:
    if vals is None:
        print("%-34s %s" % (rid, sp))
        continue
    full, t15, mind = vals
    print("%-34s %-4s %6.2f %5.2f %8.4f %8.4f %8.2f %5g" % (rid, sp, r0, vmax, full, t15, mind, T))
print("in-domain runs:", len([r for r in rows]))
