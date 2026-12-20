import importlib.util, math
spec = importlib.util.spec_from_file_location("dn", "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-c/analysis/design_nocontact_2026-12-20.py")
dn = importlib.util.module_from_spec(spec); spec.loader.exec_module(dn)
parts = [dn.P("A", 6.29, 5.97, -0.465, 0.183), dn.P("B", 2.12, 0.93, 0.274, -0.418),
         dn.P("C", 5.24, 1.3, -0.496, -0.06), dn.P("C", 1.05, 4.7, -0.318, -0.386)]
init = min(math.dist(parts[a]["pos"], parts[b]["pos"]) for a in range(4) for b in range(a+1, 4))
print("initial min pair distance", round(init, 3))
print("fine step h=0.001, T30:", dn.min_sep(parts, 30.0, h=0.001, sample=0.02))
