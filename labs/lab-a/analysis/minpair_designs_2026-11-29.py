"""Min pair along the charge-model prediction for the 2026-11-29 request designs (P29 table). Run: python3 -I ... <root> <site>"""
import importlib.util, json, math, os, sys
sys.path.insert(0, sys.argv[2])
import numpy as np  # noqa: E402
ROOT = sys.argv[1]
os.environ["KTAB"] = "P29"
spec = importlib.util.spec_from_file_location("nb", os.path.join(ROOT, "out/labs/lab-a/analysis/nbody_charge_2026-11-29.py"))
nb = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0], ROOT, sys.argv[2]]
spec.loader.exec_module(nb)
for i in range(1, 6):
    r = json.load(open(os.path.join(ROOT, "out/requests/2026-11-29/r1/lab-a/%03d.json" % i)))
    s = r["setup"]
    sp = [p["species"] for p in s["particles"]]
    x0 = [p["pos"] for p in s["particles"]]
    traj = nb.run_model(x0, sp, s["duration"], 0.01)
    m = min(math.dist(p[a], p[b]) for p in traj for a in range(len(p)) for b in range(a + 1, len(p)))
    print("%03d %s T=%.1f min pair (model) %.3f" % (i, "".join(sp), s["duration"], m))
