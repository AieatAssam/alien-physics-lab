"""Lab-a: scan a common scale s on K below r=5 against 2026-12-24 r3 001-016 (all attractive or same-species at rest, sep 0.5/0.8, T 1).
Pairs in 001-016 are all attractive (q_i q_j > 0), so a global scale here is an attractive-channel scale. In-sample; 017-020 excluded.
Run: python3 -I scan_attr_2026-12-25.py"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("law", os.path.join(ROOT, "labs/lab-a/analysis/design_2026-12-23_r3.py"))
law = importlib.util.module_from_spec(spec); spec.loader.exec_module(law)
K0 = law.K; L = 10.0
def score(rq, rs):
    traj = law.run(rq["setup"]); k = len(rq["setup"]["particles"]); s2 = c = 0.0
    for smp in rs["samples"]:
        t = round(smp["t"], 9)
        if t not in traj: continue
        pts = [p["pos"] for p in sorted(smp["particles"], key=lambda q: q["id"])]
        for i in range(k):
            s2 += (traj[t][i][0] - pts[i][0]) ** 2 + (traj[t][i][1] - pts[i][1]) ** 2; c += 2
    return math.sqrt(s2 / c) / L
data = []
for n in range(1, 17):
    key = f"{n:03d}"
    rq = json.load(open(os.path.join(ROOT, f"requests/2026-12-24/r3/lab-a/{key}.json")))
    rs = json.load(open(os.path.join(ROOT, f"results/2026-12-24/r3/lab-a/{key}.json")))
    data.append((key, rq, rs))
for s in [1.0, 1.5, 2.0, 2.5, 3.0, 4.0]:
    law.K = (lambda r, s=s: s * K0(r) if r < 5 else K0(r))
    errs = [score(rq, rs) for _, rq, rs in data]
    print(f"s={s:.1f} max={max(errs):.3f} mean={sum(errs)/len(errs):.3f} | " + " ".join(f"{k}:{e:.3f}" for (k, _, _), e in zip(data, errs)))
