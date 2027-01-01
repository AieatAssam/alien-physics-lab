"""Residual RMS (absolute units, per coordinate) vs time bins for one or more runs. Usage: resid_time_2027-01-01.py MODEL.py RID..."""
import json, math, sys, importlib.util
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("m", sys.argv[1]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
edges = [0, 0.03, 0.06, 0.1, 0.15, 0.2, 0.25, 0.3001]
for rid in sys.argv[2:]:
    rq = json.load(open(f"{REPO}/requests/{rid}.json")); rs = json.load(open(f"{REPO}/results/{rid}.json"))
    pred = {round(s["t"], 9): s["particles"] for s in m.predict(rq["setup"])}
    bins = [[0.0, 0] for _ in edges[:-1]]
    for s in rs["samples"]:
        t = round(s["t"], 9)
        for b in range(len(edges) - 1):
            if edges[b] <= t < edges[b + 1]:
                for q in s["particles"]:
                    pp = pred[t][q["id"]]["pos"]
                    for k in range(2):
                        bins[b][0] += (pp[k] - q["pos"][k]) ** 2; bins[b][1] += 1
    print(rid.split("/")[-1], " ".join(f"[{edges[b]:.2f},{edges[b+1]:.2f}):{math.sqrt(v/n):.3f}" for b, (v, n) in enumerate(bins) if n))
