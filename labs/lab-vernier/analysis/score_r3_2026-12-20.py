"""Score 2026-12-20/r3/lab-vernier/001-006 against the frozen charge-mass model and the pre-registered bars.
Usage: python3 -I score_r3_2026-12-20.py <repo_root>
"""
import importlib.util, json, math, os, sys
root = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("cm", os.path.join(here, "charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
L = 10.0
prereg = json.load(open(os.path.join(here, "prereg_r3_2026-12-20.json")))
for run in prereg["runs"]:
    rid = run["request_id"]; n = rid.split("/")[-1]
    res = json.load(open(os.path.join(root, "results/2026-12-20/r3/lab-vernier", n + ".json")))
    req = json.load(open(os.path.join(root, "requests/2026-12-20/r3/lab-vernier", n + ".json")))
    setup = req["setup"]
    pred = cm.predict(setup)
    meas = res["samples"]
    tmax = run["T"] if run["window_rule"] == "whole run" else run["model_first_sub2"]
    se = cnt = 0; meas_min = (1e9, None)
    for m, p in zip(meas, pred):
        if m["t"] > tmax + 1e-9: break
        ms = m["particles"]; ps = p["particles"]
        for a, b in zip(ms, ps):
            for k in range(2):
                se += (a["pos"][k] - b["pos"][k]) ** 2; cnt += 1
        d = math.dist(ms[0]["pos"], ms[1]["pos"])
        if d < meas_min[0]: meas_min = (d, m["t"])
    rm = math.sqrt(se / cnt) / L
    verdict = "PASS" if rm <= 0.02 else "FAIL"
    extra = ""
    if run.get("turnaround_bar"):
        lo, hi = run["turnaround_bar"]
        ok = lo <= meas_min[0] <= hi
        extra = f" turnaround_meas={meas_min[0]:.3f}@t={meas_min[1]} bar[{lo},{hi}] {'in' if ok else 'out'}"
        verdict += "/" + ("PASS" if ok and rm <= 0.02 else "FAIL")
    print(f"{rid} T={run['T']} window_end={tmax} n={cnt} RMSE/L={rm:.4f} {verdict}{extra} model_min_sep={run['model_min_sep']:.3f}")
