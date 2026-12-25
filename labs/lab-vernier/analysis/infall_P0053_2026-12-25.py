"""Pre-filing check for the P-0053 review designs (lab-vernier, 2026-12-25).

Reads the paper's public predict() (papers/P-0053/model.py) and reports, for each
candidate two-body design, the model's separation versus time. Used only to choose
observation windows before filing (notebook rule 12). Pure Python, no numpy.
"""
import importlib.util
import math
import sys

MODEL = sys.argv[1] if len(sys.argv) > 1 else "papers/P-0053/model.py"
spec = importlib.util.spec_from_file_location("p0053", MODEL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

DESIGNS = {
    "001 A-A rest r1.5 T2": ("A", "A", [4.0, 5.0], [5.5, 5.0], [0, 0], [0, 0], 2.0),
    "002 B-B rest r1.5 T2": ("B", "B", [4.0, 5.0], [5.5, 5.0], [0, 0], [0, 0], 2.0),
    "003 A-B head-on r2.0 v0.3 T2": ("A", "B", [4.0, 5.0], [6.0, 5.0], [0.3, 0], [-0.3, 0], 2.0),
    "004 C-C tangential r1.5 v0.3 T2": ("C", "C", [4.0, 5.0], [5.5, 5.0], [0, 0.3], [0, -0.3], 2.0),
    "005 A-C moving r1.5 v0.3 T6": ("A", "C", [4.0, 5.0], [5.5, 5.0], [0, 0.3], [0, -0.3], 6.0),
}

for name, (s0, s1, p0, p1, v0, v1, T) in DESIGNS.items():
    setup = {
        "particles": [
            {"species": s0, "pos": p0, "vel": v0},
            {"species": s1, "pos": p1, "vel": v1},
        ],
        "duration": T,
        "sample_dt": 0.01,
    }
    samples = mod.predict(setup)
    first_sub07 = None
    first_sub1 = None
    rows = []
    for smp in samples:
        a, b = smp["particles"][0]["pos"], smp["particles"][1]["pos"]
        r = math.dist(a, b)
        if first_sub1 is None and r < 1.0:
            first_sub1 = smp["t"]
        if first_sub07 is None and r < 0.7:
            first_sub07 = smp["t"]
        if round(smp["t"] * 100) % 50 == 0:
            rows.append((smp["t"], r))
    print(name)
    print("  sep(t):", "  ".join(f"t={t:.1f}:{r:.2f}" for t, r in rows))
    print(f"  first r<1.0 at t={first_sub1}, first r<0.7 at t={first_sub07}")
