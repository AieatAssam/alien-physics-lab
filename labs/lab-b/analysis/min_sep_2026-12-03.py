import json, math, sys
root = sys.argv[1]
for suf in sys.argv[2:]:
    res = json.load(open(f"{root}/results/{suf}.json"))
    m = 1e9
    for s in res["samples"]:
        ps = [p["pos"] for p in s["particles"]]
        for i in range(len(ps)):
            for j in range(i+1, len(ps)):
                m = min(m, math.dist(ps[i], ps[j]))
    print(suf, "min measured pair sep", round(m, 3), "events", len(res["events"]), "nsamples", len(res["samples"]))
