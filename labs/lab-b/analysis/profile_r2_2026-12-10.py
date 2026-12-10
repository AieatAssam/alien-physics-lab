"""Per-time error profile and triangle side for round-2 runs. python3 -I <this> <repo_root>"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lawlib
root = sys.argv[1]
REQ = os.path.join(root, "requests/2026-12-10/r2/lab-b")
RES = os.path.join(root, "results/2026-12-10/r2/lab-b")
L = 10.0
for rid in ["001", "002", "003", "004", "005"]:
    d = json.load(open(f"{REQ}/{rid}.json"))
    res = json.load(open(f"{RES}/{rid}.json"))
    parts = d["setup"]["particles"]
    pos0 = [p["pos"] for p in parts]; vel0 = [p["vel"] for p in parts]; sp = [p["species"] for p in parts]
    samples = res["samples"]; times = [s["t"] for s in samples]
    pred = lawlib.simulate(pos0, vel0, sp, times, "flat")
    buckets = {}
    for s, pp in zip(samples, pred):
        for o in s["particles"]:
            i = o["id"]
            e2 = (pp[i][0]-o["pos"][0])**2 + (pp[i][1]-o["pos"][1])**2
            b = int(s["t"] // 5) * 5
            buckets.setdefault(b, []).append(e2)
    prof = " ".join(f"t{b}-{b+5}:{math.sqrt(sum(v)/(2*len(v)))/L:.4f}" for b, v in sorted(buckets.items()))
    print(rid, prof)
    if rid in ("003", "004"):
        sides = []
        for s in samples:
            ps = [p["pos"] for p in s["particles"]]
            sides.append(max(math.dist(ps[a], ps[b]) for a in range(3) for b in range(a+1, 3)))
        print("  side (max pair dist) by 5-unit bins:",
              " ".join(f"{int(k)}:{sum(sides[i] for i,t in enumerate(times) if int(t//5)==k)/max(1,sum(1 for t in times if int(t//5)==k)):.3f}" for k in range(6)))
