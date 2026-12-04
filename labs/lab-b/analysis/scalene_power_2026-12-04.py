"""Power check for a scalene B triangle grant pitch (lab-b, Icarus), 2026-12-04. Run with python3 -I.
Law: P-0038 pair law (B-B, equal masses, a_i = rho K(r)/r^2.5 toward j, rho = 0.3505), per pair.
Judged metric as in h26_power_2026-12-04.py (noise 0.05 per coordinate, L = 10, bar 0.021).
Alternatives: null (zero force), rho +10% and -10%. Shows the power to see each.
"""
import math, importlib.util, sys
spec = importlib.util.spec_from_file_location("h26", "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-b/analysis/h26_power_2026-12-04.py")
h = importlib.util.module_from_spec(spec); spec.loader.exec_module(h)

def tri(a, b, c):
    # B0 at (2,2), B1 at (2+a,2), B2 from side lengths: |B0B2| = b, |B1B2| = c
    x2 = (b*b - c*c + a*a) / (2*a); y2 = math.sqrt(max(b*b - x2*x2, 0.0))
    return [[2.0, 2.0], [2.0 + a, 2.0], [2.0 + x2, 2.0 + y2]]

sp = ["B", "B", "B"]
mass = {"A": 1.0, "B": 1.0}
for (a, b, c) in [(5.0, 6.0, 6.5), (4.5, 5.5, 6.5), (4.0, 5.0, 6.0), (4.5, 5.0, 6.0), (5.0, 5.5, 6.5)]:
    x0 = tri(a, b, c)
    d = [math.dist(x0[i], x0[j]) for i in range(3) for j in range(i+1, 3)]
    ref, mind = h.run(sp, x0, {"AA": 0, "AB": 0, "BB": 0.3505}, mass=mass, T=3.0, dt=0.01)
    res = []
    for name, g in [("null", 0.0), ("rho+10%", 0.3505*1.1), ("rho-10%", 0.3505*0.9)]:
        alt, m2 = h.run(sp, x0, {"AA": 0, "AB": 0, "BB": g}, mass=mass, T=3.0, dt=0.01)
        res.append(f"{name} true {h.judged(ref, alt):.4f} (min sep {m2:.2f})")
    print((a, b, c), "init sides", [round(v, 3) for v in d], "ref min sep", round(mind, 2), "|", "; ".join(res))
