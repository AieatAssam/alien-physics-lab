import sys, importlib.util, math
import numpy as np
root = sys.argv[1]
scorer = root + "/labs/lab-c/analysis/score_2026-12-11_r3.py"
spec = importlib.util.spec_from_file_location("sc", scorer)
sc = importlib.util.module_from_spec(spec)
sys.argv = [scorer, root]
spec.loader.exec_module(sc)
P = lambda sp,x,y: {"species": sp, "pos": [x,y], "vel": [0.0,0.0]}
designs = {
 "r001 B-C r1 at 6/7": {"particles":[P("B",6.0,3.0),P("C",7.0,3.0)],"duration":1.0,"sample_dt":0.005},
 "r002 A-C r1 at 4.5/5.5": {"particles":[P("A",4.5,7.0),P("C",5.5,7.0)],"duration":1.0,"sample_dt":0.005},
 "r003 B-C r2 at 3/5": {"particles":[P("B",3.0,3.0),P("C",5.0,3.0)],"duration":1.0,"sample_dt":0.005},
 "grant 4-particle": {"particles":[P("B",4.5,2.0),P("C",5.5,2.0),P("A",3.0,7.0),P("C",5.0,7.0)],"duration":1.0,"sample_dt":0.005},
}
for name, s in designs.items():
    times = list(np.arange(0, s["duration"] + 1e-9, s["sample_dt"]))
    p = np.array(sc.predict_path(s, times))
    d = [math.dist(p[k,i], p[k,j]) for k in range(p.shape[0]) for i in range(p.shape[1]) for j in range(i+1,p.shape[1])]
    print(f"{name}: pos min {p.min():.3f} max {p.max():.3f}; sep min {min(d):.3f}, sep at end {[round(math.dist(p[-1,i],p[-1,j]),3) for i in range(p.shape[1]) for j in range(i+1,p.shape[1])]}")
