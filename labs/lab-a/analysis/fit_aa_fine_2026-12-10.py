import importlib.util, sys
spec = importlib.util.spec_from_file_location("fit", "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-a/analysis/fit_aa_scale_power_2026-12-10.py")
F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
data = [F.load(r) for r in F.RUNS]
res = []
for i in range(0, 31):
    S = 0.970 + 0.001 * i
    for j in range(0, 17):
        P = 2.46 + 0.005 * j
        errs = [F.rmse(F.sim(req, S, P), meas) for req, meas in data]
        res.append((max(errs), S, P, errs))
res.sort()
for w, S, P, e in res[:10]:
    print(f"worst={w:.4f} S={S:.3f} P={P:.3f} " + " ".join(f"{x:.4f}" for x in e))
print("P=2.5 S=0.99 row:", [round(x[0],4) for x in res if abs(x[1]-0.99)<1e-9 and abs(x[2]-2.5)<1e-9])
