"""Grant design (lab-a, 2026-12-14). A-A circular pair at separation 5.0 (table speed for K(5)),
T 30, sample 0.05. Written before any data. Predictions from the K-table integrator
(diag_bb_window_2026-12-11.py) at s = 0.99 and 1.00. Run: python3 -I design_grant_aa_r5_2026-12-14.py"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("diag", os.path.join(ROOT, "labs/lab-a/analysis/diag_bb_window_2026-12-11.py"))
diag = importlib.util.module_from_spec(spec); spec.loader.exec_module(diag)
K5 = 17.834
r0 = 5.0
v = math.sqrt(K5 / (2 * r0 ** 1.5))   # circular: each body at r0/2 from COM, a = K/r^2.5
req = {"setup": {"particles": [
    {"species": "A", "pos": [5.0 - r0 / 2, 5.0], "vel": [0.0, -round(v, 6)]},
    {"species": "A", "pos": [5.0 + r0 / 2, 5.0], "vel": [0.0, round(v, 6)]}],
    "duration": 30.0, "sample_dt": 0.05}}
print("speed", round(v, 6))
json.dump(req, open("design_grant_aa_r5_2026-12-14_setup.json", "w"), indent=1)
def rmse_all(law, s):
    return None
saved = list(diag.K_TAB)
for s in [0.99, 1.00]:
    diag.K_TAB = [k * s for k in saved]
    try:
        law = diag.run(req)
    finally:
        diag.K_TAB = saved
    seps = [math.dist(p[0], p[1]) for p in law.values()]
    print(f"s={s:.2f} predicted sep range {min(seps):.3f}-{max(seps):.3f}")
    json.dump({str(t): p for t, p in law.items()}, open(f"pred_grant_aa_r5_s{int(s*100)}_2026-12-14.json", "w"))
