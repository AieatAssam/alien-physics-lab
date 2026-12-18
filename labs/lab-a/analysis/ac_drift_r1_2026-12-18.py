import importlib.util, math
spec = importlib.util.spec_from_file_location("ta", "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
req, meas = ta.load("2026-12-18/r1/lab-a/001")
law = ta.run(req)
for t in sorted(meas)[::40]:
    m = meas[t]; l = law[t]
    e = math.sqrt(sum((l[i][k]-m[i][k])**2 for i in range(2) for k in range(2))/2)/10
    sep_m = math.dist(m[0], m[1]); sep_l = math.dist(l[0], l[1])
    print(f"t={t:5.2f} sep_meas={sep_m:6.3f} sep_law={sep_l:6.3f} rmse/L={e:.4f}")
