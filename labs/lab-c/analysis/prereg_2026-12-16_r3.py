# Pre-registration for 2026-12-16 r3 (written before results). Predicted first-contact times (separation below 0.5)
# from the P-0036 pair-summed law, integrated only to t = 2.5 (fast). Usage: python -I prereg_2026-12-16_r3.py <repo_root>
import sys, os, json, importlib.util, math
import numpy as np
REPO = sys.argv[1]
spec = importlib.util.spec_from_file_location("h", os.path.join(REPO, "labs/lab-c/analysis/score_2026-12-11_r3.py"))
_argv = sys.argv; sys.argv = [_argv[0], REPO]
h = importlib.util.module_from_spec(spec); spec.loader.exec_module(h)
sys.argv = _argv
D = os.path.join(REPO, "out/requests/2026-12-16/r3/lab-c")
out = {}
for n in range(1, 7):
    req = json.load(open(os.path.join(D, f"{n:03d}.json")))
    setup = dict(req["setup"]); setup["duration"] = 2.5
    times = list(np.arange(0.0, 2.5 + 1e-9, 0.005))
    pred = h.predict_path(setup, times)
    sp = [p["species"] for p in req["setup"]["particles"]]
    rec = {"request": req["request_id"], "species": "".join(sp), "init_sep": None, "first_contact": {}}
    n_p = len(sp)
    import itertools
    for i, j in itertools.combinations(range(n_p), 2):
        seps = [math.dist(pred[k, i], pred[k, j]) for k in range(len(times))]
        rec["first_contact"][f"{sp[i]}{i}-{sp[j]}{j}"] = next((round(t, 3) for t, s in zip(times, seps) if s < 0.5), None)
        rec.setdefault("init_sep_pairs", {})[f"{sp[i]}{i}-{sp[j]}{j}"] = round(seps[0], 3)
    out[req["request_id"]] = rec
    print(json.dumps(rec))
json.dump(out, open(os.path.join(REPO, "out/labs/lab-c/analysis/prereg_2026-12-16_r3.json"), "w"), indent=1)
