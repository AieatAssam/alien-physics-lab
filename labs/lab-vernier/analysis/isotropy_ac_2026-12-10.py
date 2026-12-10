"""Separation difference between the horizontal (001) and vertical (003) AC fits at 1.5, T 0.6,
compared with the pre-registered criterion (noise 0.07 on separation). Run: python3 -I isotropy_ac_2026-12-10.py"""
import importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location("r2fit", "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-vernier/analysis/fit_r2_pairs_2026-12-10.py")
F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
_, s0, ts, _, _, _ = F.load("2026-12-10/r2/lab-vernier/001")
Kh, _ = F.fit_K(s0, ts, F.load("2026-12-10/r2/lab-vernier/001")[3])
Kv, _ = F.fit_K(s0, ts, F.load("2026-12-10/r2/lab-vernier/003")[3])
dS = np.abs(F.integrate(s0, Kh, ts, 1e-3) - F.integrate(s0, Kv, ts, 1e-3))
print(f"K_horiz={Kh:+.2f} K_vert={Kv:+.2f} max |delta s| over window = {dS.max():.3f} (criterion: 0.07)")
