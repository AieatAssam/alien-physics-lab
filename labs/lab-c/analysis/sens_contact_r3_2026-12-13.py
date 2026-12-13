"""Step-size check of the P-0036 pair law through contact (lab-c, 2026-12-13).
Loads predict_r3_2026-12-13.py by path. Run with: python3 -I sens_contact_r3_2026-12-13.py"""
import importlib.util, os
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("pr", os.path.join(here, "predict_r3_2026-12-13.py"))
pr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pr)

for h in (0.002, 0.0005, 0.0001):
    for name in ("001 A-B rest r0 4.0 T10", "002 C-C rest r0 4.0 T10", "003 B-B rest r0 4.0 T10"):
        parts, T, dt = pr.CASES[name]
        tr = pr.run(parts, T, dt, h=h)
        s = [x for _, x, _ in tr]
        after = [x for t, x, _ in tr if t > 0.5]
        print(f"h={h} {name}: max sep {max(s):.3f}, max after t0.5 {max(after):.3f}, min {min(s):.4f}")
