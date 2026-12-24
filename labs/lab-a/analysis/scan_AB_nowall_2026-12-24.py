"""Lab-a (Plumbline), 2026-12-24: find A-B tangential passes with law periapsis < 1 that stay off the walls
(all positions in [0.2, 9.8]) over T=8. Uses design_2026-12-23_r3.py (pair-sum law). Run: python3 -I scan_AB_nowall_2026-12-24.py"""
import importlib.util, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("d", os.path.join(HERE, "design_2026-12-23_r3.py"))
d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
def setup(x0, y0, vy, T=8.0, xa=None):
    return {"particles": [
        {"species": "A", "pos": [x0, y0], "vel": [0.0, -vy]},
        {"species": "B", "pos": [x0 + 5.0, y0], "vel": [0.0, vy]}],
        "duration": T, "sample_dt": 0.01}
res = []
for x0 in [2.5]:
    for y0 in [5.0]:
        for vy in [x / 100 for x in range(40, 260, 5)]:
            s = setup(x0, y0, vy)
            law = d.run(s)
            seps = sorted(((math.dist(law[t][0], law[t][1]), t) for t in law))
            coords = [c for t in law for p in law[t] for c in p]
            ok = min(coords) > 0.2 and max(coords) < 9.8
            if ok and seps[0][0] < 1.0 and seps[0][1] > 0.5:
                res.append((vy, seps[0][0], seps[0][1], min(coords), max(coords)))
for r in res: print("vy=%.2f  periapsis %.3f at t=%.2f  coord range [%.2f, %.2f]" % (r[0], r[1], r[2], r[3], r[4]))
print("n candidates:", len(res))
