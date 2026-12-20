"""Lab-c scorer, round 3. Usage: python3 -I score_r2_2026-12-20.py <repo_root>
Per-pair observed vs predicted separation for r2 001; A-B replicate tally; 8-crowd replay test (r2 004 vs 2026-12-19 r3 004)."""
import json, math, sys, importlib.util
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("nb", f"{root}/labs/lab-c/analysis/nbody_pairlaw_stdlib.py")
src = open(f"{root}/labs/lab-c/analysis/nbody_pairlaw_stdlib.py").read().replace("\nmain()", "")
ns = {}; exec(compile(src, "nb", "exec"), ns)
simulate, L = ns["simulate"], ns["L"]
def load(p): return json.load(open(f"{root}/{p}"))
def obs_at(res, t):
    best = min(res["samples"], key=lambda s: abs(s["t"] - t)); return best
# 1. r2 001: per-pair separation, observed vs predicted, and per-particle error
req = load("requests/2026-12-20/r2/lab-c/001.json"); res = load("results/2026-12-20/r2/lab-c/001.json")
st = req["setup"]; pred = simulate(st["particles"], st["duration"], st["sample_dt"])
print("r2 001 (A B C A), per-sample error and pair seps")
for k, s in enumerate(res["samples"]):
    if k % 100 != 0 and k != len(res["samples"]) - 1: continue
    ps = s["particles"]
    e = [math.hypot(p["pos"][0] - pred[k][p["id"]][0], p["pos"][1] - pred[k][p["id"]][1]) for p in ps]
    seps = []
    for a in range(4):
        for b in range(a + 1, 4):
            seps.append(f"{a}{b}:{math.dist(ps[a]['pos'], ps[b]['pos']):.2f}/{math.dist(pred[k][a], pred[k][b]):.2f}")
    print(f" t={s['t']:5.2f} per-particle err {' '.join(f'{x:.3f}' for x in e)}  sep obs/pred {' '.join(seps)}")
# 2. A-B encounter replicates: bound (sep<0.6 at T) vs escape (sep>5) and min sep
def pair_sep_series(res):
    return [(s["t"], math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"])) for s in res["samples"]]
print("\nA-B replicates: separation at selected times, first contact, outcome")
for p in ["results/2026-12-20/r2/lab-c/002.json", "results/2026-12-20/r2/lab-c/003.json", "results/2026-12-19/r3/lab-c/001.json", "results/2026-12-19/r3/lab-c/002.json", "results/2026-12-19/r2/lab-c/001.json", "results/2026-12-18/r2/lab-c/003.json"]:
    try:
        r = load(p)
    except Exception as ex:
        print(p, "missing", ex); continue
    ser = pair_sep_series(r)
    first_contact = next((t for t, d in ser if d < 0.6), None)
    esc = next((t for t, d in ser if d > 5 and first_contact is not None and t > first_contact), None)
    marks = " ".join(f"t{t:g}:{d:.2f}" for t, d in ser if abs(t - round(t)) < 1e-6 or t == ser[-1][0])
    print(f" {p}: first_contact {first_contact}, first sep>5 after contact {esc}\n   {marks}")
# 3. 8-crowd replay: direct observed-vs-observed RMSE/L
a = load("results/2026-12-20/r2/lab-c/004.json"); b = load("results/2026-12-19/r3/lab-c/004.json")
print("\n8-crowd replay (r2 004 vs 2026-12-19 r3 004) observed-vs-observed RMSE/L")
bm = {round(s["t"], 6): s for s in b["samples"]}
def rmse(tmax):
    se = 0.0; n = 0
    for s in a["samples"]:
        if s["t"] > tmax + 1e-9 or round(s["t"], 6) not in bm: continue
        for pa, pb in zip(s["particles"], bm[round(s["t"], 6)]["particles"]):
            se += (pa["pos"][0] - pb["pos"][0]) ** 2 + (pa["pos"][1] - pb["pos"][1]) ** 2; n += 1
    return math.sqrt(se / n) / L if n else None
print(" " + " ".join(f"t<={T}:{rmse(T):.4f}" for T in (1, 2, 5, 10, 20, 30)))
