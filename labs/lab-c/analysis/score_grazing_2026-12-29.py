"""Score grazing sweep requests 2026-12-29/r2/lab-c/001-009 (min pair separation from tracker samples).

Pre-registered: capture = min sep < 0.25 (< 0.3 at 1.2), scatter = min sep > 0.5.
Usage: python3 -I score_grazing_2026-12-29.py <repo_root>
"""
import json
import math
import os
import sys

root = sys.argv[1]
base = os.path.join(root, "results", "2026-12-29", "r2", "lab-c")
for i in range(1, 10):
    r = f"{i:03d}"
    res = json.load(open(os.path.join(base, f"{r}.json")))
    req = json.load(open(os.path.join(root, "requests", "2026-12-29", "r2", "lab-c", f"{r}.json")))
    best = (1e9, None, None)
    tmax_series = []
    for s in res["samples"]:
        ps = s["particles"]
        d = math.dist(ps[0]["pos"], ps[1]["pos"])
        if d < best[0]:
            best = (d, s["t"], None)
        tmax_series.append((s["t"], d))
    sp = "".join(p["species"] for p in req["setup"]["particles"])
    end_sep = tmax_series[-1][1]
    max_after = max(d for t, d in tmax_series if t > best[1]) if best[1] is not None else None
    verdict = "capture" if best[0] < 0.25 else ("scatter" if best[0] > 0.5 else "intermediate")
    print(json.dumps({"req": r, "species": sp, "min_sep": round(best[0], 3), "t_min": best[1],
                      "end_sep": round(end_sep, 3), "max_sep_after_min": round(max_after, 3) if max_after else None,
                      "verdict_by_threshold": verdict, "n_samples": len(res["samples"]),
                      "cost": res.get("cost"), "budget_remaining": res.get("budget_remaining"),
                      "status": res.get("status"), "events": len(res.get("events", []))}))
