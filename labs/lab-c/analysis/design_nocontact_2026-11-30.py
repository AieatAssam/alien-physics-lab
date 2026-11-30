import math, sys
G=23.63; P=2.099; L=10.0
def run(r0, T=2.5, h=1e-3):
    # A-A at rest, centred on chamber; 1D along x (y same), pair law (G/2)/r^P, no walls hit for r0<=8
    x=[5-r0/2,5+r0/2]; v=[0.0,0.0]
    def acc(x):
        r=abs(x[1]-x[0]); a=(G/2)/r**P
        return [a,-a]
    t=0; rmin=r0; rmax=r0
    n=int(round(T/h))
    for _ in range(n):
        # RK4 on (x,v)
        def f(x,v): return v, acc(x)
        k1x,k1v=f(x,v)
        x2=[x[i]+h/2*k1x[i] for i in range(2)]; v2=[v[i]+h/2*k1v[i] for i in range(2)]
        k2x,k2v=f(x2,v2)
        x3=[x[i]+h/2*k2x[i] for i in range(2)]; v3=[v[i]+h/2*k2v[i] for i in range(2)]
        k3x,k3v=f(x3,v3)
        x4=[x[i]+h*k3x[i] for i in range(2)]; v4=[v[i]+h*k3v[i] for i in range(2)]
        k4x,k4v=f(x4,v4)
        x=[x[i]+h/6*(k1x[i]+2*k2x[i]+2*k3x[i]+k4x[i]) for i in range(2)]
        v=[v[i]+h/6*(k1v[i]+2*k2v[i]+2*k3v[i]+k4v[i]) for i in range(2)]
        t+=h
        r=abs(x[1]-x[0]); rmin=min(rmin,r); rmax=max(rmax,r)
    return rmin, abs(x[1]-x[0])
for r0 in [2.25,3.0,3.5,4.0,4.5,5.0,6.0]:
    rmin,rend=run(r0)
    print(f"r0={r0:4.2f}  rmin(T2.5)={rmin:.3f}  r(T2.5)={rend:.3f}")
