"""Score P-0048 predict() (lab-c model) against lab-a round-1 results 2026-12-11 r1 011-016.
Run: python3 -I score_review_P0048_2026-12-11.py
Reports domain check (P-0048: species A,C; max_particles 2; r0 in [4,7]), RMSE/L over the full run,
RMSE/L over t<=15 and t>15, and measured minimum pair separation."""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p0048", os.path.join(ROOT, "papers/P-0048/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L = 10.0
BOUND = 0.03
for n in ["011", "012", "013", "014", "015", "016"]:
    req = json.load(open(os.path.join(ROOT, f"requests/2026-12-11/r1/lab-a/{n}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/2026-12-11/r1/lab-a/{n}.json")))
    parts = req["setup"]["particles"]
    sps = sorted(p["species"] for p in parts)
    r0 = math.dist(parts[0]["pos"], parts[1]["pos"])
    in_dom = sps == ["A", "C"] and len(parts) <= 2 and 4.0 <= r0 <= 7.0
    pred = {round(s["t"], 9): s["particles"] for s in m.predict(req["setup"])}
    acc = {"all": [0.0, 0], "early": [0.0, 0], "late": [0.0, 0]}
    minsep, tmin = 1e9, None
    for s in res["samples"]:
        t = round(s["t"], 9)
        mm = sorted(s["particles"], key=lambda q: q["id"])
        d = math.dist(mm[0]["pos"], mm[1]["pos"])
        if d < minsep:
            minsep, tmin = d, t
        if t not in pred:
            continue
        keys = ["all", "early" if t <= 15 else "late"]
        for a, b in zip(pred[t], mm):
            sq = (a["pos"][0] - b["pos"][0]) ** 2 + (a["pos"][1] - b["pos"][1]) ** 2
            for k in keys:
                acc[k][0] += sq
                acc[k][1] += 2
    def rm(k):
        s2, c = acc[k]
        return math.sqrt(s2 / c) / L if c else float("nan")
    rmse = rm("all")
    print(f"{n} sp={''.join(p['species'] for p in parts)} r0={r0:.2f} T={req['setup']['duration']} "
          f"in_domain={in_dom} RMSE/L={rmse:.4f} (t<=15 {rm('early'):.4f}, t>15 {rm('late'):.4f}) "
          f"within_3x_pred={rmse <= 3 * BOUND} meas_min_sep={minsep:.2f} at t={tmin} status={res['status']}")
