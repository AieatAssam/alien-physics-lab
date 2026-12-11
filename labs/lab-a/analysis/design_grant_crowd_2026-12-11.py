"""Grant design check: 4 B particles at the corners of a square of side 4 about (5,5), rigid-ish rotation with
angular rate w (v = w * (-ry, rx)). Law (P-0046 pair law, N-body pairwise) min/max over T = 30. Run with -I."""
import importlib.util, math, sys
spec = importlib.util.spec_from_file_location("s", "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis/score_generic_2026-12-10.py")
sys.argv = ["x"]
s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)

def run(w, side=4.0, T=30.0):
    h = side / 2
    corners = [(5 - h, 5 - h), (5 + h, 5 - h), (5 + h, 5 + h), (5 - h, 5 + h)]
    parts = []
    for x, y in corners:
        rx, ry = x - 5, y - 5
        parts.append({"species": "B", "pos": [x, y], "vel": [-w * ry, w * rx]})
    req = {"setup": {"particles": parts, "duration": T, "sample_dt": 0.05}}
    tr = s.simulate(req, False)
    mins = min(math.dist(a, b) for p in tr.values() for i, a in enumerate(p) for b in p[i + 1:])
    maxs = max(math.dist(a, b) for p in tr.values() for i, a in enumerate(p) for b in p[i + 1:])
    return mins, maxs

if __name__ == "__main__":
    for w in [0.0, 0.05, 0.1, 0.15, 0.2]:
        mn, mx = run(w)
        print(f"w={w} law min pair sep={mn:.3f} max={mx:.3f}")
