import sys, math
sys.path.insert(0, sys.argv[1])
import lawlib
base = lawlib.K
pos0=[[2.0,5.0],[5.0,7.5]]; vel0=[[1.0,0.0],[-1.0,0.0]]; sp=["A","B"]
times=[i*0.01 for i in range(1,301)]
def sim(mode, Kf):
    lawlib.K = Kf
    out = lawlib.simulate(pos0, vel0, sp, times, mode)
    lawlib.K = base
    return out
V = {"flat": sim("flat", base), "sqrt": sim("sqrt", base),
     "strong1.5": sim("flat", lambda r, mode="flat": base(r, mode)*(1.5 if r<2.5 else 1.0))}
def rmse(a,b):
    se=n=0
    for pa,pb in zip(a,b):
        for i in range(2):
            se += (pa[i][0]-pb[i][0])**2+(pa[i][1]-pb[i][1])**2; n+=2
    return math.sqrt(se/n)/lawlib.L
print("rmse/L flat-sqrt", round(rmse(V["flat"],V["sqrt"]),4))
print("rmse/L flat-strong", round(rmse(V["flat"],V["strong1.5"]),4))
print("rmse/L sqrt-strong", round(rmse(V["sqrt"],V["strong1.5"]),4))
for name in V:
    s=[math.dist(p[0],p[1]) for p in V[name]]
    print(name, "sep t=1,2,3:", round(s[99],3), round(s[199],3), round(s[299],3), "min", round(min(s),3))
