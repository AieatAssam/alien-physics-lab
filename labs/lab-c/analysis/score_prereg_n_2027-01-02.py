"""Score a pre-registered law C prediction (samples stored in prereg json) against a result json, any particle count.

Reports RMSE/L over t <= scored window, the max particle deviation over the window and at the window end,
and the measured minimum pair separation. Verdict follows the falsifiers written in the prereg file.

Usage: python3 -I score_prereg_n_2027-01-02.py <prereg.json> <result.json> <rmse_bar> <dev_bar>
  Example (sub-1 pair, bars 0.05 RMSE/L, no per-particle bar):  ... prereg_subone_AC_2027-01-02.json results/.../001.json 0.05 inf
"""
import json, math, sys

pr = json.load(open(sys.argv[1]))
res = json.load(open(sys.argv[2]))
rmse_bar, dev_bar = float(sys.argv[3]), float(sys.argv[4])
L = pr.get("L", 10.0)
tmax = pr.get("scored_window_t_max", 2.0)
se = cnt = 0
mx = 0.0
end = None
for s in pr["samples"]:
    if s["t"] > tmax + 1e-9:
        break
    m = res["samples"][round(s["t"] / 0.01)]
    assert abs(m["t"] - s["t"]) < 1e-9, (m["t"], s["t"])
    devs = []
    for k, p in enumerate(s["pos"]):
        q = m["particles"][k]["pos"]
        d = math.dist(p, q)
        devs.append(d)
        se += d * d
        cnt += 2
    mx = max(mx, max(devs))
    if abs(s["t"] - tmax) < 1e-9:
        end = devs
rmse = math.sqrt(se / cnt) / L
meas_min = min(
    math.dist(x["particles"][a]["pos"], x["particles"][b]["pos"])
    for x in res["samples"] if x["t"] <= tmax + 1e-9
    for a in range(len(x["particles"])) for b in range(a + 1, len(x["particles"]))
)
print(f"t <= {tmax}: RMSE/L = {rmse:.4f}; max particle dev = {mx:.3f}; dev at window end = {[round(d, 3) for d in end]}")
print(f"measured min pair sep over window = {meas_min:.3f}; events = {res.get('events')}")
fired = rmse >= rmse_bar or (end is not None and max(end) > dev_bar)
print("verdict:", "FALSIFIER FIRED" if fired else "passes (no falsifier fired)")
