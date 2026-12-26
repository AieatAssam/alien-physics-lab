"""Score 2026-12-26/r2 research 001 and 002 against the pre-registered bars in NOTEBOOK.md.
Law C = bounded pair law (scale min(1, 0.39+0.30r) times P-0036 K table). RMSE/L with L = 10.
Usage: python3 -I score_2026-12-26_r2.py <repo_root>"""
import json, math, os, sys
root = sys.argv[1]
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
def rmse(samples, pred, tmax):
    se = 0.0; n = 0
    for k, s in enumerate(samples):
        if s["t"] > tmax + 1e-9: break
        for p in s["particles"]:
            q = pred[k][p["id"]]; se += (p["pos"][0]-q[0])**2 + (p["pos"][1]-q[1])**2; n += 1
    return math.sqrt(se / (2 * n)) / 10.0 if n else float("nan")
for rid in ["001", "002"]:
    req = json.load(open(os.path.join(root, f"requests/2026-12-26/r2/lab-c/{rid}.json")))
    res = json.load(open(os.path.join(root, f"results/2026-12-26/r2/lab-c/{rid}.json")))
    st = req["setup"]; S = res["samples"]
    pred = sim(st["particles"], st["duration"], st["sample_dt"])
    n = len(st["particles"])
    mins = min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"]) for s in S for i in range(n) for j in range(i+1, n))
    print(f"== {rid} N={n} T={st['duration']} dt={st['sample_dt']} events={len(res.get('events', []))} min_sep_obs={mins:.3f} cost={res['cost']}")
    for tm in (0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.2, 1.5):
        if tm > st["duration"] + 1e-9: continue
        print(f"  t<={tm:>4}: C {rmse(S, pred, tm):.4f}")
