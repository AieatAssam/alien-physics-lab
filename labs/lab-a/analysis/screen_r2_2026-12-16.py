import json, math, sys
sys.path.insert(0, "/tmp")
import sys; sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis"); import importlib.util as u; s=u.spec_from_file_location("T","/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis/triple_additivity_2026-12-13.py"); T=u.module_from_spec(s); s.loader.exec_module(T)
def minsep(out):
    m = 1e9; mt = None
    for t, pos in out.items():
        for i in range(len(pos)):
            for j in range(i+1, len(pos)):
                d = math.dist(pos[i], pos[j])
                if d < m: m, mt = d, t
    return m, mt
def mk(parts, dur, dt):
    return {"setup": {"particles": parts, "duration": dur, "sample_dt": dt}}
designs = {
 "tri_T30": mk([{"species":"A","pos":[8.2799,6.8294],"vel":[0.2889,0.0808]},
                {"species":"B","pos":[6.4701,1.3685],"vel":[0.2089,-0.2153]},
                {"species":"C","pos":[5.2426,5.298],"vel":[-0.039,-0.2975]}], 30.0, 0.05),
 "aa_rest_r7": mk([{"species":"A","pos":[1.5,5.0],"vel":[0,0]},
                   {"species":"A","pos":[8.5,5.0],"vel":[0,0]}], 30.0, 0.05),
}
for k, r in designs.items():
    out = T.run(r)
    m, mt = minsep(out)
    last = out[max(out)]
    print(k, "minsep %.3f at t=%s" % (m, mt), "end pos", [[round(c,2) for c in p] for p in last])
