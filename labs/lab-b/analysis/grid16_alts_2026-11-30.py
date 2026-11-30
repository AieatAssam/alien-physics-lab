import math, sys
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-b/analysis")
import importlib.util
spec = importlib.util.spec_from_file_location("pc", "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-b/analysis/grid16_precheck_2026-11-30.py")
pc = importlib.util.module_from_spec(spec); spec.loader.exec_module(pc)

g = pc.grid()
def mind(traj):
    m = 1e9
    for s in traj:
        for i in range(16):
            for j in range(i+1, 16):
                m = min(m, math.dist(s[i], s[j]))
    return m

base, _ = pc.run(g, 1.0)
print("T=1 baseline min pair separation on samples: %.3f" % mind(base))
for T in (1.5, 2.0):
    b, _ = pc.run(g, T, dt_s=0.01)
    print("T=%.1f baseline min pair separation on samples: %.3f" % (T, mind(b)))

# Alternative pair laws at T=1
orig_K = pc.K
def K_zero_beyond9(r):
    if r >= 9.0: return 0.0
    return orig_K(r)
def K_zero_all(r):
    return 0.0
alts = {}
pc.K = K_zero_beyond9
a1, _ = pc.run(g, 1.0); alts["K=0 beyond r=9"] = a1
pc.K = K_zero_all
a2, _ = pc.run(g, 1.0); alts["no pair force (null)"] = a2
pc.K = orig_K
a3, _ = pc.run(g, 1.0, kscale=0.8); alts["collective 0.8x (N>2 screening)"] = a3
a4, _ = pc.run(g, 1.0, rho=pc.RHO*0.8); alts["rho x0.8"] = a4
for k, a in alts.items():
    print("T=1 %-32s RMSE/L vs baseline = %.5f" % (k, pc.rmse_over_L(base, a)))
