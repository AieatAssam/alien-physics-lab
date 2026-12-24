import json, math, os, sys
root = sys.argv[1]
ids = ["2026-12-23/r3/lab-c/002","2026-12-23/r3/lab-c/003","2026-12-22/r3/lab-c/001","2026-12-22/r3/lab-c/002",
       "2026-12-22/r2/lab-c/001","2026-12-22/r2/lab-c/002","2026-12-21/r3/lab-c/001","2026-12-21/r3/lab-c/002",
       "2026-12-21/r3/lab-c/003","2026-12-21/r3/lab-c/014","2026-12-21/r1/lab-c/009"]
for rid in ids:
    d, rnd, lab, n = rid.split("/")[0], rid.split("/")[1], rid.split("/")[2], rid.split("/")[3]
    p = os.path.join(root, f"requests/{d}/{rnd}/{lab}/{n}.json")
    if not os.path.exists(p): print(rid, "MISSING request"); continue
    req = json.load(open(p)); st = req["setup"]; parts = st["particles"]
    sp = [q["species"] for q in parts]
    r0 = math.dist(parts[0]["pos"], parts[1]["pos"]) if len(parts) == 2 else None
    vel = [q["vel"] for q in parts]
    print(rid, "acct", req["account"], "N", len(parts), "species", "".join(sp), "r0", r0 and round(r0,3),
          "T", st["duration"], "dt", st["sample_dt"], "moving", any(v != [0,0] and v != [0.0,0.0] for v in vel),
          "res", os.path.exists(os.path.join(root, f"results/{d}/{rnd}/{lab}/{n}.json")))
