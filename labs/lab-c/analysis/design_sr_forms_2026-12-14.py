# Candidate short-range forms for K(r) multiplier s(r) on the P-0036 table. Repulsive pairs only (no contact issue).
#  F_exp : s = 1 - 0.28*exp(-(r-1))          (fit: s(1)=0.72, s(2)=0.90)
#  F_inv2: s = 1 - 0.28/r^2                  (same two points, different tail)
#  F_one : s = 1 (P-0036 as published)
# For each proposed setup prints predicted RMSE/L between forms (t<=T) so the run can discriminate them.
# Usage: python3 design_sr_forms_2026-12-14.py <repo_root>
import sys, importlib.util, math
import numpy as np
root = sys.argv[1]
scorer = root + "/labs/lab-c/analysis/score_2026-12-11_r3.py"
spec = importlib.util.spec_from_file_location("sc", scorer)
sc = importlib.util.module_from_spec(spec)
sys.argv = [scorer, root]
spec.loader.exec_module(sc)
K0 = sc.K
L = 10.0

def s_exp(r): return max(0.1, min(1.0, 1 - 0.28 * math.exp(-(r - 1))))
def s_inv(r): return max(0.1, min(1.0, 1 - 0.28 / r**2))
FORMS = {"F_exp": s_exp, "F_inv2": s_inv, "F_one": lambda r: 1.0}

def predict_with(setup, times, s_fun):
    sc.K = lambda r: s_fun(r) * K0(r)
    try:
        return sc.predict_path(setup, times)
    finally:
        sc.K = K0

SETUPS = {
 "001_BC_r1.5_rest_T1.5": {"particles": [{"species":"B","pos":[5.0,5.0],"vel":[0,0]},{"species":"C","pos":[6.5,5.0],"vel":[0,0]}], "duration":1.5, "sample_dt":0.005},
 "002_AC_r0.7_rest_T1.0": {"particles": [{"species":"A","pos":[4.5,5.0],"vel":[0,0]},{"species":"C","pos":[5.2,5.0],"vel":[0,0]}], "duration":1.0, "sample_dt":0.005},
 "003_BC_r1.5_moving_T2": {"particles": [{"species":"B","pos":[3.0,5.0],"vel":[0.4,0.0]},{"species":"C","pos":[4.5,5.0],"vel":[-0.4,0.0]}], "duration":2.0, "sample_dt":0.005},
 "005_BC_r0.5_rest_T0.6": {"particles": [{"species":"B","pos":[5.0,5.0],"vel":[0,0]},{"species":"C","pos":[5.5,5.0],"vel":[0,0]}], "duration":0.6, "sample_dt":0.005},
 "004_AC_r1.2_tangential_T2": {"particles": [{"species":"A","pos":[5.0,3.0],"vel":[0.5,0.0]},{"species":"C","pos":[5.0,4.2],"vel":[0.0,0.0]}], "duration":2.0, "sample_dt":0.005},
}
out = {}
for name, setup in SETUPS.items():
    times = [round(i * setup["sample_dt"], 9) for i in range(1, int(round(setup["duration"] / setup["sample_dt"])) + 1)]
    preds = {f: predict_with(setup, times, s) for f, s in FORMS.items()}
    rm = {}
    for a in FORMS:
        for b in FORMS:
            if a < b:
                rm[f"{a}-{b}"] = math.sqrt(np.mean((preds[a] - preds[b])**2)) / L
    seps = {f: float(np.min(np.linalg.norm(preds[f][:, 0] - preds[f][:, 1], axis=1))) for f in FORMS}
    inside = bool(np.all((np.array([p["pos"] for p in setup["particles"]]) >= 0) & (np.array([p["pos"] for p in setup["particles"]]) <= L)))
    print(f"{name}: pair RMSE/L between forms " + ", ".join(f"{k}={v:.4f}" for k, v in rm.items())
          + f" | min sep per form " + ", ".join(f"{k}={v:.2f}" for k, v in seps.items()) + f" | inside={inside}")
    out[name] = {"setup": setup, "pairwise_rmse_over_L": rm, "min_sep": seps}
