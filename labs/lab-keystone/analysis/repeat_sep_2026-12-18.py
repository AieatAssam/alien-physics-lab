import json, math, sys
base = "results/2026-12-16/r3/lab-keystone/"
runs = {}
for n in ["001", "002", "003", "004"]:
    d = json.load(open(base + n + ".json"))
    runs[n] = d
for n, d in runs.items():
    s = d["samples"]
    out = []
    for k in range(0, len(s), 20):
        p = s[k]["particles"]
        dist = math.dist(p[0]["pos"], p[1]["pos"])
        out.append(f"{s[k]['t']:.2f}:{dist:.2f}")
    print(n, "cost", d.get("cost"), " ".join(out))
