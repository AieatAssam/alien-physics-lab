# Builds lab-c 2026-12-15 r3 request files and pre-registration (predictions computed before filing).
import sys, importlib.util, math, json, os
import numpy as np
root = sys.argv[1]
scorer = root + "/labs/lab-c/analysis/score_2026-12-11_r3.py"
spec = importlib.util.spec_from_file_location("sc", scorer)
sc = importlib.util.module_from_spec(spec); sys.argv = [scorer, root]; spec.loader.exec_module(sc)
K0 = sc.K
def s_exp(r): return max(0.1, min(1.0, 1 - 0.28 * math.exp(-(r - 1))))
FORMS = {"F_exp": s_exp, "F_one": lambda r: 1.0}
def pred(setup, times, s_fun):
    sc.K = lambda r: s_fun(r) * K0(r)
    try: return sc.predict_path(setup, times)
    finally: sc.K = K0
def P(sp, x, y, vx=0.0, vy=0.0): return {"species": sp, "pos": [x, y], "vel": [vx, vy]}
pair = lambda s1, s2: [P(s1, 3.75, 5.0), P(s2, 6.25, 5.0)]
designs = [
 ("001", "A-A pair at rest, r 2.5, T 6, dt 0.005. Attractive same-species pair: first-contact time and post-contact separation (H-contact).", pair("A","A"), 6.0, 0.005),
 ("002", "C-C pair at rest, r 2.5, T 6, dt 0.005. Attractive same-species pair, second species control for 001 (H-contact).", pair("C","C"), 6.0, 0.005),
 ("003", "A-B pair at rest, r 2.5, T 6, dt 0.005. Attractive mixed pair: tests whether the attractive law holds at r 2.5 with B present (H-contact, H-sr-scale on attractive pairs).", pair("A","B"), 6.0, 0.005),
 ("004", "B-B pair at rest, r 2.5, T 6, dt 0.005. Attractive same-species pair with B; species coverage for H-contact.", pair("B","B"), 6.0, 0.005),
 ("005", "Eight mixed particles on a 3x3 grid minus one (spacing 2.5), speeds 0.1, T 10, dt 0.01. Crowd of exam size at moderate spacing; pre-contact and post-contact crowd test (H-crowd).",
   [P("A",2,2,0.1,0),P("B",4.5,2,-0.1,0),P("C",7,2,0,0.1),P("A",2,4.5,0,-0.1),P("B",4.5,4.5,0.1,0.1),P("C",7,4.5,-0.1,-0.1),P("A",2,7,0.1,-0.1),P("B",4.5,7,-0.1,0.1)], 10.0, 0.01),
 ("006", "Eight mixed particles in two rows of four at spacing 1.2, rows moving 0.3 toward each other, T 30, dt 0.015. Exam-like tight crowd; pre-registered falsifier on t<=1 only (contact-limited full run).",
   [P("A",4.0,4.5,0,0.3),P("B",5.2,4.5,0,0.3),P("C",6.4,4.5,0,0.3),P("A",7.6,4.5,0,0.3),P("B",4.0,5.7,0,-0.3),P("C",5.2,5.7,0,-0.3),P("A",6.4,5.7,0,-0.3),P("B",7.6,5.7,0,-0.3)], 30.0, 0.015),
 ("007", "Three mixed particles A, B, C at spacing 3.0, speeds 0.3, T 30, dt 0.015. Three-particle law (crowd-v2-3 test) with contact expected for the A-B pair.",
   [P("A",2.5,2.5,0.3,0),P("B",5.5,2.5,0,0.3),P("C",2.5,5.5,0,-0.3)], 30.0, 0.015),
 ("008", "Eight mixed particles on a 3x3 grid minus one (spacing 3.0), speeds 0.2, T 30, dt 0.015. Exam-size crowd at spacing 3 for the full run.",
   [P("A",2,2,0.2,0),P("B",5,2,-0.2,0),P("C",8,2,0,0.2),P("A",2,5,0,-0.2),P("B",5,5,0.2,0.2),P("C",8,5,-0.2,-0.2),P("A",2,8,0.2,-0.2),P("B",5,8,-0.2,0.2)], 30.0, 0.015),
 ("009", "Five mixed particles A, B, C, A, C at spacings 2.2 to 6, speeds 0.2, T 20, dt 0.01. Five-particle mixed crowd.",
   [P("A",2,2,0.2,0),P("B",6,2,-0.2,0),P("C",4,6,0,-0.2),P("A",8,7,-0.2,0),P("C",2,7,0.2,0)], 20.0, 0.01),
 ("010", "Five mixed particles at rest in a plus shape (A, B, C, A, C), spacing 2.0, T 30, dt 0.015. Long rest crowd, five particles, all species present.",
   [P("C",5,5),P("A",5,3),P("B",3,5),P("A",7,5),P("C",5,7)], 30.0, 0.015),
 ("011", "Four mixed particles A, B, A, C, spacing about 4, speeds 0.2, T 30, dt 0.015. Four-particle mixed crowd at moderate spacing, long run; spends the remaining round budget.",
   [P("A",2,3,0.2,0),P("B",6,3,-0.2,0),P("C",4,7,0,-0.2),P("A",8,7,-0.1,-0.1)], 30.0, 0.015),
]
req_dir = root + "/out/requests/2026-12-15/r3/lab-c"
os.makedirs(req_dir, exist_ok=True)
total = 0.0
prereg = {}
for rid, purpose, parts, T, dt in designs:
    setup = {"particles": parts, "duration": T, "sample_dt": dt}
    n = len(parts)
    cost = 1 + 0.02 * n * T
    total += cost
    samples = int(round(T / dt))
    assert samples <= 2000, rid
    for p in parts:
        assert 0 <= p["pos"][0] <= 10 and 0 <= p["pos"][1] <= 10, rid
    times = [round(k * dt, 6) for k in range(1, samples + 1)]
    entry = {"n": n, "T": T, "dt": dt, "cost": round(cost, 3), "pred": {}}
    for f, sf in FORMS.items():
        Pp = pred(setup, times, sf)
        firsts = []
        for i in range(n):
            for j in range(i + 1, n):
                d = np.linalg.norm(Pp[:, i] - Pp[:, j], axis=1)
                idx = np.where(d < 0.5)[0]
                firsts.append([i, j, round(times[idx[0]], 3) if len(idx) else None])
        entry["pred"][f] = firsts
    prereg[rid] = entry
    req = {"request_id": f"2026-12-15/r3/lab-c/{rid}", "lab": "lab-c", "account": "research",
           "purpose": purpose, "setup": setup, "instruments": ["tracker"]}
    json.dump(req, open(os.path.join(req_dir, rid + ".json"), "w"), indent=2)
json.dump(prereg, open(root + "/out/labs/lab-c/analysis/prereg_2026-12-15_r3.json", "w"), indent=1)
print("total cost", round(total, 3))
for rid, e in prereg.items():
    print(rid, e["cost"], {f: [x for x in v if x[2] is not None] for f, v in e["pred"].items()})
