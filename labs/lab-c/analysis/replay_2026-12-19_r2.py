# Compare replay 2026-12-19 r2 001 with original 2026-12-18 r2 003 (same setup, T 10 vs T 20).
# Usage: python3 -I replay_2026-12-19_r2.py <repo_root>
import json, math, sys
root = sys.argv[1]
def load(p):
    return json.load(open(root + "/" + p))
orig = load("results/2026-12-18/r2/lab-c/003.json")
rep = load("results/2026-12-19/r2/lab-c/001.json")
req_o = load("requests/2026-12-18/r2/lab-c/003.json")
print("orig setup:", json.dumps(req_o["setup"]["particles"]))

def traj(res):
    out = {}
    for s in res["samples"]:
        out[round(s["t"], 6)] = {p["id"]: tuple(p["pos"]) for p in s["particles"]}
    return out
to = traj(orig); tr = traj(rep)
common = sorted(set(to) & set(tr))
print("orig samples", len(to), "replay samples", len(tr), "common", len(common))
# RMSE over t <= 10, per coordinate, divided by L=10 (both particles)
def rmse(ts_max):
    se = 0.0; n = 0; worst = (0, None)
    for t in common:
        if t > ts_max + 1e-9: continue
        for i in to[t]:
            a = to[t][i]; b = tr[t][i]
            d2 = (a[0]-b[0])**2 + (a[1]-b[1])**2
            se += d2; n += 2
            if d2 > worst[0]: worst = (d2, t)
    return math.sqrt(se / n) / 10.0, worst
r, w = rmse(10.0)
print("RMSE/L t<=10 replay vs orig: %.5f (worst sep dev %.3f at t=%s)" % (r, math.sqrt(w[0]), w[1]))
for tmax in (1, 3, 5, 7, 9):
    print("  t<=%d RMSE/L %.5f" % (tmax, rmse(tmax)[0]))
# separation time series from replay
def sep(d): return math.dist(d[0], d[1])
print("replay separation (every 0.5):")
rows = []
for t in sorted(tr):
    if abs((t*2) - round(t*2)) < 1e-6:
        rows.append("t=%.1f sep=%.3f" % (t, sep(tr[t])))
print("; ".join(rows))
# contact and bound stats
def stats(tr_):
    ts = sorted(tr_)
    first = next((t for t in ts if sep(tr_[t]) < 0.5), None)
    if first is None: return "no contact"
    after = [t for t in ts if t >= first]
    bound_time = sum(0.01 for t in after if sep(tr_[t]) < 0.6)
    mx = max(((sep(tr_[t]), t) for t in after))
    return "first contact %.2f, time with sep<0.6 after contact %.2f, max sep after contact %.2f at t=%.2f" % (first, bound_time, mx[0], mx[1])
print("orig:", stats(to))
print("replay:", stats(tr))
print("replay end (t=20) sep: %.3f" % sep(tr[max(tr)]))
