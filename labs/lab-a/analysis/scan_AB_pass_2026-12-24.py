"""Lab-a (Plumbline), 2026-12-24: scan A-B tangential pass (law-predicted periapsis) to choose a
sub-1 periapsis for the grant design. Uses the pair-sum law in design_2026-12-23_r3.py.
Run: python3 -I scan_AB_pass_2026-12-24.py"""
import importlib.util, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("d", os.path.join(HERE, "design_2026-12-23_r3.py"))
d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
def setup(vy, T=8.0):
    return {"particles": [
        {"species": "A", "pos": [2.5, 5.0], "vel": [0.0, -vy]},
        {"species": "B", "pos": [7.5, 5.0], "vel": [0.0, vy]}],
        "duration": T, "sample_dt": 0.01}
for vy in [0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0]:
    law = d.run(setup(vy))
    seps = sorted(((math.dist(law[t][0], law[t][1]), t) for t in law))
    print(f"vy={vy:4.2f}  law min sep {seps[0][0]:.3f} at t={seps[0][1]:.2f}  sep at T8 {math.dist(law[8.0][0], law[8.0][1]):.3f}")
