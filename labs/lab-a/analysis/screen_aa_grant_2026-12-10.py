import math
KN = {5:17.834, 6:16.617, 7:15.121, 8:13.432, 9:11.624}
def K(r):
    xs = sorted(KN)
    for a,b in zip(xs, xs[1:]):
        if a <= r <= b:
            t=(r-a)/(b-a); return KN[a]+t*(KN[b]-KN[a])
    return None
def run(v_t, r0=7.0, T=30.0, dt=0.001):
    # relative tangential speed v_t, centred in chamber
    p=[[5-r0/2,5.0],[5+r0/2,5.0]]; v=[[0,-v_t/2],[0,v_t/2]]
    def acc(p):
        dx=p[1][0]-p[0][0]; dy=p[1][1]-p[0][1]; r=math.hypot(dx,dy)
        k=K(r)
        if k is None: raise OverflowError(r)
        f=k/r**2.5
        return [[f*dx/r,f*dy/r],[-f*dx/r,-f*dy/r]]
    a=acc(p); rs=[]; inside=True
    for _ in range(int(T/dt)):
        for i in range(2):
            for k in range(2): v[i][k]+=0.5*dt*a[i][k]
        for i in range(2):
            for k in range(2): p[i][k]+=dt*v[i][k]
        a=acc(p)
        for i in range(2):
            for k in range(2): v[i][k]+=0.5*dt*a[i][k]
        rs.append(math.hypot(p[1][0]-p[0][0],p[1][1]-p[0][1]))
        if any(c<0 or c>10 for pt in p for c in pt): inside=False
    return min(rs),max(rs),inside
vc=math.sqrt(2*K(7.0)/7.0**1.5)
print("vc(A-A,r=7)=%.4f"%vc)
for f in [0.80,0.85,0.90,0.95,0.98,0.99,0.995,1.00,1.005,1.01,1.05]:
    try:
        mn,mx,ins=run(f*vc,T=30.0,dt=0.002)
        print("f=%.3f v=%.4f min=%.3f max=%.3f inside=%s"%(f,f*vc,mn,mx,ins))
    except OverflowError as e:
        print("f=%.3f v=%.4f leaves table (r=%s)"%(f,f*vc,e))
