"""Lab-a (Plumbline): score 2026-12-24 r2 lab-a runs 001-010 against the frozen pair-sum law
(labs/lab-a/analysis/design_2026-12-23_r3.py, the frozen law). Pre-registered bars: RMSE/L <= 0.012 holds, > 0.03 fails.
Also reports min measured separation and repeat agreement (pairs 001/002, 003/004, ...).
Run: python3 -I score_2026-12-24_r2.py"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
LAW = os.path.join(ROOT, "labs/lab-a/analysis/design_2026-12-23_r3.py")  # the frozen law itself
spec = importlib.util.spec_from_file_location("d", LAW)
d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
L = 10.0
def load(n):
    rq = json.load(open(os.path.join(ROOT, f"requests/2026-12-24/r2/lab-a/{n}.json")))
    rs = json.load(open(os.path.join(ROOT, f"results/2026-12-24/r2/lab-a/{n}.json")))
    return rq, rs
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
    return math.sqrt(s / c) / L, minsep, len(rs["samples"]), rs["samples"][-1]["t"]
if __name__ == "__main__":
    out = {}
    for n in range(1, 11):
        key = f"{n:03d}"
        rq, rs = load(key)
        if rs.get("status", "ok") != "ok": print(key, "status", rs.get("status"), rs.get("reason")); continue
        err, ms, ns, tend = score(rq, rs)
        out[key] = err
        v = "HOLDS" if err <= 0.012 else ("FAILS" if err > 0.03 else "inconclusive")
        print(f"{key} N={len(rq['setup']['particles'])} T={rq['setup']['duration']} dt={rq['setup']['sample_dt']} "
              f"samples={ns} tend={tend} RMSE/L={err:.4f} min_meas_sep={ms:.3f} cost={rs['cost']} -> {v}")
    for a, b in [("001", "002"), ("003", "004"), ("005", "006"), ("007", "008"), ("009", "010")]:
        if a in out and b in out: print(f"repeat {a}/{b}: |diff| = {abs(out[a]-out[b]):.4f}")
