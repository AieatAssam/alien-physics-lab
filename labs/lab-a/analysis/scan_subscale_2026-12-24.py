"""Lab-a (Plumbline): one-parameter test. Scale the frozen law's short-range kernel, K_s(r) = s*K(r) for r < 5,
keep K unchanged for r >= 5. Score s on existing sub-5 runs: 2026-12-24 r2 001-010 and 2026-12-23 r3 001-012.
Fit-to-existing-data only; out-of-sample test is 2026-12-24 r3 001-016. Run: python3 -I scan_subscale_2026-12-24.py"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("law", os.path.join(ROOT, "labs/lab-a/analysis/design_2026-12-23_r3.py"))
law = importlib.util.module_from_spec(spec); spec.loader.exec_module(law)
K0 = law.K
L = 10.0
RUNS = [("2026-12-24/r2", f"{n:03d}") for n in range(1, 11)] + [("2026-12-23/r3", f"{n:03d}") for n in range(1, 13)]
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
for d, n in RUNS:
    p = os.path.join(ROOT, f"requests/{d}/lab-a/{n}.json"); q = os.path.join(ROOT, f"results/{d}/lab-a/{n}.json")
    if not (os.path.exists(p) and os.path.exists(q)): continue
    rq = json.load(open(p)); rs = json.load(open(q))
    if rs.get("status", "ok") != "ok": continue
    data.append((f"{d}/{n}", rq, rs))
print(len(data), "runs")
for s in [1.0, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3]:
    law.K = (lambda r, s=s: s * K0(r) if r < 5 else K0(r))
    errs = {name: score(rq, rs) for name, rq, rs in data}
    sub = {k: v for k, v in errs.items() if k.startswith("2026-12-24/r2")}
    rows = " ".join(f"{k.split('/')[-1]}:{v:.3f}" for k, v in errs.items())
    print(f"s={s:.1f} max={max(errs.values()):.3f} mean={sum(errs.values())/len(errs):.3f} | {rows}")
