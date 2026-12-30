"""Score round-3 grazing requests 2026-12-29/r3/lab-c/001-006: pair separation at fixed times.
Usage: python3 -I score_r3_2026-12-29.py <repo_root>
"""
import json, math, os, sys
root = sys.argv[1]
for i in range(1, 7):
    r = f"{i:03d}"
    res = json.load(open(os.path.join(root, "results/2026-12-29/r3/lab-c", r + ".json")))
    req = json.load(open(os.path.join(root, "requests/2026-12-29/r3/lab-c", r + ".json")))
    seps = [(s["t"], math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"])) for s in res["samples"]]
    def at(tt):
        return min(seps, key=lambda p: abs(p[0] - tt))[1]
    tmin, dmin = min(seps, key=lambda p: p[1])
    sp = "".join(p["species"] for p in req["setup"]["particles"])
    v = [p["vel"] for p in req["setup"]["particles"]]
    print(json.dumps({"req": r, "species": sp, "vel": v, "min_sep": round(dmin, 3), "t_min": tmin,
                      "sep_t1": round(at(1.0), 3), "sep_t2": round(at(2.0), 3), "sep_t3": round(at(3.0), 3),
                      "sep_end": round(seps[-1][1], 3), "t_end": seps[-1][0]}))
