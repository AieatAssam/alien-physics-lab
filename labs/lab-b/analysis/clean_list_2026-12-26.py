# Clean (no measured pair < 2.5 at any sample) in-domain lab-b runs for P-0055, with e55 (full run) and t<=2 errors.
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score_lib as sl
M55 = sl.ROOT + "/papers/P-0055/model.py"
ids = [l.split()[0] for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "scan_domains_2026-12-26.txt")) if l.startswith("2026")]
rows = []
for rid in ids:
    req = sl.load_request(rid); res = sl.load_result(rid)
    s = sl.score(M55, rid)
    if s["status"] != "ok":
        continue
    mind = 99.0
    for smp in res["samples"]:
        P = smp["particles"]
        for i in range(len(P)):
            for j in range(i + 1, len(P)):
                mind = min(mind, math.dist(P[i]["pos"], P[j]["pos"]))
    sp = "".join(p["species"] for p in req["setup"]["particles"])
    vmax = max(math.hypot(*p["vel"]) for p in req["setup"]["particles"])
    rows.append((rid, sp, len(sp), req["setup"]["duration"], vmax, s["rmse_over_L"], mind))
clean = [r for r in rows if r[6] >= 2.5]
print("clean in-domain runs:", len(clean), " of", len(rows))
print("clean & moving & T>=10:")
for r in sorted(clean, key=lambda r: -r[3]):
    if r[4] > 0 and r[3] >= 10:
        print("  %s %-5s n=%d T=%-5s vmax=%.2f e55=%.4f minpair=%.2f" % (r[0], r[1], r[2], r[3], r[4], r[5], r[6]))
print("max clean e55:", max(r[5] for r in clean))
print("clean e55 > 0.12:", [(r[0], round(r[5], 3)) for r in clean if r[5] > 0.12])
