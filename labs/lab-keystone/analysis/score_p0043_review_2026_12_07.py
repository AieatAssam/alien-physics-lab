"""Score review evidence 2026-12-06/r3/lab-keystone/001-005 against P-0043 predict().
Metric: RMSE over all samples and particle coordinates, divided by L=10 (judge-style).
Also reports per-run min measured separation and first time measured separation < 3,
and RMSE over t <= 3 (paper's own window)."""
import importlib.util, json, math, sys, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
mdl_path = os.path.join(ROOT, "papers/P-0043/model.py")
spec = importlib.util.spec_from_file_location("p43", mdl_path)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L = 10.0
for k in range(1, 6):
    rid = f"2026-12-06/r3/lab-keystone/{k:03d}"
    req = json.load(open(os.path.join(ROOT, f"requests/{rid[:10]}/r3/lab-keystone/{k:03d}.json")))
    res = json.load(open(os.path.join(ROOT, f"results/{rid[:10]}/r3/lab-keystone/{k:03d}.json")))
    if res.get("status", "ok") != "ok" or "samples" not in res:
        print(rid, "no usable samples", res.get("status")); continue
    try:
        pred = m.predict(req["setup"])
    except Exception as e:
        print(rid, "predict refused:", e); continue
    se_all, se_w = [], []
    min_meas = 1e9; t_first3 = None
    for ps, pp in zip(res["samples"], pred):
        t = ps["t"]
        mp = ps["particles"]
        for a, b in zip(mp, pp["particles"]):
            for c in range(2):
                d = a["pos"][c] - b["pos"][c]
                se_all.append(d * d)
                if t <= 3.0 + 1e-9:
                    se_w.append(d * d)
        ids = [p["pos"] for p in mp]
        for i in range(len(ids)):
            for j in range(i + 1, len(ids)):
                r = math.dist(ids[i], ids[j]); min_meas = min(min_meas, r)
                if r < 3 and t_first3 is None: t_first3 = t
    n_all = len(se_all)
    rm_all = math.sqrt(sum(se_all) / n_all) / L
    rm_w = math.sqrt(sum(se_w) / len(se_w)) / L if se_w else float("nan")
    ninit = [round(math.dist(req["setup"]["particles"][i]["pos"], req["setup"]["particles"][j]["pos"]),3)
             for i in range(len(req["setup"]["particles"])) for j in range(i+1, len(req["setup"]["particles"]))]
    print(f"{rid} N={len(req['setup']['particles'])} T={req['setup']['duration']} init_dists={ninit} "
          f"RMSE/L(all)={rm_all:.5f} RMSE/L(t<=3)={rm_w:.5f} min_meas_sep={min_meas:.3f} first_sep<3 at t={t_first3} "
          f"budget_remaining={res.get('budget_remaining')} cost={res.get('cost')}")
