"""Lab-a (Plumbline): score 2026-12-24 r3 runs 001-020 against the frozen law (H1).
Same method as score_2026-12-24_r2.py. Bars: hold <= 0.012, fail > 0.03.
Run: python3 -I score_2026-12-24_r3.py"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
LAW = os.path.join(ROOT, "labs/lab-a/analysis/design_2026-12-23_r3.py")
spec = importlib.util.spec_from_file_location("d", LAW)
d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
L = 10.0
def score(rq, rs):
    law = d.run(rq["setup"]); k = len(rq["setup"]["particles"])
    s = c = 0.0; minsep = 9e9
    for smp in rs["samples"]:
        t = round(smp["t"], 9)
        pts = [p["pos"] for p in sorted(smp["particles"], key=lambda q: q["id"])]
        for i in range(k):
            for j in range(i + 1, k): minsep = min(minsep, math.dist(pts[i], pts[j]))
        if t not in law: continue
        for i in range(k):
            s += (law[t][i][0] - pts[i][0]) ** 2 + (law[t][i][1] - pts[i][1]) ** 2; c += 2
    return math.sqrt(s / c) / L, minsep, rs["samples"][-1]["t"]
out = {}
for n in range(1, 21):
    key = f"{n:03d}"
    rq = json.load(open(os.path.join(ROOT, f"requests/2026-12-24/r3/lab-a/{key}.json")))
    rs = json.load(open(os.path.join(ROOT, f"results/2026-12-24/r3/lab-a/{key}.json")))
    if rs.get("status", "ok") != "ok": print(key, "status", rs.get("status")); continue
    err, ms, tend = score(rq, rs)
    out[key] = err
    v = "HOLDS" if err <= 0.012 else ("FAILS" if err > 0.03 else "inconclusive")
    print(f"{key} {rq['purpose'][:40]!r} N={len(rq['setup']['particles'])} T={rq['setup']['duration']} tend={tend} RMSE/L={err:.4f} min_meas_sep={ms:.3f} -> {v}")
for a, b in [(f"{i:03d}", f"{i+1:03d}") for i in range(1, 21, 2)]:
    if a in out and b in out: print(f"repeat {a}/{b}: |diff| = {abs(out[a]-out[b]):.4f}")
