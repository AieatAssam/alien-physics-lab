# Random search for in-domain P-0044 layouts (N=3, moving, T=3) whose predicted min pair sep stays >= 5.5.
import json, math, random, importlib.util
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p44", REPO + "/papers/P-0044/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
random.seed(7)
combos = {"001": "ABC", "002": "CCA", "003": "BBC", "004": "ACA"}
found = {}
for key, sp in combos.items():
    best = None
    for trial in range(4000):
        pos = [[random.uniform(1.0, 9.0), random.uniform(1.0, 9.0)] for _ in range(3)]
        ok = True
        for i in range(3):
            for j in range(i+1, 3):
                d = math.dist(pos[i], pos[j])
                if not (5.1 <= d <= 8.5): ok = False
        if not ok: continue
        vel = [[random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3)] for _ in range(3)]
        setup = {"particles":[{"species":sp[i],"pos":pos[i],"vel":vel[i]} for i in range(3)],"duration":3.0,"sample_dt":0.003}
        try:
            pr = m.predict(setup)
        except ValueError:
            continue
        ms = min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"]) for s in pr for i in range(3) for j in range(i+1,3))
        if best is None or ms > best[0]:
            best = (ms, setup)
        if ms >= 5.5 and trial > 0:
            pass
    print(key, sp, "best pred min sep %.2f" % best[0] if best else "none")
    found[key] = best[1] if best else None
    found[key+"_ms"] = best[0] if best else None
json.dump(found, open(REPO+"/out/labs/lab-b/analysis/search_P0044_2026-12-07.json","w"), indent=1)
