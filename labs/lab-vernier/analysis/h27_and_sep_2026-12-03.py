"""(1) initial pair separations of P-0039 review runs; (2) P-0039 probe 015 with R_HI raised (scope note only);
(3) H27 close-range B-B constant fit on 2026-12-01/r3/lab-vernier/013-014 (1D relative motion).
Usage: python3 -I h27_and_sep_2026-12-03.py <repo_root>
"""
import importlib.util, json, math, os, sys
ROOT = sys.argv[1]
RES = os.path.join(ROOT, "results", "2026-12-01", "r3", "lab-vernier")
REQ = os.path.join(ROOT, "requests", "2026-12-01", "r3", "lab-vernier")

def load(pid):
    spec = importlib.util.spec_from_file_location("m_" + pid.replace("-", "_"), os.path.join(ROOT, "papers", pid, "model.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def init_sep(setup):
    p = setup["particles"]
    return math.dist(p[0]["pos"], p[1]["pos"])

for n in ["001","002","003","004","005","006","007","008","015"]:
    rq = json.load(open(f"{REQ}/{n}.json"))
    print(n, [x["species"] for x in rq["setup"]["particles"]], "r0=%.4f" % init_sep(rq["setup"]), "dt", rq["setup"]["sample_dt"], "T", rq["setup"]["duration"])

# probe 015 with the claim-text range (7.5) instead of predict()'s 7.1
m = load("P-0039"); m.R_HI = 7.5
rq = json.load(open(f"{REQ}/015.json")); rs = json.load(open(f"{RES}/015.json"))
samp = m.predict(rq["setup"])
tot = n = 0
for s, ms in zip(samp, rs["samples"]):
    for p, q in zip(s["particles"], ms["particles"]):
        for c in range(2):
            tot += (p["pos"][c] - q["pos"][c]) ** 2; n += 1
print("probe015 judged-style RMSE/L (R_HI=7.5, not cited): %.5f" % (math.sqrt(tot / n) / 10))

# H27: separation s(t) from two runs; model s'' = -2K/s^2.5, s(0)=1, s'(0)=0
def sep_series(res):
    return [(s["t"], math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"])) for s in res["samples"]]

def model_series(K, ts, dt_int=1e-4):
    s, v, t, out, idx = 1.0, 0.0, 0.0, [], 0
    ts = sorted(ts)
    for tt in ts:
        while t < tt - 1e-12:
            h = min(dt_int, tt - t)
            a = lambda s_: -2 * K / s_ ** 2.5
            k1s, k1v = v, a(s)
            k2s, k2v = v + 0.5*h*k1v, a(s + 0.5*h*k1s)
            k3s, k3v = v + 0.5*h*k2v, a(s + 0.5*h*k2s)
            k4s, k4v = v + h*k3v, a(s + h*k3s)
            s += h/6*(k1s + 2*k2s + 2*k3s + k4s); v += h/6*(k1v + 2*k2v + 2*k3v + k4v); t += h
        out.append(s)
    return out

data = []
for n in ["013", "014"]:
    rs = json.load(open(f"{RES}/{n}.json")); rq = json.load(open(f"{REQ}/{n}.json"))
    ser = sep_series(rs)
    print(n, "r0 init", round(init_sep(rq["setup"]), 4), "T", rq["setup"]["duration"], "dt", rq["setup"]["sample_dt"], "npts", len(ser))
    data.append((n, ser))

def fit(ser, lo=3.5, hi=4.3):
    ts = [t for t, _ in ser if t > 0]; ys = [y for t, y in ser if t > 0]
    best = None
    for i in range(0, 801):
        K = lo + (hi - lo) * i / 800
        pred = model_series(K, ts, 2e-4)
        sse = sum((p - y) ** 2 for p, y in zip(pred, ys))
        if best is None or sse < best[1]: best = (K, sse)
    K = best[0]; rms = math.sqrt(best[1] / len(ts))
    return K, rms

for n, ser in data:
    K, rms = fit(ser)
    print(n, "K_fit=%.3f  resid_rms_sep=%.4f" % (K, rms))
    for Kc in (3.86, 3.98):
        ts = [t for t, _ in ser if t > 0]; ys = [y for t, y in ser if t > 0]
        pred = model_series(Kc, ts, 2e-4)
        print("   K=%.2f  rms=%.4f  s(0.3)pred=%.4f" % (Kc, math.sqrt(sum((p-y)**2 for p,y in zip(pred,ys))/len(ts)), pred[-1]))
