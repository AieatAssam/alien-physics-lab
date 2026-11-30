"""Plumbline: replicate check on the 2026-11-29 16-body grid runs (r3/001 vs r3/002, same setup) and
r1 small-N runs against the charge-mass model. Tests whether measured differences between replicates are at the
tracker-noise level (sqrt(2) * 0.05 per coordinate, RMSE/L about 0.007) or larger (non-deterministic dynamics).
Run: python3 -I replicate_grid_2026-11-30.py <repo_root> <site-packages dir>
"""
import importlib.util, json, math, os, sys
ROOT = sys.argv[1]
sys.path.insert(0, sys.argv[2])
import numpy as np  # noqa: E402
L = 10.0
def res(tag, n):
    return json.load(open(os.path.join(ROOT, f"results/2026-11-29/{tag}/lab-a/{n:03d}.json")))
a, b = res("r3", 1), res("r3", 2)
rows = []
for sa, sb in zip(a["samples"], b["samples"]):
    assert abs(sa["t"] - sb["t"]) < 1e-9
    pa = np.array([p["pos"] for p in sa["particles"]]); pb = np.array([p["pos"] for p in sb["particles"]])
    rows.append((sa["t"], float(np.sum((pa - pb) ** 2)), pa.size))
for lo, hi in [(0, 0.5), (0.5, 1.0), (1.0, 1.5), (1.5, 2.01)]:
    sel = [r for r in rows if lo <= r[0] < hi]
    se = sum(r[1] for r in sel); c = sum(r[2] for r in sel)
    print(f"replicate diff r3/001 - r3/002 window [{lo},{hi}) RMSE/L={math.sqrt(se/c)/L:.4f}  (expect ~0.007 if noise only)")
# r1 small-N runs vs the charge model (P29 table), whole run
spec = importlib.util.spec_from_file_location("nb", os.path.join(ROOT, "labs/lab-a/analysis/nbody_charge_2026-11-29.py"))
nb = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0], ROOT, sys.argv[2]]
spec.loader.exec_module(nb)
for n in range(1, 6):
    req = json.load(open(os.path.join(ROOT, f"requests/2026-11-29/r1/lab-a/{n:03d}.json")))
    r = res("r1", n)
    s = req["setup"]
    sp = [p["species"] for p in s["particles"]]; x0 = [p["pos"] for p in s["particles"]]
    pred = nb.run_model(x0, sp, s["duration"], s["sample_dt"])
    se = 0.0; c = 0
    for k, smp in enumerate(r["samples"]):
        meas = np.array([p["pos"] for p in smp["particles"]])
        se += float(np.sum((meas - pred[k]) ** 2)); c += meas.size
    print(f"r1/{n:03d} {''.join(sp)} T={s['duration']} charge-model RMSE/L={math.sqrt(se/c)/L:.4f}")
