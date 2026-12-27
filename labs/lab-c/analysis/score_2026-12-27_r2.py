"""Score 2026-12-27/r2 lab-c runs 001-005 against the pre-registered bars in NOTEBOOK (round 2).
Law C: bounded scale s(r)=min(1,0.39+0.30r) x P-0036 K table (integrator read from labs/lab-c/analysis/nbody_pairlaw_stdlib.py, read only).
Metric: cumulative RMSE/L (L=10) vs measured tracker positions; first time > 0.010.
Usage: python3 -I score_2026-12-27_r2.py <repo_root>"""
import json, math, os, sys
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
        rows.append((s["t"], math.sqrt(se / (2 * n)) / L, min(math.dist(p["pos"], s["particles"][1-p["id"]]["pos"]) for p in s["particles"])))
    return rows

# pre-registered bars: (window or None for "never", note)
BARS = {"001": (None, "H-rel: never through 3.0 (unless contact); H-lab: 0.8-1.5"),
        "002": ((0.8, 1.5), "H-sym: 0.8-1.5; H-odd: never"),
        "003": ((0.8, 1.5), "0.8-1.5 if law depends only on relative motion"),
        "004": (None, "rest control: never C>0.010 through t 3.0"),
        "005": ((1.0, 1.2), "replicate of r2/002: 1.0-1.2 (falsified outside 0.8-1.5)")}
for rid in ["001", "002", "003", "004", "005"]:
    req = json.load(open(os.path.join(root, f"requests/2026-12-27/r2/lab-c/{rid}.json")))
    res = json.load(open(os.path.join(root, f"results/2026-12-27/r2/lab-c/{rid}.json")))
    st = req["setup"]
    pred = sim(st["particles"], st["duration"], st["sample_dt"])
    rows = curve(res["samples"], pred)
    first = next((t for t, e, _ in rows if e > 0.010 and t > 0), None)
    minsep = min(d for _, _, d in rows)
    win, note = BARS[rid]
    if win is None:
        verdict = "no crossing" if first is None else f"crossing at {first}"
    else:
        lo, hi = win
        if first is None: verdict = f"never above 0.010 (window {lo}-{hi})"
        elif lo <= first <= hi: verdict = f"in window {lo}-{hi}"
        else: verdict = f"outside window {lo}-{hi}"
    print(f"== {rid} species={[p['species'] for p in st['particles']]} vel={[p['vel'] for p in st['particles']]} "
          f"sep0={math.dist(st['particles'][0]['pos'], st['particles'][1]['pos']):.2f} minsep={minsep:.2f} T={st['duration']}")
    print(f"   bar: {note}")
    print(f"   first C>0.010 at t={first} -> {verdict}")
    for tm in (0.5, 1.0, 1.5, 2.0, 2.5, 3.0):
        e = [x for t, x, _ in rows if t <= tm + 1e-9]
        if e: print(f"   t<={tm}: C {e[-1]:.4f}")
