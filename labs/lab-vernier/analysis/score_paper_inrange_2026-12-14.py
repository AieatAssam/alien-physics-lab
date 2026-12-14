"""Score a paper's predict() against lab-vernier's own runs that lie inside that paper's claim domain.

Read-only use of papers/<P>/model.py and claim.json. Selects every 2026-*/r*/lab-vernier request whose
setup is in the claim domain (species in list, particle count <= max_particles, every pairwise initial
distance within r_range), runs predict(setup) and compares it with the measured tracker samples.

Error per run = RMSE over (sample, particle, coordinate) divided by the chamber side L = 10.
Reported at t <= 5, t <= 15 and at the full duration, with the final-time error.

Usage: python3 -I score_paper_inrange_2026-12-14.py <repo root> <P-nnnn> [claim_id]
"""
import glob
import json
import math
import os
import sys

ROOT, PID = sys.argv[1], sys.argv[2]
CLAIM_ID = sys.argv[3] if len(sys.argv) > 3 else None
L = 10.0

paper_dir = os.path.join(ROOT, "papers", PID)
claim_doc = json.load(open(os.path.join(paper_dir, "claim.json")))
claim = claim_doc["claims"][0] if CLAIM_ID is None else [c for c in claim_doc["claims"] if c["claim_id"] == CLAIM_ID][0]
dom = claim["domain"]
lo, hi = dom["r_range"]

ns = {}
exec(compile(open(os.path.join(paper_dir, "model.py")).read(), "model.py", "exec"), ns)
predict = ns["predict"]


def in_domain(setup):
    ps = setup["particles"]
    if len(ps) > dom["max_particles"]:
        return False
    if any(p["species"] not in dom["species"] for p in ps):
        return False
    for i in range(len(ps)):
        for j in range(i + 1, len(ps)):
            r = math.dist(ps[i]["pos"], ps[j]["pos"])
            if not (lo - 1e-9 <= r <= hi + 1e-9):
                return False
    return True


rows = []
for rq in sorted(glob.glob(os.path.join(ROOT, "requests", "*", "*", "lab-vernier", "*.json"))):
    req = json.load(open(rq))
    if not in_domain(req["setup"]):
        continue
    rid = req["request_id"]
    rs = rq.replace(os.path.join(ROOT, "requests"), os.path.join(ROOT, "results"))
    if not os.path.exists(rs):
        continue
    res = json.load(open(rs))
    if res.get("status") != "ok" or not res.get("samples"):
        continue
    try:
        pred = predict(req["setup"])
    except Exception as e:  # a refusal is a failed replication; report it
        rows.append((rid, req["account"], None, "REFUSED: %s" % e))
        continue
    pmap = {round(s["t"], 9): s for s in pred}
    sq = []  # (t, squared error per coordinate summed over particles)
    for s in res["samples"]:
        t = round(s["t"], 9)
        if t not in pmap:
            continue
        ps = pmap[t]["particles"]
        obs = {p["id"]: p["pos"] for p in s["particles"]}
        e2 = 0.0
        n = 0
        for p in ps:
            if p["id"] not in obs:
                continue
            ox, oy = obs[p["id"]]
            e2 += (p["pos"][0] - ox) ** 2 + (p["pos"][1] - oy) ** 2
            n += 2
        if n:
            sq.append((t, e2, n))

    def rmse_upto(tmax):
        pts = [(e, n) for t, e, n in sq if t <= tmax + 1e-9]
        if not pts:
            return float("nan")
        return math.sqrt(sum(e for e, _ in pts) / sum(n for _, n in pts)) / L

    dur = req["setup"]["duration"]
    rows.append((rid, req["account"], dur, rmse_upto(5), rmse_upto(15), rmse_upto(dur),
                 "".join(p["species"] for p in req["setup"]["particles"])))

print("paper", PID, "claim", claim["claim_id"], "domain", dom, "predicted_error", claim["predicted_error"])
print("%-28s %-8s %-18s %6s %8s %8s %8s" % ("request", "account", "species", "T", "t<=5", "t<=15", "full"))
for r in rows:
    if r[2] is None:
        print("%-28s %-8s %s" % (r[0], r[1], r[3]))
        continue
    rid, acct, dur, e5, e15, efull, sp = r
    print("%-28s %-8s %-18s %6.1f %8.4f %8.4f %8.4f" % (rid, acct, sp, dur, e5, e15, efull))
ok = [r for r in rows if r[2] is not None]
print("in-domain runs scored:", len(ok))
print("runs with full error <= 3*predicted_error:", sum(1 for r in ok if r[5] <= 3 * claim["predicted_error"]))
print("runs with full error >  3*predicted_error:", sum(1 for r in ok if r[5] > 3 * claim["predicted_error"]))
