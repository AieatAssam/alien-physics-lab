"""Round-1 (2026-12-07/r1) pair fits for runs 001-020 with the batch A fitter (imported, not copied).

Prints per-run per-pair K (equal-mass convention), mean, sd, residual rms, and design separation.
Usage: python3 -I round1_pairfit_2026-12-07.py
"""
import importlib.util, json, math, os, sys

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
RES = os.path.join(ROOT, "results/2026-12-07/r1/lab-vernier")
REQ = os.path.join(ROOT, "requests/2026-12-07/r1/lab-vernier")
FIT = os.path.join(ROOT, "labs/lab-vernier/analysis/batchA_fit_2026-12-07.py")
sys.argv = ["x", RES, REQ]
spec = importlib.util.spec_from_file_location("bfit", FIT)
bf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bf)

rows = []
for i in range(1, 21):
    run = f"{i:03d}"
    res = json.load(open(os.path.join(RES, run + ".json")))
    req = json.load(open(os.path.join(REQ, run + ".json")))
    P = req["setup"]["particles"]
    labels = [P[2 * k]["species"] + P[2 * k + 1]["species"] for k in range(len(P) // 2)]
    ts, seps = bf.sep_series(res)
    r0s = [math.dist(P[2 * k]["pos"], P[2 * k + 1]["pos"]) for k in range(len(seps))]
    Ks, rms = [], []
    for k, d in enumerate(seps):
        K, rr = bf.fit_K(ts, d, r0s[k])
        Ks.append(K); rms.append(rr)
    mean = sum(Ks) / len(Ks)
    sd = math.sqrt(sum((k - mean) ** 2 for k in Ks) / len(Ks))
    vel = max(abs(c) for p in P for c in p["vel"])
    print(f"{run} pairs={labels} r0={[round(x,3) for x in r0s]} T={req['setup']['duration']} maxvel={vel:.2f} "
          f"K=[{', '.join(f'{k:.2f}' for k in Ks)}] mean={mean:.2f} sd={sd:.2f} rms={sum(rms)/len(rms):.3f}")
