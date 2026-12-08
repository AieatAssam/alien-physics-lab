# Score round-3 (2026-12-07) H-energy runs: pair separation before/after first contact.
import json, math, sys, os
base = sys.argv[1]
preds = {"001": 4.5, "002": 4.5, "003": 4.5, "004": 2.8, "005": 3.2, "006": 3.2}
for rid in sorted(preds):
    d = json.load(open(os.path.join(base, rid + ".json")))
    s = d["samples"]
    seps = []
    for smp in s:
        p = {q["id"]: q["pos"] for q in smp["particles"]}
        a, b = p[0], p[1]
        seps.append((smp["t"], math.dist(a, b)))
    init = sum(x for _, x in seps[:5]) / 5
    tc = next((t for t, x in seps if x < 0.5), None)
    if tc is None:
        post = []
        mx = max(x for _, x in seps)
        tmax = None
    else:
        post = [(t, x) for t, x in seps if t >= tc]
        mx = max(x for _, x in post)
        tmax = next(t for t, x in post if x == mx)
    minsep = min(x for _, x in seps)
    print(f"{rid} init_sep={init:.2f} min_sep={minsep:.3f} t_first_contact={tc} "
          f"post_max_sep={mx:.2f} at t={tmax} predicted>={preds[rid]} "
          f"overshoot_over_init={mx-init:+.2f} cost={d['cost']} n_samples={len(s)}")
