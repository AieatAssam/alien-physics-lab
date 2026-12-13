# Design check for the grant proposal: released-from-rest attractive A-B pair, r0 = 4.0.
# Under a conservative central pair law, V(r) increases with r for an attractive force, so starting at rest
# the separation can never exceed r0 (energy bound). Check the P-0036 law's own predicted trajectory.
import sys, importlib.util, math
import numpy as np
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("sc", root + "/labs/lab-c/analysis/score_2026-12-11_r3.py")
sc = importlib.util.module_from_spec(spec)
sys.argv = [root + "/labs/lab-c/analysis/score_2026-12-11_r3.py", root]
spec.loader.exec_module(sc)
setup = {"particles": [{"species": "A", "pos": [3.0, 5.0], "vel": [0.0, 0.0]},
                       {"species": "B", "pos": [7.0, 5.0], "vel": [0.0, 0.0]}],
         "duration": 10.0, "sample_dt": 0.005}
times = [round(0.005 * k, 6) for k in range(1, 2001)]
pred = sc.predict_path(setup, times)
seps = np.array([math.dist(p[0], p[1]) for p in pred])
i_min = int(np.argmin(seps))
print(f"pred min sep {seps.min():.3f} at t={times[i_min]:.3f}")
first = next((t for t, s in zip(times, seps) if s < 1.0), None)
print(f"pred first sep<1.0 at t={first}")
print(f"pred max sep over run {seps.max():.3f} at t={times[int(np.argmax(seps))]:.3f}")
print(f"pred max sep before t=first contact (should be <=4.0): {seps[:i_min].max():.3f}")
