# P-0054 (single free particle, species B or C, specular walls): all lab-b single-particle B/C runs, error vs P-0054 model.
import sys, os, glob, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score_lib as sl
M54 = sl.ROOT + "/papers/P-0054/model.py"
for f in sorted(glob.glob(sl.ROOT + "/requests/*/r*/lab-b/*.json")):
    rid = os.path.relpath(f, sl.ROOT + "/requests")[:-5]
    req = json.load(open(f))
    parts = req["setup"]["particles"]
    if len(parts) != 1 or parts[0]["species"] not in "BC":
        continue
    if not os.path.exists(sl.ROOT + "/results/" + rid + ".json"):
        continue
    s = sl.score(M54, rid)
    vx, vy = parts[0]["vel"]
    print("%s %s pos=%s vel=(%.2f,%.2f) T=%s  e54=%s" % (rid, parts[0]["species"], parts[0]["pos"], vx, vy, req["setup"]["duration"],
          ("%.4f" % s["rmse_over_L"]) if s["status"] == "ok" else s))
