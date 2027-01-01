"""Quadratic fit r(t)=r0+v0 t+a0 t^2/2 to 2-body probes 2027-01-01 r1 lab-a 004-024.
a0 is the separation acceleration (negative = closing). Predicted separation acceleration from the
P-0059 pair law (same K table, R_FLOOR 0.5, QiQj>0 attracts in predict()) is -(f/Mi + f/Mj)."""
import json, math, os, sys

sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-a/analysis")
from probe_core_2027_01_01 import polyfit, h1_acc, Q
BASE = "/home/runner/work/alien-physics-lab/alien-physics-lab"
def quad(ts, ys):
    # centred time for conditioning
    tm = sum(ts)/len(ts); x = [t - tm for t in ts]
    c = polyfit(x, ys, 2)
    res = [y - sum(c[i]*xx**i for i in range(3)) for xx, y in zip(x, ys)]
    s2 = sum(r*r for r in res)/(len(ys)-3)
    # SE of c2 from (X^T X)^-1 diag: approximate via sum of powers
    n=len(x); m2=sum(xx**2 for xx in x)/n; m4=sum(xx**4 for xx in x)/n; m6=sum(xx**6 for xx in x)/n
    # for centred x, var(c2) for quadratic regression = s2 / (n * var(x^2 residual))
    mx2=m2; varq = (m4 - m2*m2)  # residual variance of x^2 after projection on 1 and x (x odd)
    se_c2 = math.sqrt(s2/(n*varq)) if varq>0 else float('nan')
    return c, math.sqrt(s2), se_c2
rows=[]
for k in range(4, 25):
    key=f"{k:03d}"
    rq=json.load(open(f"{BASE}/requests/2027-01-01/r1/lab-a/{key}.json"))
    rs=json.load(open(f"{BASE}/results/2027-01-01/r1/lab-a/{key}.json"))
    P=rq["setup"]["particles"]; si, sj = P[0]["species"], P[1]["species"]
    req=math.dist(P[0]["pos"], P[1]["pos"])
    ts=[s["t"] for s in rs["samples"]]
    rad=[math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]) for s in rs["samples"]]
    c, sig, se = quad(ts, rad)
    a0 = 2*c[2]; se_a = 2*se
    fi, fj = h1_acc(req, si, sj)
    pred = -(fi+fj)
    # the requested velocity for the closing runs
    v_req = [P[0]["vel"], P[1]["vel"]]
    tm = sum(ts)/len(ts)
    rows.append((key, si+sj, req, c[0]+c[1]*(-tm)*0, c[0], a0, se_a, pred, sig, v_req))
    print(f"{key} {si}{sj} req={req:.3f} sig_r={sig:.4f} a0={a0:+8.1f} +/- {se_a:5.1f} pred={pred:+8.1f} v_req={v_req}")
