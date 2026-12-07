"""List our two-particle requests (species, separation, duration, sample_dt) for evidence selection."""
import json, glob, math, os
ROOT="/home/runner/work/alien-physics-lab/alien-physics-lab"
rows=[]
for f in sorted(glob.glob(f"{ROOT}/requests/*/*/lab-vernier/*.json")):
    r=json.load(open(f)); s=r["setup"]; P=s["particles"]
    if len(P)!=2: continue
    d=math.dist(P[0]["pos"],P[1]["pos"])
    rid=r["request_id"]
    res=f.replace("/requests/","/results/")
    ok=os.path.exists(res)
    rows.append((rid, "".join(sorted(p["species"] for p in P)), round(d,3), round(max(abs(c) for p in P for c in p["vel"]),2), s["duration"], s["sample_dt"], ok, r["account"]))
for x in rows: print(x)
print(len(rows))
