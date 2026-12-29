import itertools, json, math, sys
for p in sys.argv[1:]:
    req = json.load(open(p))
    ps = req["setup"]["particles"]
    sp = "".join(x["species"] for x in ps)
    d = [math.dist(a["pos"], b["pos"]) for a, b in itertools.combinations(ps, 2)]
    ok = len(ps) <= 4 and set(sp) <= set("ABC") and all(3.5 - 1e-3 <= x <= 9 + 1e-3 for x in d) and req["setup"]["duration"] <= 30
    print(req["request_id"], sp, "min_sep=%.2f max_sep=%.2f" % (min(d), max(d)), "in_domain" if ok else "OUT")
