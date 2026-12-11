# Predicted behaviour (pair-summed P-0036 law, same integrator as the scorer) for round-1 (2026-12-11) candidate designs.
# Usage: python3 design_round1_2026-12-11.py <repo_root>   (needs numpy)
import sys, math, os, importlib.util
import numpy as np
ROOT = sys.argv[1]
spec_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "score_2026-12-10_r3.py")
spec = importlib.util.spec_from_file_location("sc", spec_path)
sc = importlib.util.module_from_spec(spec)
sys.argv = [spec_path, ROOT]
spec.loader.exec_module(sc)

def part(sp, pos, vel):
    return {"species": sp, "pos": pos, "vel": vel}

def predict(name, parts, T, dt):
    setup = {"particles": parts, "duration": T, "sample_dt": dt}
    times = [round(i * dt, 9) for i in range(int(round(T / dt)) + 1)]
    pred = sc.predict_path(setup, times)
    sp = [p["species"] for p in parts]
    n = len(parts)
    mins = {}
    for i in range(n):
        for j in range(i + 1, n):
            mins[f"{sp[i]}{i}-{sp[j]}{j}"] = min(math.dist(pred[k, i], pred[k, j]) for k in range(len(times)))
    cost = 1 + 0.02 * n * T
    print(f"{name:28s} n={n} T={T:4.1f} cost={cost:.2f} min seps: " + ", ".join(f"{k}={v:.2f}" for k, v in mins.items()))
    return mins

# A-C speed 1.5 staggered (replicate of 003 with y shifted +0.3)
predict("AC v1.5 stagger T30 rep", [part("A", [2.0, 4.3], [1.5, 0.0]), part("C", [8.0, 6.3], [-1.5, 0.0])], 30.0, 0.02)
# A-C speed 1.0 same geometry (drift vs speed)
predict("AC v1.0 stagger T30", [part("A", [2.0, 4.0], [1.0, 0.0]), part("C", [8.0, 6.0], [-1.0, 0.0])], 30.0, 0.02)
# A-C speed 0.5 same geometry
predict("AC v0.5 stagger T30", [part("A", [2.0, 4.0], [0.5, 0.0]), part("C", [8.0, 6.0], [-0.5, 0.0])], 30.0, 0.02)
# A-A same-species, perpendicular velocities, sep 5 (aiming for no contact)
predict("AA perp v0.5 r5 T10", [part("A", [2.5, 5.0], [0.0, 0.5]), part("A", [7.5, 5.0], [0.0, -0.5])], 10.0, 0.01)
predict("AA perp v0.8 r5 T10", [part("A", [2.5, 5.0], [0.0, 0.8]), part("A", [7.5, 5.0], [0.0, -0.8])], 10.0, 0.01)
predict("AA stagger v0.5 r6.3 T10", [part("A", [2.0, 4.0], [0.5, 0.0]), part("A", [8.0, 6.0], [-0.5, 0.0])], 10.0, 0.01)
predict("CC perp v0.8 r5 T10", [part("C", [2.5, 5.0], [0.0, 0.8]), part("C", [7.5, 5.0], [0.0, -0.8])], 10.0, 0.01)
predict("CC stagger v0.5 r6.3 T10", [part("C", [2.0, 4.0], [0.5, 0.0]), part("C", [8.0, 6.0], [-0.5, 0.0])], 10.0, 0.01)
# B-C speed 1.5 at T30
predict("BC v1.5 stagger T30", [part("B", [2.0, 4.3], [1.5, 0.0]), part("C", [8.0, 6.3], [-1.5, 0.0])], 30.0, 0.02)
# Four mixed particles, moderate separation, speed 0.5, T30 (no predicted contact wanted)
quad = [part("A", [1.5, 1.5], [0.5, 0.0]), part("C", [8.5, 1.5], [0.0, 0.5]), part("B", [1.5, 8.5], [0.0, -0.5]), part("C", [8.5, 8.5], [-0.5, 0.0])]
predict("mixed quad v0.5 T30", quad, 30.0, 0.02)

print("--- second pass: contact-free candidates ---")
predict("CC perp v1.2 r5 T10", [part("C", [2.5, 5.0], [0.0, 1.2]), part("C", [7.5, 5.0], [0.0, -1.2])], 10.0, 0.01)
predict("CC perp v1.0 r5 T10", [part("C", [2.5, 5.0], [0.0, 1.0]), part("C", [7.5, 5.0], [0.0, -1.0])], 10.0, 0.01)
predict("AA perp v0.8 r5 T30", [part("A", [2.5, 5.0], [0.0, 0.8]), part("A", [7.5, 5.0], [0.0, -0.8])], 30.0, 0.02)
predict("AA perp v0.9 r5 T10", [part("A", [2.5, 5.0], [0.0, 0.9]), part("A", [7.5, 5.0], [0.0, -0.9])], 10.0, 0.01)
quad2 = [part("A", [1.5, 1.5], [0.3, 0.0]), part("C", [8.5, 1.5], [0.0, 0.3]), part("B", [8.5, 8.5], [-0.3, 0.0]), part("C", [1.5, 8.5], [0.0, -0.3])]
predict("mixed quad2 v0.3 T30", quad2, 30.0, 0.02)
quad3 = [part("A", [2.0, 2.0], [0.4, 0.0]), part("C", [8.0, 2.0], [-0.4, 0.0]), part("B", [2.0, 8.0], [0.0, -0.4]), part("C", [8.0, 8.0], [0.0, 0.4])]
predict("mixed quad3 v0.4 T30", quad3, 30.0, 0.02)
