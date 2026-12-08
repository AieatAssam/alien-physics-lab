"""For every lab-b result with a request: flat-law prediction error vs time, first close approach (<1.0, <0.5),
and first time error exceeds 0.01 length units (2x tracker noise, rmse in length units)."""
import sys, os, glob, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lawlib as lw
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
rows = []
for res in sorted(glob.glob(f"{ROOT}/results/*/*/lab-b/*.json")):
    parts = res.split("/")
    d, r, lab, n = parts[-4], parts[-3], parts[-2], parts[-1][:-5]
    req = f"{ROOT}/requests/{d}/{r}/{lab}/{n}.json"
    if not os.path.exists(req):
        continue
    rq = json.load(open(req))
    rs = json.load(open(res))
    if rs.get("status") != "ok" or not rs.get("samples"):
        continue
    sp = [p["species"] for p in rq["setup"]["particles"]]
    N = len(sp)
    samp = rs["samples"]
    times = [s["t"] for s in samp]
    try:
        pred = lw.simulate([p["pos"] for p in rq["setup"]["particles"]], [p["vel"] for p in rq["setup"]["particles"]], sp, times)
    except Exception as e:
        continue
    first_bad = None
    errs_hist = []
    first_close1 = None
    first_close05 = None
    mind = 9
    for s, pp in zip(samp, pred):
        ps = s["particles"]
        e2 = 0.0
        for o in ps:
            i = o["id"]
            e2 += (pp[i][0] - o["pos"][0]) ** 2 + (pp[i][1] - o["pos"][1]) ** 2
        err = math.sqrt(e2 / (2 * len(ps)))  # length units; tracker noise sd 0.05 per coordinate
        dmin = min((math.dist(ps[a]["pos"], ps[b]["pos"]) for a in range(len(ps)) for b in range(a + 1, len(ps))), default=9)
        if first_close1 is None and dmin < 1.0:
            first_close1 = s["t"]
        if first_close05 is None and dmin < 0.5:
            first_close05 = s["t"]
        errs_hist.append((s["t"], err))
        if first_bad is None and len(errs_hist) >= 5 and all(e > 0.12 for _, e in errs_hist[-5:]):
            first_bad = errs_hist[-5][0]  # start of the 5-sample run above threshold
    rows.append((f"{d}/{r}/{lab}/{n}", N, rq["setup"]["duration"], first_close1, first_close05, first_bad, sp))
for row in rows:
    if row[3] is not None or row[5] is not None:
        print(row[0], 'N=%d T=%s' % (row[1], row[2]), 'first<1.0 at', None if row[3] is None else round(row[3],2), 'first<0.5 at', None if row[4] is None else round(row[4],2), 'first err>0.12 at', None if row[5] is None else round(row[5],2), row[6])
print('total runs', len(rows))
