import json, math, sys
root = sys.argv[1]
for i in ['001','002','003','004','005','006']:
    d = json.load(open(f"{root}/results/2026-12-18/r3/lab-c/{i}.json"))
    S = d['samples']
    seps = []
    for s in S:
        a, b = s['particles'][0]['pos'], s['particles'][1]['pos']
        seps.append((s['t'], math.dist(a, b)))
    fc = next((t for t, r in seps if r < 0.5), None)
    mn = min(seps, key=lambda x: x[1])
    after = [(t, r) for t, r in seps if fc is not None and t >= fc]
    mx = max(after, key=lambda x: x[1]) if after else None
    # bound: sep < 0.6 for >=4 time units after first contact
    bound_t = 0.0; cur = None
    best = 0.0
    for t, r in after:
        if r < 0.6:
            if cur is None: cur = t
            best = max(best, t - cur)
        else:
            cur = None
    end = seps[-1]
    print(i, f"first_contact={fc}", f"min_sep={mn[1]:.3f}@{mn[0]:.2f}", f"max_after_contact={mx[1]:.2f}@{mx[0]:.2f}" if mx else '', f"longest_bound_run={best:.2f}", f"end_sep={end[1]:.2f}")
