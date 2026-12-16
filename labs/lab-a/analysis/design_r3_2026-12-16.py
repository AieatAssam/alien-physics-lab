"""Round-3 design screen (lab-a, 2026-12-16). Tests whether the pair law with K held flat at K(5) below r=5
and exponent P=2.5 holds for REPULSIVE pairs at short range (B-C, A-C at rest), where the triple's B-C
separation falls to ~2.7. Variant: K below 5 scaled by factor f (f=1 is the baseline law).
Run: python3 -I design_r3_2026-12-16.py"""
import importlib.util as u, math
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
s = u.spec_from_file_location("T", f"{ROOT}/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
T = u.module_from_spec(s); s.loader.exec_module(T)
L = 10.0
def mk(parts, dur, dt):
    return {"setup": {"particles": parts, "duration": dur, "sample_dt": dt}}
designs = {
 "BC_r2.8": mk([{"species":"B","pos":[3.6,5.0],"vel":[0,0]},{"species":"C","pos":[6.4,5.0],"vel":[0,0]}], 10.0, 0.05),
 "BC_r3.5": mk([{"species":"B","pos":[3.25,5.0],"vel":[0,0]},{"species":"C","pos":[6.75,5.0],"vel":[0,0]}], 10.0, 0.05),
 "AC_r3.0": mk([{"species":"A","pos":[3.5,5.0],"vel":[0,0]},{"species":"C","pos":[6.5,5.0],"vel":[0,0]}], 10.0, 0.05),
}
def run_scaled(req, f):
    old = T.K_TAB[:]; 
    # scale K on r<5 only: K(r<=5) -> f*K(5) via a flat multiplier applied below the first node
    orig = T.K
    def K2(r):
        return f * orig(r) if r < 5 else orig(r)
    T.K = K2
    try:
        return T.run(req)
    finally:
        T.K = orig
for name, req in designs.items():
    base = T.run(req)
    init = [math.dist(base[0.0][0], base[0.0][1])]
    mins = min(math.dist(p[0], p[1]) for p in base.values())
    maxs = max(math.dist(p[0], p[1]) for p in base.values())
    print(name, "init sep %.2f" % init[0], "sep range over run [%.2f, %.2f]" % (mins, maxs))
    for f in [1.2, 0.8]:
        alt = run_scaled(req, f)
        d = [math.dist(alt[t][0], base[t][0]) for t in base]
        print(f"   K<5 x{f}: max particle-0 gap from baseline {max(d):.3f}, at t=5 gap {math.dist(alt[5.0][0], base[5.0][0]):.3f}")
    print("   baseline pos at t=2,5,10:", [[round(c,2) for c in base[t][1]] for t in [2.0, 5.0, 10.0]])
    inside = all(0 <= c <= L for p in base.values() for q in p for c in q)
    print("   stays inside chamber:", inside)
