import math, sys, json
src = open(sys.argv[1]).read().rsplit("main()", 1)[0]
exec(src)
dt=0.015
pos=[(1,1),(5,1),(9,1),(1,5),(9,5),(1,9),(5,9),(9,9)]
sp=["A","B","C","A","B","C","A","B"]
# counter-rotating tangential velocity 0.2 about centre (5,5): ccw for (x>5 or ...). use v = 0.2*(-(y-5), x-5)/r
parts=[]
for s,p in zip(sp,pos):
    dx,dy=p[0]-5,p[1]-5; r=math.hypot(dx,dy)
    v=[0.2*(-dy/r), 0.2*(dx/r)]
    parts.append({"species":s,"pos":list(p),"vel":v})
out=simulate(parts,30.0,dt,h=0.002)
n=8; t1=None; pr=None; dmin=9; tmin=0
for k,ps in enumerate(out):
    for a in range(n):
        for b in range(a+1,n):
            d=math.dist(ps[a],ps[b])
            if d<dmin: dmin=d; tmin=k*dt
            if d<1.0 and t1 is None: t1=k*dt; pr=(a,b)
print("first<1 t=",t1,pr,"global min",round(dmin,3),"at",round(tmin,2))
# first time any pair < 2 (for a looser window)
t2=None
for k,ps in enumerate(out):
    if any(math.dist(ps[a],ps[b])<2.0 for a in range(n) for b in range(a+1,n)): t2=k*dt; break
print("first<2 t=",t2)
json.dump({"particles":parts}, open("/tmp/lc_candidate.json","w"))
print(json.dumps(parts))
