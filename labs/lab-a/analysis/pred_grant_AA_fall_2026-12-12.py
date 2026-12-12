import math
KN = {5:17.834, 6:16.617, 7:15.121, 8:13.432, 9:11.624}
xs = sorted(KN)
def K(r):
    r = min(max(r, 5.0), 9.0)  # clamp: the table is only defined on [5,9]
    for a,b in zip(xs, xs[1:]):
        if a <= r <= b:
            t=(r-a)/(b-a); return KN[a]+t*(KN[b]-KN[a])
def fall(r0, T, dt=0.0005, dump=(1,2,3,4,5,6)):
    # two A particles at rest on x-axis, centred; same-species pair law a = K(r)/r^2.5 (equal masses)
    p=[[5-r0/2,5.0],[5+r0/2,5.0]]; v=[[0.0,0.0],[0.0,0.0]]
    def acc(p):
        dx=p[1][0]-p[0][0]; dy=p[1][1]-p[0][1]; r=math.hypot(dx,dy)
        f=K(r)/r**2.5
        return [[f*dx/r,f*dy/r],[-f*dx/r,-f*dy/r]]
    a=acc(p); t=0.0; out={}; rmin=r0; tmin=0.0; nxt=0
    steps=int(round(T/dt))
    for s in range(steps):
        for i in range(2):
            for k in range(2): v[i][k]+=0.5*dt*a[i][k]
        for i in range(2):
            for k in range(2): p[i][k]+=dt*v[i][k]
        a=acc(p)
        for i in range(2):
            for k in range(2): v[i][k]+=0.5*dt*a[i][k]
        t+= dt
        r=math.hypot(p[1][0]-p[0][0],p[1][1]-p[0][1])
        if r<rmin: rmin=r; tmin=t
        for d in dump:
            if abs(t-d)<dt/2: out[d]=r
    return rmin,tmin,out
for r0 in [6.0,7.0,8.0]:
    rmin,tmin,out=fall(r0,6.0)
    print("r0=%.1f min_sep=%.3f at t=%.3f"%(r0,rmin,tmin), {k:round(v,3) for k,v in out.items()})

print("--- r0=8, T=5 sensitivity ---")
base=K
for scale in [0.9,1.0,1.1]:
    K=lambda r, s=scale: s*base(r)
    rmin,tmin,out=fall(8.0,5.0,dump=(1,2,3,4,5))
    print("K scale %.2f: r(t)=%s min=%.3f"%(scale,{k:round(v,3) for k,v in out.items()},rmin))
K=base
