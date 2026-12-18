import importlib.util, sys
spec = importlib.util.spec_from_file_location("ta", "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
for i in range(1, 5):
    rid = f"2026-12-18/r1/lab-a/00{i}"
    req, meas = ta.load(rid)
    law = ta.run(req)
    n = len(req["setup"]["particles"])
    print(rid, [p["species"] for p in req["setup"]["particles"]],
          " ".join(f"t<={w}:{ta.rmse_upto(law, meas, range(n), w):.4f}" for w in [5, 10, 20, 30]))
    # min/max separation of measured pair
    seps = [ (t, ((m[0][0]-m[1][0])**2+(m[0][1]-m[1][1])**2)**0.5) for t, m in meas.items()]
    print("   measured sep min %.2f max %.2f" % (min(s for _, s in seps), max(s for _, s in seps)))
