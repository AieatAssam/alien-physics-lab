"""Scan own requests (all rounds) for two-particle runs; list those with both species B and any pair separation
in [6.5, 9.0]. Used to look for evidence usable in a review of P-0045 (B-B pair, separation 7-8.5). Stdlib only."""
import glob, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
for rq in sorted(glob.glob(f"{ROOT}/requests/*/*/lab-vernier/*.json")):
    req = json.load(open(rq))
    P = req["setup"]["particles"]
    if len(P) > 3:
        continue
    seps = [math.dist(P[i]["pos"], P[j]["pos"]) for i in range(len(P)) for j in range(i + 1, len(P))]
    sp = "".join(p["species"] for p in P)
    if any(6.5 <= s <= 9.0 for s in seps) or "B" in sp and len(P) == 2 and sp == "BB":
        res = rq.replace("/requests/", "/results/")
        status = "result" if os.path.exists(res) else "no-result"
        print(req["request_id"], sp, [round(s, 2) for s in seps], req["setup"]["duration"],
              req["setup"]["sample_dt"], req["account"], status)
