"""Score grant run 2026-12-05/r3/lab-b/001 against the pre-registered rules (prereg_grant_3body_2026-12-05.json).
Run with: python3 -I score_grant_3body_2026-12-06.py <repo_root>
Uses the pre-registered predictor (labs/lab-b/analysis/prereg_3body_moving_2026-12-05.py) loaded by path.
"""
import importlib.util, json, math, sys

root = sys.argv[1]
spec = importlib.util.spec_from_file_location(
    "pre", root + "/labs/lab-b/analysis/prereg_3body_moving_2026-12-05.py")
pre = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pre)

req = json.load(open(root + "/requests/2026-12-05/r3/lab-b/001.json"))
res = json.load(open(root + "/results/2026-12-05/r3/lab-b/001.json"))
setup = [(p["species"], tuple(p["pos"]), tuple(p["vel"])) for p in req["setup"]["particles"]]
T = req["setup"]["duration"]
dt = req["setup"]["sample_dt"]
samples = res["samples"]
ts = [s["t"] for s in samples]
meas = [[p["pos"] for p in s["particles"]] for s in samples]
idx = [k for k, t in enumerate(ts) if 0 < t <= T + 1e-9]
print("samples used:", len(idx), "t range", ts[idx[0]], ts[idx[-1]], "cost", res.get("cost"))

def pred_at(scale, gscale=1.0):
    out, _ = pre.run(setup, T, dt, scale=scale, gscale=gscale)
    return out

# primary prediction and sampling grid: out[k] is at t = k*dt, n_samp = T/dt
prim = pred_at(1.0)
# map each measured sample index to predicted frame by time
def frame(t):
    return int(round(t / dt))

def sse(scale):
    P = pred_at(scale)
    s = 0.0
    for k in idx:
        f = frame(ts[k])
        for i in range(3):
            for c in range(2):
                s += (P[f][i][c] - meas[k][i][c]) ** 2
    return s

# global K-factor by golden section on [0.8, 1.2]
a, b = 0.8, 1.2
g = (math.sqrt(5) - 1) / 2
c1 = b - g * (b - a); c2 = a + g * (b - a)
f1, f2 = sse(c1), sse(c2)
for _ in range(30):
    if f1 < f2:
        b, c2, f2 = c2, c1, f1
        c1 = b - g * (b - a); f1 = sse(c1)
    else:
        a, c1, f1 = c1, c2, f2
        c2 = a + g * (b - a); f2 = sse(c2)
f_hat = (a + b) / 2
N = 2 * 3 * len(idx)
sigma = 0.05
# SE from Fisher information at f_hat, using predicted derivative
h = 0.01
Pp = pred_at(f_hat + h); Pm = pred_at(f_hat - h)
s2 = 0.0
for k in idx:
    fr = frame(ts[k])
    for i in range(3):
        for c in range(2):
            d = (Pp[fr][i][c] - Pm[fr][i][c]) / (2 * h)
            s2 += d * d
se = sigma / math.sqrt(s2)
print("f_hat = %.5f   SE = %.5f   |f-1|/SE = %.2f" % (f_hat, se, abs(f_hat - 1) / se))
print("replicated by scale rule (|f-1| <= 3 SE):", abs(f_hat - 1) <= 3 * se)

# judged RMSE/L per particle vs primary prediction (t in (0, T])
for i, (sp, _, _) in enumerate(setup):
    s = 0.0; m = 0
    for k in idx:
        fr = frame(ts[k])
        for c in range(2):
            s += (prim[fr][i][c] - meas[k][i][c]) ** 2; m += 1
    rm = math.sqrt(s / m) / 10.0
    print("particle %d (%s) judged RMSE/L vs primary = %.5f  (pass <= 0.007, falsify > 0.021)" % (i, sp, rm))

# check against pre-registered positions at 0.25 .. 1.25
prereg = json.load(open(root + "/labs/lab-b/analysis/prereg_grant_3body_2026-12-05.json"))
print("\nmeasured vs pre-registered prediction at t:")
for tkey, pp in prereg["predictions"]["positions_by_t"].items():
    t = float(tkey)
    k = min(range(len(ts)), key=lambda q: abs(ts[q] - t))
    errs = [math.dist(meas[k][i], pp[i]) for i in range(3)]
    print("  t=%.2f  |meas - pred| per particle: %s" % (ts[k], ", ".join("%.4f" % e for e in errs)))
