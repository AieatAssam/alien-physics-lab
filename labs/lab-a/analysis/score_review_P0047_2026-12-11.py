"""Score P-0047 predict() (lab-c model) against lab-a round-1 results 2026-12-11 r1 011-016.
Run: python3 -I score_review_P0047_2026-12-11.py
Reports in-domain check, RMSE/L over the whole run, and min pair separation (measured)."""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p0047", os.path.join(ROOT, "papers/P-0047/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L = 10.0
for n in ["011", "012", "013", "014", "015", "016"]:
    req = json.load(open(os.path.join(ROOT, f"requests/2026-12-11/r1/lab-a/{n}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/2026-12-11/r1/lab-a/{n}.json")))
    parts = req["setup"]["particles"]
    sps = sorted(p["species"] for p in parts)
    r0 = math.dist(parts[0]["pos"], parts[1]["pos"])
    in_dom = sps == ["A", "C"] and len(parts) <= 2 and 4.0 <= r0 <= 7.0
    pred = {round(s["t"], 9): s["particles"] for s in m.predict(req["setup"])}
    s2 = c = 0.0; first_bad = None; minsep = 1e9; tmin = None
    for s in res["samples"]:
        t = round(s["t"], 9)
        mm = sorted(s["particles"], key=lambda q: q["id"])
        d = math.dist(mm[0]["pos"], mm[1]["pos"])
        if d < minsep: minsep, tmin = d, t
        if t not in pred: continue
        for a, b in zip(pred[t], mm):
            s2 += (a["pos"][0] - b["pos"][0]) ** 2 + (a["pos"][1] - b["pos"][1]) ** 2; c += 2
    rmse = math.sqrt(s2 / c) / L
    print(f"{n} sp={''.join(p['species'] for p in parts)} r0={r0:.2f} T={req['setup']['duration']} in_domain={in_dom} "
          f"RMSE/L={rmse:.4f} meas_min_sep={minsep:.2f} at t={tmin} cost={res['cost']} status={res['status']}")
