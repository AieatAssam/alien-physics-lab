# Lists lab-b runs that lie inside P-0054 / P-0055 domains and scores them with those models (2-D RMSE/L).
import glob, json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score_lib as sl
ROOT = sl.ROOT
M54 = ROOT + "/papers/P-0054/model.py"
M55 = ROOT + "/papers/P-0055/model.py"
rows = []
for f in sorted(glob.glob(ROOT + "/requests/*/r*/lab-b/*.json")):
    rid = os.path.relpath(f, ROOT + "/requests")[:-5]
    req = json.load(open(f))
    setup = req["setup"]
    parts = setup["particles"]
    n = len(parts)
    sp = "".join(p["species"] for p in parts)
    rs = [math.dist(parts[i]["pos"], parts[j]["pos"]) for i in range(n) for j in range(i + 1, n)]
    vmax = max(math.hypot(*p["vel"]) for p in parts)
    T = setup["duration"]
    rpath = ROOT + "/results/" + rid + ".json"
    if not os.path.exists(rpath):
        continue
    res = json.load(open(rpath))
    if res.get("status") not in (None, "ok"):
        continue
    in55 = set(sp) <= set("ABC") and n <= 4 and (not rs or (min(rs) >= 3.5 - 1e-3 and max(rs) <= 9 + 1e-3))
    in54 = n == 1 and set(sp) <= set("BC")
    if not (in55 or in54):
        continue
    e54 = sl.score(M54, rid)["rmse_over_L"] if in54 else None
    e55 = sl.score(M55, rid)["rmse_over_L"] if in55 else None
    rows.append((rid, sp, n, rs, vmax, T, in54, e54, in55, e55))
for r in rows:
    rid, sp, n, rs, vmax, T, in54, e54, in55, e55 = r
    print("%s %-4s n=%d rmin=%s vmax=%.2f T=%-5s P54=%s e54=%s P55=%s e55=%s" % (
        rid, sp, n, ("%.2f" % min(rs)) if rs else "-", vmax, T, in54,
        ("%.4f" % e54) if e54 is not None else "-", in55, ("%.4f" % e55) if e55 is not None else "-"))
print("total", len(rows))
