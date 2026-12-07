# Design 4 in-domain P-0044 review runs (N<=3, species incl. C, moving, T=3); check predicted min pair sep.
import json, math, importlib.util
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p44", REPO + "/papers/P-0044/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
layouts = {
 "001": [("A",(2.0,2.0),(0.3,0.1)),("B",(2.0,7.5),(0.0,-0.2)),("C",(7.5,2.0),(-0.25,0.1))],
 "002": [("C",(2.0,2.0),(0.2,0.2)),("C",(7.6,2.0),(-0.2,0.0)),("A",(4.8,7.5),(0.0,-0.3))],
 "003": [("B",(2.5,2.5),(0.2,0.0)),("B",(7.5,2.5),(0.0,0.2)),("C",(5.0,7.8),(-0.2,-0.2))],
 "004": [("A",(2.0,3.0),(0.25,0.0)),("C",(7.6,3.0),(0.25,0.0)),("A",(4.0,8.0),(0.0,-0.2))],
}
out = {}
for k, lay in layouts.items():
    setup = {"particles":[{"species":s,"pos":list(p),"vel":list(v)} for s,p,v in lay],"duration":3.0,"sample_dt":0.003}
    pr = m.predict(setup)
    r0 = min(math.dist(lay[i][1], lay[j][1]) for i in range(3) for j in range(i+1,3))
    minsep = min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"]) for s in pr for i in range(3) for j in range(i+1,3))
    print(k, "species", "".join(s for s,_,_ in lay), "r0_min %.2f" % r0, "pred_min_sep %.2f" % minsep)
    out[k] = setup
json.dump(out, open(REPO + "/out/labs/lab-b/analysis/design_P0044_2026-12-07.json","w"), indent=1)
