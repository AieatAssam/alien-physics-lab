import importlib.util, math
spec = importlib.util.spec_from_file_location("ta", "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
def mk(pa, pc, va, vc, T=30, dt=0.05):
    return {"setup": {"particles": [{"species":"A","pos":pa,"vel":va},{"species":"C","pos":pc,"vel":vc}], "duration":T, "sample_dt":dt}}
# alternative K beyond 9: power-law continuation K(r)=K(9)*(9/r)^p, p=2.5 (r^-2.5 decay) vs flat
orig_K = ta.K
def K_alt(r):
    if r <= 9: return orig_K(r)
    return orig_K(9) * (9.0 / r) ** 1.0
designs = {
 "from_rest_x_4_6": ([3.0,5.0],[7.0,5.0],[0,0],[0,0]),
 "from_rest_x_2_8": ([2.0,5.0],[8.0,5.0],[0,0],[0,0]),
 "from_rest_x_1_9": ([1.0,5.0],[9.0,5.0],[0,0],[0,0]),
 "rest_diag_3_3_6_6": ([3.0,3.0],[6.0,6.0],[0,0],[0,0]),
 "mov_tan_x_2_8": ([2.0,5.0],[8.0,5.0],[0,0.3],[0,-0.3]),
}
for name,(pa,pc,va,vc) in designs.items():
    req = mk(pa,pc,va,vc,T=20)
    ta.K = orig_K; law_a = ta.run(req)
    ta.K = K_alt; law_b = ta.run(req)
    ta.K = orig_K
    sep = [math.dist(p[0],p[1]) for p in law_a.values()]
    # discrimination: RMSE/L between the two laws
    d = 0; c = 0
    for t in law_a:
        for i in range(2):
            d += sum((law_a[t][i][k]-law_b[t][i][k])**2 for k in range(2)); c += 2
    print(f"{name}: sep range [{min(sep):.2f},{max(sep):.2f}]  flat-vs-decay RMSE/L={math.sqrt(d/c)/10:.4f}  (T20)")
