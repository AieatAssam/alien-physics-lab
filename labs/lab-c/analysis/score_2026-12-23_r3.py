"""Score 2026-12-23/r3 001-003 against U (unscaled), L (linear scale), C (linear clamped at 1).
Usage: python3 -I score_2026-12-23_r3.py <repo_root>. Reads the integrator from labs/lab-c/analysis (read-only)."""
import importlib.util, json, math, os, sys
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("nb", os.path.join(root, "labs/lab-c/analysis/nbody_pairlaw_stdlib.py"))
src = open(os.path.join(root, "labs/lab-c/analysis/nbody_pairlaw_stdlib.py")).read().replace("\nmain()\n", "\n")
ns = {}; exec(compile(src, "nb", "exec"), ns)
K0 = ns["K"]
VAR = {"U": lambda r: K0(r), "L": lambda r: (0.39 + 0.30 * r) * K0(r), "C": lambda r: min(1.0, 0.39 + 0.30 * r) * K0(r)}
def sim(parts, dur, dt, v, h=0.001):
    ns["K"] = VAR[v]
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
for rid in ["001", "002", "003"]:
    req = json.load(open(os.path.join(root, f"requests/2026-12-23/r3/lab-c/{rid}.json")))
    res = json.load(open(os.path.join(root, f"results/2026-12-23/r3/lab-c/{rid}.json")))
    st = req["setup"]; S = res["samples"]
    preds = {v: sim(st["particles"], st["duration"], st["sample_dt"], v) for v in VAR}
    print(f"== {rid} N={len(st['particles'])} T={st['duration']} dt={st['sample_dt']} events={len(res['events'])}")
    for tm in (0.5, 1.0, 1.5, 2.0):
        if tm > st["duration"] + 1e-9: continue
        print(f"  t<={tm}: " + "  ".join(f"{v} {rmse(S, preds[v], tm):.4f}" for v in VAR))
    d = [p for p in res["samples"][0]["particles"]]
    print("  min pair sep observed:", round(min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"])
          for s in S for i in range(len(S[0]["particles"])) for j in range(i+1, len(S[0]["particles"]))), 3))
