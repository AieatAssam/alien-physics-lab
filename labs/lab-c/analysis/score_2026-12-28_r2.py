"""Score 2026-12-28/r2 lab-c runs (001-004) against the pre-registered H-contact / H-close bars.
Law C: bounded scale s(r)=min(1,0.39+0.30r) x P-0036 K table; integrator read (read only) from labs/lab-c/analysis/nbody_pairlaw_stdlib.py.
Metric: cumulative RMSE/L (L=10) vs measured tracker positions; first time > 0.010.
Usage: python3 -I score_2026-12-28_r2.py <repo_root>"""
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
        ps = s["particles"]
        for p in ps:
            q = pred[k][p["id"]]; se += (p["pos"][0]-q[0])**2 + (p["pos"][1]-q[1])**2; n += 1
        mind = min((math.dist(ps[a]["pos"], ps[b]["pos"]) for a in range(len(ps)) for b in range(a+1, len(ps))), default=float("nan"))
        rows.append((s["t"], math.sqrt(se / (2 * n)) / L, mind))
    return rows

for rid in ["001", "002", "003", "004"]:
    req = json.load(open(os.path.join(root, f"requests/2026-12-28/r2/lab-c/{rid}.json")))
    res = json.load(open(os.path.join(root, f"results/2026-12-28/r2/lab-c/{rid}.json")))
    st = req["setup"]
    pred = sim(st["particles"], st["duration"], st["sample_dt"])
    rows = curve(res["samples"], pred)
    first = next((t for t, e, _ in rows if e > 0.010 and t > 0), None)
    minsep = min(d for _, _, d in rows)
    sep0 = min(math.dist(st["particles"][a]["pos"], st["particles"][b]["pos"]) for a in range(len(st["particles"])) for b in range(a+1, len(st["particles"])))
    print(f"== {rid} species={[p['species'] for p in st['particles']]} vel={[p['vel'] for p in st['particles']]} "
          f"sep0={sep0:.2f} minsep={minsep:.2f} T={st['duration']} cost={res.get('cost')} events={len(res.get('events', []))}")
    print(f"   first C>0.010 at t={first}")
    for tm in (0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.5):
        e = [x for t, x, _ in rows if t <= tm + 1e-9]
        if e: print(f"   t<={tm}: C {e[-1]:.4f}")
    # model first contact (pair min model separation) for the record
    mp = []
    for k, q in enumerate(pred):
        mp.append((math.dist(q[0], q[1]) if len(q) > 1 else float('nan'), k * st["sample_dt"]))
    mc = next((t for d, t in mp if d < 0.1), None)
    print(f"   model first sep<0.1 at t={mc}")
