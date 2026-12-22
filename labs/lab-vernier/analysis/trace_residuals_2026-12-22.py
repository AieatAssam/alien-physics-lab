"""Instantaneous residual trace (lab-vernier, 2026-12-22). Run: python3 -I trace_residuals_2026-12-22.py <repo> <rid>..."""
import importlib.util, json, math, os, sys
REPO = sys.argv[1]
spec = importlib.util.spec_from_file_location("cm", os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
for rid in sys.argv[2:]:
    req = json.load(open(os.path.join(REPO, "requests", rid + ".json")))
    res = json.load(open(os.path.join(REPO, "results", rid + ".json")))
    pred = cm.predict(req["setup"]); samp = res["samples"]
    print(rid)
    for k in range(0, len(samp), max(1, len(samp)//12)):
        s = samp[k]; e = 0.0; n = 0
        for a, b in zip(s["particles"], pred[k]["particles"]):
            for c in range(2):
                e += (a["pos"][c]-b["pos"][c])**2; n += 1
        d = math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"])
        print(f"  t={s['t']:.4f} sep_meas={d:.3f} rmse/L_inst={math.sqrt(e/n)/10:.4f}")
