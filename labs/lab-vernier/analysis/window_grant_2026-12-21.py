"""First model time any pair is below 2.0 and 1.5, for the grant candidates. Usage: python3 -I window_grant_2026-12-21.py H1 H2"""
import importlib.util, math, os, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("cm", os.path.join(here, "charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
exec(open(os.path.join(here, "design_grant_2026-12-21.py")).read().split("for name in")[0].split("cands = ")[0])  # imports only
src = open(os.path.join(here, "design_grant_2026-12-21.py")).read()
ns = {}
exec(src.split("for name in")[0], {"__file__": os.path.join(here, "design_grant_2026-12-21.py")}, ns)
cands = ns["cands"]
for name in sys.argv[1:]:
    pred = cm.predict(cands[name])
    t2 = t15 = None
    for p in pred:
        P = [q["pos"] for q in p["particles"]]
        dmin = min(math.dist(P[i], P[j]) for i in range(len(P)) for j in range(i+1, len(P)))
        if t2 is None and dmin < 2.0: t2 = p["t"]
        if t15 is None and dmin < 1.5: t15 = p["t"]
    print(name, "first_sub2", t2, "first_sub1.5", t15, flush=True)
