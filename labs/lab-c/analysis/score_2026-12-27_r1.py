"""Score 2026-12-27/r1 lab-c runs.
001-003: law C (bounded scale x P-0036 K table; code from labs/lab-c/analysis/nbody_pairlaw_stdlib.py, read only),
  first time cumulative RMSE/L exceeds 0.010, against pre-registered windows.
004: RMSE/L of P-0056 predict() (lab-a's paper) against measured positions, bar 3 x 0.008 = 0.024.
Request 004's setup is not in the checkout; reconstructed from the notebook: A at (0.5, 9.5), vel (6, -4), T 30, dt 0.02.
Usage: python3 -I score_2026-12-27_r1.py <repo_root>"""
import importlib.util, json, math, os, sys
root = sys.argv[1]
L = 10.0

src = open(os.path.join(root, "labs/lab-c/analysis/nbody_pairlaw_stdlib.py")).read().replace("\nmain()\n", "\n")
ns = {}; exec(compile(src, "nb", "exec"), ns)
K0 = ns["K"]

def sim(parts, dur, dt, h=0.001):
    ns["K"] = lambda r: min(1.0, 0.39 + 0.30 * r) * K0(r)
    sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]; vel = [list(map(float, p["vel"])) for p in parts]
    out = [pos]; t = 0.0
    for i in range(1, int(round(dur / dt)) + 1):
        tg = i * dt
        while t < tg - 1e-12:
            hh = min(h, tg - t); pos, vel = ns["step"](pos, vel, hh, sp); t += hh
        out.append([list(p) for p in pos])
    ns["K"] = K0
    return out

def curve(samples, pred):
    se = 0.0; n = 0; rows = []
    for k, s in enumerate(samples):
        if k >= len(pred): break
        for p in s["particles"]:
            q = pred[k][p["id"]]; se += (p["pos"][0]-q[0])**2 + (p["pos"][1]-q[1])**2; n += 1
        rows.append((s["t"], math.sqrt(se / (2 * n)) / L))
    return rows

WINDOWS = {"001": (1.2, 2.2), "002": (1.6, 3.0), "003": (0.5, 2.0)}
for rid in ["001", "002", "003"]:
    req = json.load(open(os.path.join(root, f"requests/2026-12-27/r1/lab-c/{rid}.json")))
    res = json.load(open(os.path.join(root, f"results/2026-12-27/r1/lab-c/{rid}.json")))
    st = req["setup"]
    pred = sim(st["particles"], st["duration"], st["sample_dt"])
    rows = curve(res["samples"], pred)
    first = next((t for t, e in rows if e > 0.010 and t > 0), None)
    lo, hi = WINDOWS[rid]
    if first is None:
        verdict = "never above 0.010 -> FALSIFIED (window %s-%s)" % (lo, hi)
    elif lo <= first <= hi:
        verdict = "in window -> supported"
    else:
        verdict = "outside window -> FALSIFIED"
    print(f"== {rid} sep={math.dist(st['particles'][0]['pos'], st['particles'][1]['pos']):.2f} "
          f"species={[p['species'] for p in st['particles']]} T={st['duration']} "
          f"first C>0.010 at t={first}  window [{lo},{hi}] : {verdict}")
    for tm in (0.5, 1.0, 1.5, 2.0, 2.5, 3.0):
        e = [x for t, x in rows if t <= tm + 1e-9]
        if e: print(f"   t<={tm}: C {e[-1]:.4f}")

# 004: P-0056 review
spec = importlib.util.spec_from_file_location("P_0056", os.path.join(root, "papers/P-0056/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
st = {"particles": [{"species": "A", "pos": [0.5, 9.5], "vel": [6.0, -4.0]}], "duration": 30.0, "sample_dt": 0.02}
res = json.load(open(os.path.join(root, "results/2026-12-27/r1/lab-c/004.json")))
print("== 004 first sample pos (tracker, t=%s):" % res["samples"][0]["t"], res["samples"][0]["particles"][0]["pos"])
pred = m.predict(st)
se = 0.0; n = 0
pm = {round(s["t"], 6): s for s in pred}
for s in res["samples"]:
    q = pm.get(round(s["t"], 6))
    if q is None: continue
    p = s["particles"][0]; qq = q["particles"][0]["pos"]
    se += (p["pos"][0]-qq[0])**2 + (p["pos"][1]-qq[1])**2; n += 1
full = math.sqrt(se / (2 * n)) / L
print(f"   P-0056 full RMSE/L={full:.4f} (n={n}) bar 0.024 -> {'replicated' if full <= 0.024 else 'above bar'}")
