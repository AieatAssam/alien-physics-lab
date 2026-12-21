# lab-b round 3 (2026-12-21): build experiment requests and check each design with the paper's predict() first.
# Writes out/requests/2026-12-21/r3/lab-b/NNN.json. Usage: python3 -I make_requests_2026-12-21.py <repo_root>
import sys, os, json, math, importlib.util
root = sys.argv[1]
def load(pid):
    spec = importlib.util.spec_from_file_location("m_" + pid.replace("-", "_"), os.path.join(root, "papers", pid, "model.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
m52, m51 = load("P-0052"), load("P-0051")
def minsep(mod, parts, T, dt):
    out = mod.predict({"particles": parts, "duration": T, "sample_dt": dt})
    n = len(parts)
    return min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"]) for s in out for i in range(n) for j in range(i+1, n))
def P(sp, pos, vel): return {"species": sp, "pos": [round(pos[0], 6), round(pos[1], 6)], "vel": [round(vel[0], 6), round(vel[1], 6)]}

reqs = []
# --- research account ---
reqs.append(("research", "C-C radial fall from rest, sep 5.0, T3: tests the C-C attraction magnitude at r 5 to 2.9 without orbit or tangential speed. Pre-registered in lab-b notebook section 8: RMSE/L over T3 <= 0.01 holds; >= 0.03 wrong; between is marginal.",
    [P("C", [2.5, 5.0], [0, 0]), P("C", [7.5, 5.0], [0, 0])], 3.0, 0.01, ["tracker"], None))
reqs.append(("research", "C-C radial fall from rest, sep 8.0, T3: same test at the outer end of the P-0052 domain (K node 8.0 = 13.43, the weakest C-C force in the band).",
    [P("C", [1.0, 5.0], [0, 0]), P("C", [9.0, 5.0], [0, 0])], 3.0, 0.01, ["tracker"], None))
# mixed trio: equilateral side 8, slow spin, checked by P-0052 predict()
s = 8.0; R = s / math.sqrt(3); w = 0.05
pos = [[5 + R*math.cos(a), 5 + R*math.sin(a)] for a in [math.pi/2, math.pi/2 + 2*math.pi/3, math.pi/2 + 4*math.pi/3]]
vel = [[-w*(p[1]-5), w*(p[0]-5)] for p in pos]
trio = [P(sp, pos[i], vel[i]) for i, sp in enumerate("ABC")]
print("trio side8 w0.05 predicted minsep (P-0052, T30):", round(minsep(m52, trio, 30.0, 0.05), 2))
reqs.append(("research", "Mixed A-B-C equilateral trio, side 8, slow rigid spin (speed 0.23), T30. P-0052 predicts approach to contact (min sep 0.01); tests whether a mixed trio stays bound-free or closes, and when, at T30. Lab-b measured the same family to T10 only.",
    trio, 30.0, 0.05, ["tracker"], None))
# --- review account: P-0052 (clean N=4, moving, separations 5 to 9) ---
ACBC = [("A", (3.025, 2.025), (0.7375*0.0 - 0.08*(2.025-5), 0.08*(3.025-5))),]
def square(cx, cy, sd):
    base = [(-sd/2, -sd/2), (sd/2, -sd/2), (sd/2, sd/2), (-sd/2, sd/2)]
    return [[cx + bx, cy + by] for bx, by in base]
for name, pat, side, spin, rid in [("ACBC", "ACBC", 5.95, 0.08, "P-0052"), ("BCBC", "BCBC", 5.66, 0.04, "P-0052")]:
    pp = square(5.0, 5.0, side)
    parts = [P(pat[i], pp[i], [-spin*(pp[i][1]-5), spin*(pp[i][0]-5)]) for i in range(4)]
    ms = minsep(m52, parts, 30.0, 0.05)
    print("P-0052 square", name, "side", side, "spin", spin, "predicted minsep", round(ms, 2))
    reqs.append(("review", "Clean N=4 square, mixed species " + name + ", side %.2f, moving (spin %.2f), T30: tests P-0052 c1 (clean runs) at four bodies moving, at the separation edge (init sep 5.0 to 9.0)." % (side, spin),
        parts, 30.0, 0.05, ["tracker"], "P-0052"))
# --- review account: P-0051 (A-C, sep 1.5 to 7, any velocity, T30) ---
reqs.append(("review", "A-C pair, initial sep 1.5, tangential antiparallel speed 1.5, T30: moving edge of P-0051 domain at the closest allowed separation.",
    [P("A", (5.0, 5.0), (0.0, 1.5)), P("C", (6.5, 5.0), (0.0, -1.5))], 30.0, 0.05, ["tracker"], "P-0051"))
reqs.append(("review", "A-C pair, initial sep 1.5, head-on speed 2.0 each, T30: P-0051 says speeds above 1.5 are untested. Predicted min sep 0.88 during the run.",
    [P("A", (4.25, 5.0), (2.0, 0.0)), P("C", (5.75, 5.0), (-2.0, 0.0))], 30.0, 0.05, ["tracker"], "P-0051"))
reqs.append(("review", "A-C pair, initial sep 7.0, A at speed 3.0 toward C at rest, T30: fastest in-domain A-C run at the far edge of P-0051 (speed 3.0 untested).",
    [P("A", (1.5, 5.0), (3.0, 0.0)), P("C", (8.5, 5.0), (0.0, 0.0))], 30.0, 0.05, ["tracker"], "P-0051"))

cost = {"research": 0.0, "review": 0.0}
outdir = os.path.join(root, "out", "requests", "2026-12-21", "r3", "lab-b")
os.makedirs(outdir, exist_ok=True)
for k, (acct, purpose, parts, T, dt, instr, cites) in enumerate(reqs, start=1):
    rid = "2026-12-21/r3/lab-b/%03d" % k
    d = {"request_id": rid, "lab": "lab-b", "account": acct, "purpose": purpose,
         "setup": {"particles": parts, "duration": T, "sample_dt": dt}, "instruments": instr}
    if cites: d["cites_paper"] = cites
    assert len(purpose) <= 500
    c = 1 + 0.02 * len(parts) * T
    cost[acct] += c
    with open(os.path.join(outdir, "%03d.json" % k), "w") as f:
        json.dump(d, f, indent=2)
    print(rid, acct, "N=%d T=%g cost=%.2f" % (len(parts), T, c), cites or "")
print("totals", {k: round(v, 2) for k, v in cost.items()})
