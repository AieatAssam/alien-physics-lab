"""Grant design (lab-a, 2026-12-13): A-A circular pair at r0 6, T 30.
Pre-registered: law (diag K table, same-species q=1,m=1) predicts a circular orbit of radius 6.
Sensitivity: rescale the A-A force by s and report RMSE/L between the s-model and the s=1 model
over T 30, to see whether a measured orbit would identify a magnitude error (s != 1) or a form error.
Run: python3 -I grant_aa_circ_2026-12-13.py"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
here = os.path.join(ROOT, "out/labs/lab-a/analysis")
spec = importlib.util.spec_from_file_location("diag", os.path.join(here, "diag_bb_window_2026-12-11.py"))
diag = importlib.util.module_from_spec(spec); spec.loader.exec_module(diag)
L = 10.0
r0 = 6.0
K6 = diag.K(r0)                                  # 16.617 (tabulated node)
v_rel = math.sqrt(2 * K6 / r0 ** 1.5)            # circular relative speed for a = 2K/r^2.5 (equal masses)
v = v_rel / 2                                    # each particle, opposite tangential velocities
setup = {"particles": [
    {"species": "A", "pos": [5.0 - r0 / 2, 5.0], "vel": [0.0, -round(v, 6)]},
    {"species": "A", "pos": [5.0 + r0 / 2, 5.0], "vel": [0.0, round(v, 6)]}],
    "duration": 30.0, "sample_dt": 0.05}
req = {"setup": setup}
print("K(6)=", K6, "v_rel=", round(v_rel, 4), "v each=", round(v, 4), "period=", round(2 * math.pi * r0 / v_rel, 3))

def run_scaled(s):
    saved = list(diag.K_TAB)
    diag.K_TAB = [k * s for k in saved]
    try:
        # scale only same-species law: here every particle is A, so the whole law is A-A
        return diag.run(req)
    finally:
        diag.K_TAB = saved

base = run_scaled(1.0)
def rmse_to_base(traj):
    s2 = c = 0.0
    for t in base:
        for a, b in zip(base[t], traj[t]):
            s2 += (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2; c += 2
    return math.sqrt(s2 / c) / L

print("sep range of the s=1 model:", min(math.dist(p[0], p[1]) for p in base.values()), max(math.dist(p[0], p[1]) for p in base.values()))
for s in [0.97, 0.98, 0.99, 1.01, 1.02, 1.03]:
    print(f"s={s:.2f}  RMSE/L vs s=1 model over T30 = {rmse_to_base(run_scaled(s)):.4f}")
json.dump({"lab": "lab-a", "date": "2026-12-13", "setup": setup}, open(os.path.join(here, "grant_aa_circ_setup.json"), "w"), indent=1)
