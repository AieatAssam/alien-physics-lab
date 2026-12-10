import json, glob, math, os, sys
root = sys.argv[1]
rows = []
for rp in sorted(glob.glob(os.path.join(root, "requests/*/r*/lab-c/*.json"))):
    req = json.load(open(rp))
    ps = req["setup"]["particles"]
    if len(ps) != 2:
        continue
    sp = sorted(p["species"] for p in ps)
    if sp != ["A", "C"]:
        continue
    r0 = math.dist(ps[0]["pos"], ps[1]["pos"])
    spd = max(math.hypot(*p["vel"]) for p in ps)
    d = req["setup"]["duration"]
    rid = req["request_id"]
    rp2 = rp.replace("/requests/", "/results/")
    cost = None
    if os.path.exists(rp2):
        cost = json.load(open(rp2)).get("status")
    rows.append((rid, req["account"], round(r0, 2), round(spd, 2), d, cost, ps[0]["vel"], ps[1]["vel"]))
for r in rows:
    print(r)
print(len(rows))
