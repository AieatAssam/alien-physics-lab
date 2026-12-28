# Frozen charge-mass predictions for the round-3 requests (lab-vernier, 2026-12-28), recorded before any result exists.
# Usage: python3 -I <script> <repo_root>
import importlib.util, math, sys, json
spec = importlib.util.spec_from_file_location("cm", sys.argv[1] + "/labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py")
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
REQ = {
 "001_grant3": dict(T=1.0, dt=0.0005, parts=[("A",[4.2,4.6],[2.5,0.0]),("C",[5.8,4.6],[-2.5,0.0]),("B",[5.0,8.0],[0.0,-0.3])]),
 "002_repeat": dict(T=1.0, dt=0.0005, parts=[("A",[4.2,4.6],[2.5,0.0]),("C",[5.8,4.6],[-2.5,0.0]),("B",[5.0,8.0],[0.0,-0.3])]),
 "003_grant4": dict(T=1.0, dt=0.0005, parts=[("A",[4.2,4.6],[2.5,0.0]),("C",[5.8,4.6],[-2.5,0.0]),("B",[5.0,8.0],[0.0,-0.3]),("B",[9.0,9.0],[0.0,0.0])]),
 "004_AB15":  dict(T=1.0, dt=0.0005, parts=[("A",[4.25,5.0],[0.0,0.0]),("B",[5.75,5.0],[0.0,0.0])]),
}
for k, r in REQ.items():
    setup = dict(particles=[{"species": s, "pos": p, "vel": v} for s, p, v in r["parts"]], duration=r["T"], sample_dt=r["dt"])
    out = cm.predict(setup)
    n = len(r["parts"])
    pair_min = min(math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]) for s in out)
    wall = min(min(x, y, 10 - x, 10 - y) for s in out for x, y in (p["pos"] for p in s["particles"]))
    last = [[round(c, 3) for c in p["pos"]] for p in out[-1]["particles"]]
    print(k, f"pair01_min {pair_min:.3f} wall_min {wall:.3f} final {last}")
