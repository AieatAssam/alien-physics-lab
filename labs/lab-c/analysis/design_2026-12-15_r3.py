# Round 3 2026-12-15 design: attractive-pair approach at r 2.5 (A-A, C-C, A-B) and one 8-particle mixed
# pre-contact probe. Predicts min separation / contact time under F_one and F_exp before filing.
import sys, importlib.util, math, json
import numpy as np
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("sc", root + "/labs/lab-c/analysis/score_2026-12-11_r3.py")
sc = importlib.util.module_from_spec(spec); sys.argv = [root + "/labs/lab-c/analysis/score_2026-12-11_r3.py", root]
spec.loader.exec_module(sc)
K0 = sc.K
def s_exp(r): return max(0.1, min(1.0, 1 - 0.28 * math.exp(-(r - 1))))
FORMS = {"F_exp": s_exp, "F_one": lambda r: 1.0}
def pred(setup, times, s_fun):
    sc.K = lambda r: s_fun(r) * K0(r)
    try: return sc.predict_path(setup, times)
    finally: sc.K = K0
def pair(sp1, sp2, r=2.5):
    return {"particles": [
        {"species": sp1, "pos": [3.75, 5.0], "vel": [0, 0]},
        {"species": sp2, "pos": [3.75 + r, 5.0], "vel": [0, 0]}],
        "duration": 2.0, "sample_dt": 0.005}
grid = [(2.0, 2.0), (4.5, 2.0), (7.0, 2.0), (2.0, 4.5), (4.5, 4.5), (7.0, 4.5), (2.0, 7.0), (4.5, 7.0)]
sp8 = ["A", "B", "C", "A", "B", "C", "A", "B"]
vel8 = [[0.1, 0.0], [-0.1, 0.0], [0.0, 0.1], [0.0, -0.1], [0.1, 0.1], [-0.1, -0.1], [0.1, -0.1], [-0.1, 0.1]]
crowd = {"particles": [{"species": s, "pos": list(p), "vel": v} for s, p, v in zip(sp8, grid, vel8)],
         "duration": 3.0, "sample_dt": 0.01}
designs = {"003": ("AA", pair("A", "A")), "004": ("CC", pair("C", "C")),
           "005": ("AB", pair("A", "B")), "006": ("crowd8", crowd)}
out = {}
for rid, (name, setup) in designs.items():
    times = [round(k * setup["sample_dt"], 6) for k in range(1, int(round(setup["duration"] / setup["sample_dt"])) + 1)]
    entry = {"name": name, "setup": setup}
    for f, sf in FORMS.items():
        P = pred(setup, times, sf)
        n = P.shape[1]
        mins = []
        for i in range(n):
            for j in range(i + 1, n):
                d = np.linalg.norm(P[:, i] - P[:, j], axis=1)
                k = int(np.argmin(d))
                mins.append((i, j, round(float(d[k]), 3), round(times[k], 3)))
        below = []
        for i in range(n):
            for j in range(i + 1, n):
                d = np.linalg.norm(P[:, i] - P[:, j], axis=1)
                idx = np.where(d < 0.5)[0]
                below.append((i, j, round(times[idx[0]], 3) if len(idx) else None))
        entry[f] = {"min_sep_per_pair": mins, "first_below_0.5": below}
    out[rid] = entry
    print(rid, name)
    for f in FORMS:
        print("  ", f, out[rid][f]["first_below_0.5"])
json.dump(out, open(root + "/out/labs/lab-c/analysis/prereg_2026-12-15_r3.json", "w"), indent=1)
