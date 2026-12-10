import importlib.util, json, math, os, sys
import numpy as np
ROOT=sys.argv[1]
spec=importlib.util.spec_from_file_location("p45", os.path.join(ROOT,"papers/P-0045/model.py"))
p45=importlib.util.module_from_spec(spec); spec.loader.exec_module(p45)
for rid in ["101","102","103","104","105"]:
    req=json.load(open(os.path.join(ROOT,f"requests/2026-12-10/r2/lab-c/{rid}.json")))
    res=json.load(open(os.path.join(ROOT,f"results/2026-12-10/r2/lab-c/{rid}.json")))
    S=res["samples"]; t=np.array([s["t"] for s in S])
    meas=np.array([[q["pos"] for q in sorted(s["particles"],key=lambda q:q["id"])] for s in S])
    pred=np.array([[q["pos"] for q in sorted(s["particles"],key=lambda q:q["id"])] for s in p45.predict(req["setup"])])
    inst=np.sqrt(np.mean((pred-meas)**2,axis=(1,2)))/10.0
    sm=np.linalg.norm(meas[:,0]-meas[:,1],axis=1)
    sp=np.linalg.norm(pred[:,0]-pred[:,1],axis=1)
    ca=np.where(sm<0.5)[0]; kc=ca[0] if len(ca) else len(t)
    ex=np.where(inst>0.021)[0]
    kx=ex[0] if len(ex) else None
    pre=inst[:kc]
    print(rid, f"first approach t={t[kc] if kc<len(t) else None}",
          f"| inst max pre-approach={pre.max():.4f} at t={t[pre.argmax()]:.2f} (meas sep {sm[pre.argmax()]:.2f})",
          f"| first inst>0.021 at t={t[kx] if kx is not None else None} meas sep={sm[kx]:.2f} pred sep={sp[kx]:.2f}" if kx is not None else "| never >0.021",
          f"| inst at approach-1 (t={t[kc-1]:.2f}, sep {sm[kc-1]:.2f}) = {inst[kc-1]:.4f}")
