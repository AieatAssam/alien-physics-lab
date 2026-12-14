"""Score 2026-12-13/r3/lab-a/005-006 (mixed triple) with the N-body pair-sum integrator from
labs/lab-a/analysis/triple_additivity_2026-12-13.py (the integrator used for lab-c's triple).
Cross-check against the diag-based scorer in score_r3_2026-12-13_run1412.py.
Run: python3 -I score_triple_nbody_run1412.py"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("tri", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
tri = importlib.util.module_from_spec(spec); spec.loader.exec_module(tri)
L = 10.0
for n in [5, 6]:
    req = json.load(open(os.path.join(ROOT, f"requests/2026-12-13/r3/lab-a/{n:03d}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/2026-12-13/r3/lab-a/{n:03d}.json")))
    meas = {round(s["t"], 9): [p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]}
    law = tri.run(req)
    out = []
    for w in [1, 2, 5, 10]:
        s2 = c = 0.0
        for t, mm in meas.items():
            if t > w + 1e-9 or t not in law: continue
            for a, b in zip(law[t], mm):
                s2 += (a[0]-b[0])**2 + (a[1]-b[1])**2; c += 2
        out.append(f"t<={w}:{math.sqrt(s2/c)/L:.4f}")
    print(f"{n:03d} " + " ".join(out))
