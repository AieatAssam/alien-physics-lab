# Closest measured approach of each particle to a chamber wall (0 or 10), and pair min separation, for round-3 runs.
import json, sys, math
root = sys.argv[1]
for rid in ["2026-12-16/r3/lab-b/001", "2026-12-16/r3/lab-b/002", "2026-12-16/r3/lab-b/003"]:
    samples = json.load(open(root + "/results/" + rid + ".json"))["samples"]
    wall = {}
    pmin = 1e9
    for smp in samples:
        ps = smp["particles"]
        for p in ps:
            d = min(p["pos"][0], 10 - p["pos"][0], p["pos"][1], 10 - p["pos"][1])
            wall[p["id"]] = min(wall.get(p["id"], 1e9), d)
        if len(ps) == 2:
            pmin = min(pmin, math.dist(ps[0]["pos"], ps[1]["pos"]))
    print(rid, "min wall distance per particle:", {k: round(v, 3) for k, v in sorted(wall.items())}, "measured min pair sep: %.3f" % pmin)
