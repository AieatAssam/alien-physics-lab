"""Domain + predict() smoke check for lab-a's planned P-0057 review runs (2026-12-29 r2)."""
import glob, importlib.util, json, math, os, sys
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
sys.path.insert(0, os.path.join(ROOT, "tools"))
from domain import in_domain

spec = importlib.util.spec_from_file_location("p57", os.path.join(ROOT, "papers/P-0057/model.py"))
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)
claim = json.load(open(os.path.join(ROOT, "papers/P-0057/claim.json")))["claims"][0]
dom = {"species": claim["domain"]["species"], "r_range": claim["domain"]["r_range"],
       "max_particles": claim["domain"]["max_particles"]}

for path in sorted(glob.glob(os.path.join(ROOT, "out/requests/2026-12-29/r2/lab-a/*.json"))):
    req = json.load(open(path))
    s = req["setup"]
    ok = in_domain(dom, s)
    samples = model.predict(s)
    last = samples[-1]["particles"]
    dmin = min(math.dist(a["pos"], b["pos"]) for i, a in enumerate(last) for b in last[i + 1:])
    print(os.path.basename(path), "in_domain=%s" % ok, "n_samples=%d" % len(samples),
          "last_t=%.3f" % samples[-1]["t"], "final_min_pair=%.3f" % dmin)
