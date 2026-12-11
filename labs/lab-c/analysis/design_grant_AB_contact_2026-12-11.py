# Pair-law prediction for the grant proposal: A-B head-on contact with tracker and census, T10.
# Usage: python3 design_grant_AB_contact_2026-12-11.py <repo_root>   (needs numpy)
import sys, math, os, importlib.util
import numpy as np
ROOT = sys.argv[1]
spec_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "score_2026-12-10_r3.py")
spec = importlib.util.spec_from_file_location("sc", spec_path)
sc = importlib.util.module_from_spec(spec)
sys.argv = [spec_path, ROOT]
spec.loader.exec_module(sc)
sc.H = 0.002
parts = [{"species": "A", "pos": [3.0, 5.0], "vel": [0.5, 0.0]}, {"species": "B", "pos": [7.0, 5.0], "vel": [-0.5, 0.0]}]
dt = 0.01
times = [round(i * dt, 9) for i in range(int(round(10 / dt)) + 1)]
pred = sc.predict_path({"particles": parts, "duration": 10.0, "sample_dt": dt}, times)
seps = [math.dist(pred[k, 0], pred[k, 1]) for k in range(len(times))]
k = int(np.argmin(seps))
print(f"law: min sep {seps[k]:.3f} at t={times[k]:.2f}; first sep < 1.0 at t={next((t for t, s in zip(times, seps) if s < 1.0), None)}")
print(f"cost T10 n=2: {1 + 0.02*2*10:.2f}")
