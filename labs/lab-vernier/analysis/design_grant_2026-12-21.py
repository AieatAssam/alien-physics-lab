"""Screen hand-picked 4-particle grant setups with the frozen charge-mass model (pair and wall clearance over T).
Usage: python3 -I design_grant_2026-12-21.py [name ...]
"""
import importlib.util, json, math, os, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("cm", os.path.join(here, "charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
cands = {
 "H1": {"particles": [
   {"species":"A","pos":[2.0,2.0],"vel":[0.0,0.1]},
   {"species":"B","pos":[7.0,2.0],"vel":[0.0,0.0]},
   {"species":"C","pos":[2.0,7.0],"vel":[0.1,0.0]},
   {"species":"B","pos":[7.0,7.0],"vel":[0.0,0.0]}],
   "duration": 6.0, "sample_dt": 0.02},
 "H2": {"particles": [
   {"species":"A","pos":[1.5,5.0],"vel":[0.2,0.0]},
   {"species":"B","pos":[5.0,1.5],"vel":[0.0,0.2]},
   {"species":"C","pos":[8.5,5.0],"vel":[-0.2,0.0]},
   {"species":"A","pos":[5.0,8.5],"vel":[0.0,-0.2]}],
   "duration": 6.0, "sample_dt": 0.02},
}
for name in (sys.argv[1:] or list(cands)):
    s = cands[name]
    pred = cm.predict(s)
    minsep = (1e9, None); minwall = (1e9, None)
    for p in pred:
        P = [q["pos"] for q in p["particles"]]
        for i in range(len(P)):
            for j in range(i+1, len(P)):
                d = math.dist(P[i], P[j])
                if d < minsep[0]: minsep = (d, p["t"])
            x, y = P[i]
            w = min(x, 10-x, y, 10-y)
            if w < minwall[0]: minwall = (w, p["t"])
    print(name, "min_pair_sep %.3f @t=%s" % minsep, "min_wall %.3f @t=%s" % minwall, "n", len(pred), flush=True)
