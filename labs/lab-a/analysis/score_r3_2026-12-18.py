"""Score 2026-12-16 r3 lab-a requests 001-008 (lab-a, 2026-12-18). Read-only on the repo.
Part 1 (001-006): pre-registered gap rule at t=5 (B-C and A-C rest pairs): law vs measured separation.
Part 2 (007/008): B-B rest r0 7.5 to T30: law RMSE/L, and P-0045 predict() RMSE/L vs its 0.021 bar.
Run: python3 -I score_r3_2026-12-18.py"""
import sys, math, json, os, importlib.util
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location(
    "tri", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
tri = importlib.util.module_from_spec(spec); spec.loader.exec_module(tri)
L = 10.0

def meas_sep(meas, i=0, j=1):
    return {t: math.dist(mm[i], mm[j]) for t, mm in meas.items()}

def at(d, t):
    k = min(d, key=lambda x: abs(x - t)); return d[k], k

rows = []
for n in ["001", "002", "003", "004", "005", "006"]:
    rid = f"2026-12-16/r3/lab-a/{n}"
    req, meas = tri.load(rid)
    law = tri.run(req)
    ms = meas_sep(meas); ls = meas_sep(law)
    m5, _ = at(ms, 5.0); l5, _ = at(ls, 5.0)
    ms0, _ = at(ms, 0.0)
    rows.append((rid, req["setup"]["particles"][0]["species"] + req["setup"]["particles"][1]["species"],
                 ms0, l5, m5, m5 - l5))
    print(f"{rid} pair={rows[-1][1]} r0={ms0:.3f} t5 law={l5:.3f} measured={m5:.3f} gap={m5-l5:+.3f} "
          f"rmse_t<=10={tri.rmse_upto(law, meas, range(2), 10):.4f}")
for pair in ["001-002", "003-004", "005-006"]:
    a, b = pair.split("-")
    ra = [r for r in rows if r[0].endswith(a)][0]; rb = [r for r in rows if r[0].endswith(b)][0]
    print(f"repeat {pair}: measured t5 {ra[4]:.3f} vs {rb[4]:.3f} (diff {ra[4]-rb[4]:+.3f}); law t5 {ra[3]:.3f}")

# Part 2: B-B rest r0 7.5, T30, against the law and against P-0045 predict()
spec2 = importlib.util.spec_from_file_location("p45", os.path.join(ROOT, "papers/P-0045/model.py"))
p45 = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(p45)
for n in ["007", "008"]:
    rid = f"2026-12-16/r3/lab-a/{n}"
    req, meas = tri.load(rid)
    law = tri.run(req)
    pred = p45.predict(req["setup"])
    # predict() may return positions per sample time; normalise both shapes
    print(rid, "law RMSE/L t<=10 %.4f t<=20 %.4f t<=30 %.4f" % tuple(tri.rmse_upto(law, meas, range(2), w) for w in [10, 20, 30]))
    print("  predict() type:", type(pred).__name__, (list(pred.keys())[:3] if isinstance(pred, dict) else len(pred)))
    s = meas_sep(meas); t_first = None
    for t in sorted(s):
        if s[t] < 1.0 and t_first is None: t_first = t
    print("  measured min separation", round(min(s.values()), 3), "first t sep<1.0:", t_first,
          "sep at t=30", round(at(s, 30.0)[0], 3))
