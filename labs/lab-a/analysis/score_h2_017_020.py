"""Lab-a: H1 (K unchanged) vs H2 (K x0.6 below r=5) on 2026-12-24 r3 017-020 (AC/BC at rest, sep 0.6).
Only repulsive pairs are present, so scaling K below r=5 is exactly H2 here. Run: python3 -I score_h2_017_020.py"""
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
for n in ["017", "018", "019", "020"]:
    rq = json.load(open(os.path.join(ROOT, f"requests/2026-12-24/r3/lab-a/{n}.json")))
    rs = json.load(open(os.path.join(ROOT, f"results/2026-12-24/r3/lab-a/{n}.json")))
    data.append((n, rq, rs))
for s in [1.0, 0.6]:
    law.K = (lambda r, s=s: s * K0(r) if r < 5 else K0(r))
    print(f"s={s}: " + " ".join(f"{n}:{score(rq, rs):.4f}" for n, rq, rs in data))
