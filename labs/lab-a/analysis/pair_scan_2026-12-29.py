import sys, math
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis")
import sim2
P = {"mode": "H1", "c_att": 1.0, "c_rep": 1.0}
cands = {
 "AA rest 3.0": [("A",[3.5,5.0],[0,0]),("A",[6.5,5.0],[0,0])],
 "AA tang 0.3 at 3.0": [("A",[3.5,5.0],[0,0.3]),("A",[6.5,5.0],[0,-0.3])],
 "AA tang 0.6 at 3.0": [("A",[3.5,5.0],[0,0.6]),("A",[6.5,5.0],[0,-0.6])],
 "CC tang 0.3 at 3.0": [("C",[3.5,5.0],[0,0.3]),("C",[6.5,5.0],[0,-0.3])],
 "AB tang 0.3 at 3.0": [("A",[3.5,5.0],[0,0.3]),("B",[6.5,5.0],[0,-0.3])],
}
for name, pr in cands.items():
    parts=[{"species":s,"pos":p,"vel":v} for s,p,v in pr]
    T=30.0; samples=[{"t":k*0.1} for k in range(1,301)]
    pred=sim2.predict({"particles":parts,"duration":T,"_samples":samples},P,H=0.002)
    ts=sorted(pred)
    first1=next((t for t in ts if math.dist(pred[t][0],pred[t][1])<1.0),None)
    mind=min(math.dist(pred[t][0],pred[t][1]) for t in ts)
    wall=min(min(pred[t][i][0],pred[t][i][1],10-pred[t][i][0],10-pred[t][i][1]) for t in ts for i in range(2))
    print(f"{name}: first sep<1.0 at t={first1}, min sep={mind:.3f}, wall clear={wall:.3f}")
