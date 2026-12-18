"""RMSE/L of P-0045 predict() (the paper's own model.py) vs measured 2026-12-16 r3 007/008 (lab-a, 2026-12-18)."""
import sys, math, json, os, importlib.util
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
def load_mod(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
tri = load_mod("tri", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
p45 = load_mod("p45", os.path.join(ROOT, "papers/P-0045/model.py"))
L = 10.0
for n in ["007", "008"]:
    rid = f"2026-12-16/r3/lab-a/{n}"
    req, meas = tri.load(rid)
    pred = p45.predict(req["setup"])
    # normalise predict() output to {t: [[x,y],[x,y]]}
    dt = req["setup"]["sample_dt"]
    pdict = {round(s_['t'], 9): [q['pos'] for q in sorted(s_['particles'], key=lambda q: q['id'])] for s_ in pred}
    out = []
    for w in [10, 15, 20, 25, 30]:
        s = c = 0.0
        for t, mm in meas.items():
            if t > w + 1e-9 or t not in pdict: continue
            for i in range(2):
                s += (pdict[t][i][0] - mm[i][0]) ** 2 + (pdict[t][i][1] - mm[i][1]) ** 2; c += 2
        out.append(f"t<={w}:{math.sqrt(s/c)/L:.4f}")
    print(rid, "predict() RMSE/L", " ".join(out), "| bar 3x0.007 = 0.021")
    # split time: first t after which measured separations diverge from predict() by >0.3
    first = None
    for t in sorted(meas):
        if t not in pdict: continue
        d = max(math.dist(pdict[t][i], meas[t][i]) for i in range(2))
        if d > 0.3: first = t; break
    print("  first sample with max particle deviation > 0.3:", first)
