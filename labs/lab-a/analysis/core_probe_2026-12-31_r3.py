import json, math
Q={"A":1.0,"B":0.5,"C":-0.5}; M={"A":1.0,"B":0.72,"C":0.42}
NODE_R=[2.5,3.0,3.5,5.0,6.0,7.0,8.0,9.0]; NODE_K=[16.941,18.034,18.285,17.834,16.617,15.121,13.432,11.624]
def K(r):
    if r<=NODE_R[0]: return NODE_K[0]
    if r>=NODE_R[-1]: return NODE_K[-1]
    for i in range(len(NODE_R)-1):
        if NODE_R[i]<=r<=NODE_R[i+1]:
            w=(r-NODE_R[i])/(NODE_R[i+1]-NODE_R[i]); return NODE_K[i]+w*(NODE_K[i+1]-NODE_K[i])
TAU=0.08
for n in range(1,18):
    rid=f"{n:03d}"
    req=json.load(open(f"requests/2026-12-31/r3/lab-a/{rid}.json"))
    res=json.load(open(f"results/2026-12-31/r3/lab-a/{rid}.json"))
    P=req["setup"]["particles"]
    if len(P)!=2: continue
    sa,sb=P[0]["species"],P[1]["species"]
    x0,x1=P[0]["pos"],P[1]["pos"]; v0,v1=P[0]["vel"],P[1]["vel"]
    d0=[x1[k]-x0[k] for k in range(2)]; vd=[v1[k]-v0[k] for k in range(2)]
    r0=math.hypot(*d0); u=[d0[k]/r0 for k in range(2)]
    rows=[]
    for s in res["samples"]:
        if s["t"]>TAU+1e-9: break
        p=s["particles"]; t=s["t"]
        d=[p[1]["pos"][k]-p[0]["pos"][k] for k in range(2)]
        rows.append((t,[d[k]-d0[k]-t*vd[k] for k in range(2)]))
    # 2-param LS: y = a*t^2/2 + j*t^3/6 ; project onto u
    S11=S12=S22=B1=B2=0.0
    for t,D in rows:
        y=D[0]*u[0]+D[1]*u[1]
        p1=t*t/2; p2=t**3/6
        S11+=p1*p1; S12+=p1*p2; S22+=p2*p2; B1+=p1*y; B2+=p2*y
    det=S11*S22-S12*S12
    a=(S22*B1-S12*B2)/det
    qq=Q[sa]*Q[sb]; rr=max(r0,0.5)
    f=qq*K(rr)/rr**2.5
    gm=-f*(1/M[sa]+1/M[sb])
    print(f"{rid} {sa}{sb} r0={r0:.2f} |vd|={math.hypot(*vd):.2f} g_meas={a:+9.2f} g_H1={gm:+9.2f} ratio={a/gm if abs(gm)>1e-9 else float('nan'):+.3f}")
