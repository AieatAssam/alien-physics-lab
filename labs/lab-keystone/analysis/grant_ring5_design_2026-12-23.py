import importlib.util, math, json
spec = importlib.util.spec_from_file_location("p52", "/home/runner/work/alien-physics-lab/alien-physics-lab/papers/P-0052/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
R=3.5; cx=cy=5.0; s=0.1
sp=list("ABCAC")
th=[math.pi/2+2*math.pi*k/5 for k in range(5)]
pos=[[round(cx+R*math.cos(t),4), round(cy+R*math.sin(t),4)] for t in th]
vel=[[round(-s*math.sin(t),4), round(s*math.cos(t),4)] for t in th]
print("pos",pos); print("vel",vel)
dt=0.01; T=3.0
p=[list(x) for x in pos]; v=[list(x) for x in vel]
mins=[]; n=int(round(T/dt)); t=0.0; first=None; rows=[]
for i in range(1,n+1):
    p,v=m._step(p,v,sp,dt); t=round(i*dt,4)
    mn=min(math.dist(p[a],p[b]) for a in range(5) for b in range(a+1,5))
    mins.append((t,mn))
    if first is None and mn<2.5: first=t
print("first sub-2.5 time", first, "min over T", min(x[1] for x in mins), "at t", min(mins,key=lambda x:x[1])[0])
for t_ in [0.5,1.0,1.5,2.0,2.5,3.0]:
    k=int(round(t_/dt))-1
    print(t_, mins[k])
json.dump({"pos":pos,"vel":vel,"species":sp}, open("/tmp/kdesign/setup.json","w"))
