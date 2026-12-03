import math, numpy as np
R=np.array([5.,6,7,8,9]); K=np.array([17.834,16.617,15.121,13.432,11.624])
def run(scale, T, r0=9.0, dt=0.001):
    # two particles at rest, horizontal, x 0.5 and 9.5 (r0=9), scale multiplies K (B-B guess)
    x=np.array([[0.5,5.0],[0.5+r0,5.0]]); v=np.zeros((2,2))
    def acc(p):
        d=p[1]-p[0]; r=math.hypot(*d)
        f=scale*np.interp(r,R,K)/r**2.5
        return np.array([f*d/r,-f*d/r])
    out=[]; t=0.0
    while t<T:
        a=acc(x); v=v+a*dt; x=x+v*dt; t+=dt
        r=np.linalg.norm(x[1]-x[0]); out.append((t,r))
        if r<2.5: break
    return out
for s in [1.0,0.5,0.34,0.6]:
    o=run(s,40)
    t25=next((t for t,r in o if r<2.5),None)
    t5=next((t for t,r in o if r<5),None)
    print(f"scale {s}: t(r<5)={t5}, t(r<2.5)={t25}")
