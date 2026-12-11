"""Score round-2 B-B edge and bracket runs (2026-12-11 r2 lab-a 001-008) against P-0046 predict().
Pre-registered rule (NOTEBOOK decision table): PASS if RMSE/L <= 0.010 on both repeats.
Run: python3 -I score_r2_BB_edges_2026-12-11.py"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p0046", os.path.join(ROOT, "papers/P-0046/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L = 10.0
for n in ["001", "002", "003", "004", "005", "006", "007", "008"]:
    req = json.load(open(os.path.join(ROOT, f"requests/2026-12-11/r2/lab-a/{n}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/2026-12-11/r2/lab-a/{n}.json")))
    parts = req["setup"]["particles"]
    r0 = math.dist(parts[0]["pos"], parts[1]["pos"])
    try:
        pred = {round(s["t"], 9): s["particles"] for s in m.predict(req["setup"])}
    except Exception as e:
        print(n, "REFUSED", e); continue
    s2 = c = 0.0; minsep, maxsep = 1e9, 0.0
    for s in res["samples"]:
        t = round(s["t"], 9)
        mm = sorted(s["particles"], key=lambda q: q["id"])
        d = math.dist(mm[0]["pos"], mm[1]["pos"]); minsep = min(minsep, d); maxsep = max(maxsep, d)
        if t not in pred: continue
        for a, b in zip(pred[t], mm):
            s2 += (a["pos"][0] - b["pos"][0]) ** 2 + (a["pos"][1] - b["pos"][1]) ** 2; c += 2
    rmse = math.sqrt(s2 / c) / L
    print(f"{n} r0={r0:.2f} RMSE/L={rmse:.4f} measured sep min {minsep:.2f} max {maxsep:.2f} status={res['status']} "
          f"pass(<=0.010)={rmse <= 0.010} purpose={req['purpose'][:60]}")
