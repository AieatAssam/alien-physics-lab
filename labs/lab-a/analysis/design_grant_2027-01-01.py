"""Grant design, round 3 2027-01-01 (lab-a). 5 particles (trio A,B,C + pair X,Y), sub-1 separations, all moving, T 20.
Writes out/requests/2027-01-01/r3/lab-a/NNN.json (account grant) and out/labs/lab-a/analysis/prereg_grant_2027-01-01.json
(H1 = P-0059 pair-sum law predictions at checkpoints, computed BEFORE results exist)."""
import json, math, os, importlib.util
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT = f"{REPO}/out"
DATE, RND, LAB = "2027-01-01", "r3", "lab-a"
DUR, DT = 20.0, 0.01          # 2000 samples, cost = 1 + 0.02*5*20 = 3.0
TRIO_R = 0.9 / math.sqrt(3)   # equilateral trio, side 0.9

def trio(center, drift, spin):
    out = []
    for sp, th in (("A", 90), ("B", 210), ("C", 330)):
        t = math.radians(th)
        pos = [center[0] + TRIO_R * math.cos(t), center[1] + TRIO_R * math.sin(t)]
        vel = [drift[0] + spin * (-math.sin(t)), drift[1] + spin * math.cos(t)]
        out.append({"species": sp, "pos": [round(v, 6) for v in pos], "vel": [round(v, 6) for v in vel]})
    return out

GEOM = {
    # G1: trio left-top spinning ccw, pair on the right closing along x
    "G1": {"trio": trio((2.5, 6.0), (0.15, 0.0), 0.25),
           "pair": [((7.0, 3.0), (0.3, 0.0)), ((7.7, 3.0), (-0.3, 0.0))]},
    # G2: trio right-bottom spinning cw, pair at top-left closing along y
    "G2": {"trio": trio((6.5, 2.5), (-0.1, 0.15), -0.25),
           "pair": [((2.0, 7.3), (0.0, 0.3)), ((2.0, 8.0), (0.0, -0.3))]},
    # G3: pair at the force-floor edge, separation 0.5 (tests max(r, 0.5)), trio centred, slow spin
    "G3": {"trio": trio((5.0, 5.0), (0.0, 0.0), 0.15),
           "pair": [((7.6, 6.5), (-0.25, 0.0)), ((8.1, 6.5), (0.25, 0.0))]},
}
COMBOS = ["AA", "BB", "CC", "AB", "AC", "BC"]

def build(geom, combo):
    g = GEOM[geom]
    parts = list(g["trio"])
    for (sp, (p, v)) in zip(combo, g["pair"]):
        parts.append({"species": sp, "pos": list(p), "vel": list(v)})
    return {"particles": parts, "duration": DUR, "sample_dt": DT}

def check(setup):
    P = setup["particles"]
    for p in P:
        assert all(0.3 <= c <= 9.7 for c in p["pos"]), p
    d = [math.dist(P[i]["pos"], P[j]["pos"]) for i in range(len(P)) for j in range(i + 1, len(P))]
    return min(d), max(d)

spec = importlib.util.spec_from_file_location("h1", f"{REPO}/papers/P-0059/model.py")
h1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(h1)

runs, prereg = [], []
n = 0
for geom in ("G1", "G2", "G3"):
    for combo in COMBOS:
        setup = build(geom, combo)
        dmin, dmax = check(setup)
        for rep in (1, 2):
            n += 1
            rid = f"{DATE}/{RND}/{LAB}/{n:03d}"
            purpose = (f"Grant main event: 5 moving particles (trio A,B,C at side 0.9 spinning, pair {combo} at 0.7 closing), "
                       f"sub-1 separations, T 20, geometry {geom}, repeat {rep} of 2. Measurement only; H1 predictions "
                       f"(P-0059 pair-sum law) are pre-registered in analysis/prereg_grant_2027-01-01.json.")
            req = {"request_id": rid, "lab": LAB, "account": "grant", "purpose": purpose,
                   "setup": setup, "instruments": ["tracker"]}
            runs.append((n, req))
            # H1 prediction at checkpoints, before results exist
            pred = {round(s["t"], 9): s["particles"] for s in h1.predict(setup)}
            cps = [0.5, 1.0, 2.0, 5.0, 10.0, 20.0]
            prereg.append({"request_id": rid, "geometry": geom, "pair_species": combo, "repeat": rep,
                           "min_init_sep": round(dmin, 4), "max_init_sep": round(dmax, 4),
                           "h1_positions": {str(c): [p["pos"] for p in pred[round(c, 9)]] for c in cps}})

dst = f"{OUT}/requests/{DATE}/{RND}/{LAB}"
os.makedirs(dst, exist_ok=True)
for k, req in runs:
    with open(f"{dst}/{k:03d}.json", "w") as f:
        json.dump(req, f, indent=1)
os.makedirs(f"{OUT}/labs/{LAB}/analysis", exist_ok=True)
with open(f"{OUT}/labs/{LAB}/analysis/prereg_grant_2027-01-01.json", "w") as f:
    json.dump({"h1_predictor": "papers/P-0059/model.py (pair-sum law, R_FLOOR 0.5)", "runs": prereg}, f)
print("runs", len(runs), "cost each", 1 + 0.02 * 5 * DUR, "total", len(runs) * (1 + 0.02 * 5 * DUR))
print("init sep by geometry:", sorted({(r["geometry"], r["min_init_sep"]) for r in prereg}))
