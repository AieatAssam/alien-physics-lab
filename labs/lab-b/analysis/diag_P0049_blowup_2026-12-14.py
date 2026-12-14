"""Diagnose P-0049 blow-up on same-species runs: predicted vs measured separation and predicted escape from chamber.
Usage: python3 -I diag_P0049_blowup_2026-12-14.py <repo_root>
"""
import importlib.util, json, math, os, sys
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p0049", os.path.join(root, "papers/P-0049/model.py"))
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
for n in (2, 3, 7):
    name = "2026-12-14/r2/lab-b/%03d" % n
    req = json.load(open(os.path.join(root, "requests", name + ".json")))
    res = json.load(open(os.path.join(root, "results", name + ".json")))
    pred = mod.predict(req["setup"])
    pb = {round(s["t"], 9): s for s in pred}
    print(name)
    worst = 0.0
    for s in res["samples"]:
        if round(s["t"], 9) not in pb: continue
        p = pb[round(s["t"], 9)]["particles"]
        for q in p:
            for c in q["pos"]:
                worst = max(worst, abs(c - 5.0))
        if abs(s["t"] - round(s["t"])) < 1e-9 and int(round(s["t"])) in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 20, 25, 30):
            m = s["particles"]
            ms = math.dist(m[0]["pos"], m[1]["pos"])
            ps = math.dist(p[0]["pos"], p[1]["pos"])
            print("  t=%4.0f meas sep %.3f  pred sep %.3f  pred p0 %s p1 %s" % (s["t"], ms, ps, [round(x,2) for x in p[0]["pos"]], [round(x,2) for x in p[1]["pos"]]))
    print("  max |pred coord - 5| over run: %.1f (chamber half-width 5)" % worst)
