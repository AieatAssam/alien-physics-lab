# Score round-3 (2026-12-08) results for lab-c: per-pair min separation, first contact, post-contact max.
import json, math, sys, os, itertools
base = sys.argv[1]
for rid in ["001","002","003","004","005","006","007","008"]:
    path = os.path.join(base, rid + ".json")
    d = json.load(open(path))
    samples = d["samples"]
    n = len(samples[0]["particles"])
    print(f"== {rid} cost={d['cost']} n={n} samples={len(samples)} events={len(d.get('events',[]))} budget_left={d.get('budget_remaining')}")
    for i, j in itertools.combinations(range(n), 2):
        seps = []
        for smp in samples:
            p = {q["id"]: q["pos"] for q in smp["particles"]}
            seps.append((smp["t"], math.dist(p[i], p[j])))
        init = seps[0][1]
        tc = next((t for t, x in seps if x < 0.5), None)
        minsep = min(x for _, x in seps)
        if tc is None:
            post_max, tmax = None, None
        else:
            post = [(t, x) for t, x in seps if t >= tc]
            post_max = max(x for _, x in post)
            tmax = next(t for t, x in post if x == post_max)
        print(f"  pair {i}-{j}: init={init:.2f} min={minsep:.3f} contact_t={tc} post_max={post_max if post_max is None else round(post_max,2)} at t={tmax} end_sep={seps[-1][1]:.2f}")
