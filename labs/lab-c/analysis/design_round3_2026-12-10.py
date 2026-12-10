# Predicted minimum separations (P-0036 pair-summed law, scorer functions) for lab-c 2026-12-10 r3 candidate designs.
# Usage: python3 design_round3_2026-12-10.py <repo_root>   (numpy)
import importlib.util, sys, math, itertools
import numpy as np
spec = importlib.util.spec_from_file_location("s", "out/labs/lab-c/analysis/score_2026-12-10_r2.py")
s = importlib.util.module_from_spec(spec); sys.argv = ["x", sys.argv[1]]; spec.loader.exec_module(s)
def P(sp, pos, vel):
    return {"species": sp, "pos": pos, "vel": vel}
D = {
 "R001 A-C head-on r0 5 speed1.5 T10": ([P("A",[2.5,5.0],[1.5,0.0]),P("C",[7.5,5.0],[-1.5,0.0])],10.0),
 "R002 A-C receding r0 4 speed1.5 T10": ([P("A",[3.0,5.0],[-1.5,0.0]),P("C",[7.0,5.0],[1.5,0.0])],10.0),
 "R003 A-C staggered speed1.5 T30": ([P("A",[2.0,4.0],[1.5,0.0]),P("C",[8.0,6.0],[-1.5,0.0])],30.0),
 "R004 A-C rest r0 5 T30": ([P("A",[2.5,5.0],[0.0,0.0]),P("C",[7.5,5.0],[0.0,0.0])],30.0),
 "R005 B-C staggered replicate y+0.5 T4": ([P("B",[2.0,4.5],[1.5,0.0]),P("C",[8.0,6.5],[-1.5,0.0])],4.0),
 "R006 B-C staggered T10": ([P("B",[2.0,4.0],[1.5,0.0]),P("C",[8.0,6.0],[-1.5,0.0])],10.0),
 "R007 A,B,C triple T10": ([P("A",[2.0,2.0],[1.0,0.0]),P("C",[8.0,2.0],[-1.0,0.0]),P("B",[5.0,7.0],[0.0,-0.5])],10.0),
 "R008 A,B,C,C quad T10": ([P("A",[1.5,1.5],[0.8,0.2]),P("B",[8.5,1.5],[-0.6,0.5]),P("C",[1.5,8.5],[0.4,-0.8]),P("C",[8.5,8.5],[-0.5,-0.5])],10.0),
 "R009 A,B,C,C quad T30": ([P("A",[1.5,1.5],[0.8,0.2]),P("B",[8.5,1.5],[-0.6,0.5]),P("C",[1.5,8.5],[0.4,-0.8]),P("C",[8.5,8.5],[-0.5,-0.5])],30.0),
 "R010 A-C head-on r0 6.9 speed1.5 T10": ([P("A",[2.05,5.0],[1.5,0.0]),P("C",[8.95,5.0],[-1.5,0.0])],10.0),
 "R011 A-C tangential r0 4 speed1.5 T10": ([P("A",[3.0,5.0],[0.0,1.5]),P("C",[7.0,5.0],[0.0,-1.5])],10.0),
 "R012 A-C head-on r0 3.5 speed1.5 T4": ([P("A",[3.25,5.0],[1.5,0.0]),P("C",[6.75,5.0],[-1.5,0.0])],4.0),
 "R013 A-A staggered speed1.5 T10": ([P("A",[2.0,4.0],[1.5,0.0]),P("A",[8.0,6.0],[-1.5,0.0])],10.0),
 "R014 C-C staggered speed1.5 T10": ([P("C",[2.0,4.0],[1.5,0.0]),P("C",[8.0,6.0],[-1.5,0.0])],10.0),
 "R015 A,C,C triple T10": ([P("A",[2.0,2.0],[1.0,0.0]),P("C",[8.0,2.0],[-1.0,0.0]),P("C",[5.0,7.0],[0.0,-0.5])],10.0),
 "R016 B-C head-on r0 8 speed1.5 T10": ([P("B",[1.0,5.0],[1.5,0.0]),P("C",[9.0,5.0],[-1.5,0.0])],10.0),
}
for name,(parts,T) in D.items():
    setup={"particles":parts,"duration":T,"sample_dt":0.01}
    times=np.arange(0,T+1e-9,0.01).round(9)
    sp=[p["species"] for p in parts]
    pos=np.array([p["pos"] for p in parts],float)
    pred=s.predict_path(setup,times)
    mins=[]
    for i,j in itertools.combinations(range(len(parts)),2):
        d=[math.dist(pred[k,i],pred[k,j]) for k in range(len(times))]
        mins.append(f"{sp[i]}{i}-{sp[j]}{j} min={min(d):.2f}")
    r0=[round(math.dist(parts[i]["pos"],parts[j]["pos"]),2) for i,j in itertools.combinations(range(len(parts)),2)]
    inbox=all(0<=c<=10 for p in parts for c in p["pos"])
    print(f"{name}: r0={r0} inbox={inbox} | " + "; ".join(mins))
