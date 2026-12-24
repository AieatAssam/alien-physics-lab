"""Score 2026-12-23/r3 lab-keystone 001-003 against their pre-registered bars.

Model: P-0052 pair law with N_MAX lifted to 5 (probe). RMSE/L over the scored window,
where RMSE is over both coordinates of all particles at all samples in the window.
Run with: python3 -B -I score_r3_2026-12-23_prereg.py
"""
import importlib.util, json, math

BASE = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p52", f"{BASE}/papers/P-0052/model.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.N_MAX = 5
# Probe only: lift the separation guard (001/002 start at 4.1, below the claim's [5, 9]).
m.DOM_LO, m.DOM_HI = 0.0, 100.0

RUNS = [
    # key, request, window end (t <=), bar for "clean extension", label
    ("001", 1.5, "ring5 ccw, pre-contact t <= 1.5"),
    ("002", 1.5, "ring5 cw control, pre-contact t <= 1.5"),
    ("003", 8.3, "triangle N=3 moving, t < 8.3 (c1 check)"),
]


def score(key, t_max):
    req = json.load(open(f"{BASE}/requests/2026-12-23/r3/lab-keystone/{key}.json"))
    res = json.load(open(f"{BASE}/results/2026-12-23/r3/lab-keystone/{key}.json"))
    pred = m.predict(req["setup"])
    se, cnt, n_used = 0.0, 0, 0
    min_sep_meas = 1e9
    for ps, pp in zip(res["samples"], pred):
        if ps["t"] > t_max + 1e-9:
            break
        n_used += 1
        meas = {q["id"]: q["pos"] for q in ps["particles"]}
        pts = [meas[i] for i in sorted(meas)]
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                d = math.dist(pts[i], pts[j])
                min_sep_meas = min(min_sep_meas, d)
        for q in pp["particles"]:
            mp = meas[q["id"]]
            se += (q["pos"][0] - mp[0]) ** 2 + (q["pos"][1] - mp[1]) ** 2
            cnt += 1
    rmse = math.sqrt(se / (2 * cnt))
    return rmse / 10.0, n_used, min_sep_meas, len(res["samples"]), len(pred)


if __name__ == "__main__":
    for key, t_max, label in RUNS:
        r, n, mins, ns, npred = score(key, t_max)
        print(f"{key} {label}: RMSE/L={r:.4f}  samples_scored={n} (res {ns}, pred {npred})  meas min sep in window={mins:.3f}")
    # Post-contact (reported, not scored) for 001/002: full-length RMSE/L
    for key in ["001", "002"]:
        r, n, mins, ns, npred = score(key, 3.0)
        print(f"{key} full T=3 (post-contact reported only): RMSE/L={r:.4f}  meas min sep={mins:.3f}")
