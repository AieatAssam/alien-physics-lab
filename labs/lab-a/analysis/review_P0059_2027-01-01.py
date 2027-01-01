"""Review check for P-0059 on 2027-01-01 r1 lab-a 001-003.
Usage: python3 -I review_P0059_2027-01-01.py MODEL.py
Prints in-domain checks and RMSE/L by time window for each run."""
import json, math, sys, importlib.util, os
BASE = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("m", sys.argv[1]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for n in ["001", "002", "003"]:
    rq = json.load(open(f"{BASE}/requests/2027-01-01/r1/lab-a/{n}.json"))
    rs = json.load(open(f"{BASE}/results/2027-01-01/r1/lab-a/{n}.json"))
    P = rq["setup"]["particles"]
    seps = [math.dist(P[i]["pos"], P[j]["pos"]) for i in range(len(P)) for j in range(i + 1, len(P))]
    sp = sorted(set(p["species"] for p in P))
    inside = all(0 <= c <= 10 for p in P for c in p["pos"])
    print(f"{n}: N={len(P)} species={sp} min_sep={min(seps):.3f} max_sep={max(seps):.3f} in_box={inside} status={rs.get('status')}")
    pred = {round(s["t"], 9): s["particles"] for s in m.predict(rq["setup"])}
    windows = [(0, 2), (2, 5), (5, 10), (10, 20), (20, 30.01)]
    acc = {w: [0.0, 0] for w in windows}
    for s in rs["samples"]:
        t = round(s["t"], 9)
        if t not in pred: continue
        for q in s["particles"]:
            pp = pred[t][q["id"]]["pos"]
            e = sum((pp[k] - q["pos"][k]) ** 2 for k in range(2))
            for w in windows:
                if w[0] <= t <= w[1] if w[0] == 0 else w[0] < t <= w[1]:
                    acc[w][0] += e; acc[w][1] += 2
    out = []
    for w in windows:
        s_, c = acc[w]
        out.append(f"t{w[0]}-{w[1]}: {math.sqrt(s_/c)/10:.4f}" if c else f"t{w[0]}-{w[1]}: n/a")
    print("   " + "  ".join(out))
