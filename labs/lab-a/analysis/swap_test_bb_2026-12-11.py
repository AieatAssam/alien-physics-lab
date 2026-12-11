"""Test whether B-B round-3 runs diverge by identity swap after close approach. Run: python3 -I this.py <rid> ...
For each run: per-sample law vs measured error with ids as recorded and with ids swapped; reports the first time the
swapped error is lower by a clear margin, and RMSE/L over the whole run under the best per-sample labelling."""
import json, math, os, sys
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-a/analysis")
import importlib.util
spec = importlib.util.spec_from_file_location("diag", "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-a/analysis/diag_bb_window_2026-12-11.py")
diag = importlib.util.module_from_spec(spec); spec.loader.exec_module(diag)
ROOT = diag.ROOT; L = diag.L

def main(rid):
    d, r, lab, n = rid.split("/")
    req = json.load(open(os.path.join(ROOT, f"requests/{d}/{r}/{lab}/{n}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/{d}/{r}/{lab}/{n}.json")))
    meas = {round(s["t"], 9): [p["pos"] for p in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]}
    law = diag.run(req)
    ss_id = ss_sw = 0.0; c = 0; sw_count = 0; out = []
    for t in sorted(meas):
        if t not in law: continue
        mm = meas[t]; lp = law[t]
        e_id = sum((a[0]-b[0])**2 + (a[1]-b[1])**2 for a, b in zip(lp, mm))
        e_sw = sum((a[0]-b[0])**2 + (a[1]-b[1])**2 for a, b in zip(lp, [mm[1], mm[0]]))
        ss_id += e_id; ss_sw += min(e_id, e_sw); c += 4
        if e_sw < e_id * 0.25 and e_id > 0.01:
            sw_count += 1
            if len(out) < 3: out.append(round(t, 2))
    print(rid, "RMSE/L as recorded=%.4f  best-labelling=%.4f  samples where swap wins clearly=%d first=%s"
          % (math.sqrt(ss_id/c)/L, math.sqrt(ss_sw/c)/L, sw_count, out))

for rid in sys.argv[1:]:
    main(rid)
