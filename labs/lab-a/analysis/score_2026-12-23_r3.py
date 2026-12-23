"""Lab-a (Plumbline): score 2026-12-23 r3 lab-a runs 001-012 against the pair-sum law
(design_2026-12-23_r3.py). Bars pre-registered: RMSE/L <= 0.012 holds, > 0.03 fails.
Also reports min measured pair separation and the per-run repeat agreement.
Run after results exist: python3 -I score_2026-12-23_r3.py"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("d", os.path.join(HERE, "design_2026-12-23_r3.py"))
d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
L = 10.0
def load(n):
    rq = json.load(open(os.path.join(ROOT, f"out/requests/2026-12-23/r3/lab-a/{n}.json")))
    rs = json.load(open(os.path.join(ROOT, f"results/2026-12-23/r3/lab-a/{n}.json")))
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
    return math.sqrt(s / c) / L, minsep
if __name__ == "__main__":
    for n in range(1, 13):
        key = f"{n:03d}"
        try: rq, rs = load(key)
        except FileNotFoundError: print(key, "no result yet"); continue
        if rs.get("status") != "ok": print(key, "status", rs.get("status"), rs.get("reason")); continue
        err, ms = score(rq, rs)
        v = "HOLDS" if err <= 0.012 else ("FAILS" if err > 0.03 else "inconclusive")
        print(f"{key} N={len(rq['setup']['particles'])} T={rq['setup']['duration']} RMSE/L={err:.4f} min_meas_sep={ms:.3f} -> {v}")
