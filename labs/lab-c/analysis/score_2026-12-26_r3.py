"""Score 2026-12-26/r3 runs.
Review runs (001-007): RMSE/L of each cited paper's own predict() (model.py loaded from papers/), against measured positions.
Research runs (008-010): law C (bounded scale x P-0036 K table, from labs/lab-c/analysis/nbody_pairlaw_stdlib.py),
first time the C error exceeds 0.010, against the pre-registered windows.
Usage: python3 -I score_2026-12-26_r3.py <repo_root>"""
import importlib.util, json, math, os, sys
root = sys.argv[1]
L = 10.0

def load_paper(pid):
    spec = importlib.util.spec_from_file_location(pid.replace("-", "_"), os.path.join(root, "papers", pid, "model.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.predict

def rmse_curve(samples, pred_samples):
    """Return list of (t, cumulative-RMSE/L up to and including t) using matched times."""
    pm = {round(s["t"], 6): s for s in pred_samples}
    se = 0.0; n = 0; out = []
    for s in samples:
        q = pm.get(round(s["t"], 6))
        if q is None: continue
        for p in s["particles"]:
            qq = next(x for x in q["particles"] if x["id"] == p["id"])
            se += (p["pos"][0] - qq["pos"][0]) ** 2 + (p["pos"][1] - qq["pos"][1]) ** 2; n += 1
        out.append((s["t"], math.sqrt(se / (2 * n)) / L if n else float("nan")))
    return out

def full_rmse(samples, pred_samples, tmax=None):
    c = rmse_curve(samples, pred_samples)
    if tmax is None: return c[-1][1]
    v = [e for t, e in c if t <= tmax + 1e-9]
    return v[-1]

def in_domain(setup, species, nmax, lo, hi):
    P = setup["particles"]
    if any(p["species"] not in species for p in P): return False, "species"
    if len(P) > nmax: return False, "count"
    for i in range(len(P)):
        for j in range(i + 1, len(P)):
            d = math.dist(P[i]["pos"], P[j]["pos"])
            if not (lo - 1e-9 <= d <= hi + 1e-9): return False, f"pair {d:.3f}"
    return True, "ok"

PAPERS = {
    "P-0054": dict(species=["B", "C"], nmax=1, lo=0.0, hi=14.15, bound=0.008, runs=["001", "002", "003", "004"]),
    "P-0055": dict(species=["A", "B", "C"], nmax=4, lo=3.5, hi=9.0, bound=0.12, bound2=0.4, runs=["005", "006", "007"]),
    "P-0056": dict(species=["A", "B", "C"], nmax=1, lo=0.0, hi=14.15, bound=0.008, runs=["001", "002", "003", "004"]),
}

for pid, spec in PAPERS.items():
    predict = load_paper(pid)
    print(f"##### {pid} predicted_error {spec['bound']}  (3x = {3*spec['bound']:.4f})")
    for rid in spec["runs"]:
        req = json.load(open(os.path.join(root, f"requests/2026-12-26/r3/lab-c/{rid}.json")))
        res = json.load(open(os.path.join(root, f"results/2026-12-26/r3/lab-c/{rid}.json")))
        st = req["setup"]
        ok, why = in_domain(st, spec["species"], spec["nmax"], spec["lo"], spec["hi"])
        try:
            pred = predict(st)
            refused = None
        except ValueError as e:
            pred = None; refused = str(e)
        if pred is None:
            print(f"  {rid}: in_domain={ok} REFUSED: {refused}")
            continue
        c = rmse_curve(res["samples"], pred)
        full = c[-1][1]
        first_over = next((t for t, e in c if e > 3 * spec["bound"]), None)
        cwin = [t for t, e in c]
        print(f"  {rid}: in_domain={ok}({why}) N={len(st['particles'])} T={st['duration']} "
              f"full RMSE/L={full:.4f} ratio_to_3x={full/(3*spec['bound']):.2f} "
              f"first t over 3x={first_over}  n_samples={len(c)} events={len(res.get('events', []))}")
        if "bound2" in spec:
            print(f"        c2 bar 3x{spec['bound2']}={3*spec['bound2']:.3f}: full {full:.4f} -> {'within' if full<=3*spec['bound2'] else 'above'}")

# Research runs: law C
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

WINDOWS = {"008": (1.6, 2.8), "009": (0.3, 0.9), "010": (0.5, 1.3)}
for rid in ["008", "009", "010"]:
    req = json.load(open(os.path.join(root, f"requests/2026-12-26/r3/lab-c/{rid}.json")))
    res = json.load(open(os.path.join(root, f"results/2026-12-26/r3/lab-c/{rid}.json")))
    st = req["setup"]; S = res["samples"]
    pred = sim(st["particles"], st["duration"], st["sample_dt"])
    se = 0.0; n = 0; first = None; rows = []
    for k, s in enumerate(S):
        for p in s["particles"]:
            q = pred[k][p["id"]]; se += (p["pos"][0]-q[0])**2 + (p["pos"][1]-q[1])**2; n += 1
        e = math.sqrt(se / (2 * n)) / 10.0
        if first is None and e > 0.010 and s["t"] > 0: first = s["t"]
        rows.append((s["t"], e))
    lo, hi = WINDOWS[rid]
    verdict = "in window -> supported" if first is not None and lo <= first <= hi else "outside window -> FALSIFIED"
    print(f"== {rid} N={len(st['particles'])} T={st['duration']} cost={res['cost']} first C>0.010 at t={first} window [{lo},{hi}] : {verdict}")
    for tm in (0.5, 1.0, 1.5, 2.0, 2.5, 2.8, 3.0):
        if tm > st["duration"] + 1e-9: continue
        e = [x for t, x in rows if t <= tm + 1e-9][-1]
        print(f"   t<={tm}: C {e:.4f}")
