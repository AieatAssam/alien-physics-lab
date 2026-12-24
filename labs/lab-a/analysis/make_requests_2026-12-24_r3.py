"""Lab-a (Plumbline), 2026-12-24 round 3: writes research requests 001-016 (rest pairs, same-species
and A-B, separation 0.5 and 0.8, T 1, tracker) and the frozen-law predictions made before filing.
Frozen law = labs/lab-a/analysis/design_2026-12-23_r3.py. Run: python3 -I make_requests_2026-12-24_r3.py"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("law", os.path.join(ROOT, "labs/lab-a/analysis/design_2026-12-23_r3.py"))
law = importlib.util.module_from_spec(spec); spec.loader.exec_module(law)
OUT = os.path.join(ROOT, "out/requests/2026-12-24/r3/lab-a")
os.makedirs(OUT, exist_ok=True)
designs = []
for pair in [("A", "A"), ("B", "B"), ("C", "C"), ("A", "B")]:
    for r in (0.5, 0.8):
        designs.append((f"{pair[0]}{pair[1]}_rest_{str(r).replace('.', 'p')}", pair, r))
designs += [(f"{a}{c}_rest_0p6", (a, c), 0.6) for a, c in [("A", "C"), ("B", "C")]]  # repulsive, H1 vs H2
accel_h1 = law.accel
def accel_h2(pos, sp):
    n = len(pos); a = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j: continue
            dx = pos[j][0] - pos[i][0]; dy = pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy); rr = max(r, 0.5)
            qq = law.Q[sp[i]] * law.Q[sp[j]]
            scale = 0.6 if (qq < 0 and rr < 5) else 1.0
            f = scale * qq * law.K(rr) / rr ** law.P
            a[i][0] += f * dx / r / law.M[sp[i]]; a[i][1] += f * dy / r / law.M[sp[i]]
    return a
preds = {}; n = 0
for name, (s1, s2), r in designs:
    setup = {"particles": [
        {"species": s1, "pos": [4.0, 5.0], "vel": [0.0, 0.0]},
        {"species": s2, "pos": [round(4.0 + r, 6), 5.0], "vel": [0.0, 0.0]}],
        "duration": 1.0, "sample_dt": 0.01}
    tr = law.run(setup); ts = sorted(tr)
    seps = [(math.dist(tr[t][0], tr[t][1]), t) for t in ts]
    mn = min(seps)
    preds[name] = {"H1_frozen_law": {"min_sep": round(mn[0], 4), "t_min": round(mn[1], 2), "sep_end": round(seps[-1][0], 4)}}
    # H2: repulsive pairs (q_i q_j < 0) use 0.6 x K below r=5; attractive pairs unchanged.
    law.accel = accel_h2; tr2 = law.run(setup); law.accel = accel_h1
    seps2 = [(math.dist(tr2[t][0], tr2[t][1]), t) for t in sorted(tr2)]
    mn2 = min(seps2)
    preds[name]["H2_repulsive_x0.6"] = {"min_sep": round(mn2[0], 4), "t_min": round(mn2[1], 2), "sep_end": round(seps2[-1][0], 4)}
    for rep in (1, 2):
        n += 1
        rid = f"2026-12-24/r3/lab-a/{n:03d}"
        req = {"request_id": rid, "lab": "lab-a", "account": "research",
               "purpose": (f"Rest pair {name} (sep {r}, T 1), repeat {rep} of 2. Same-species and A-B short-range "
                           "test of the frozen law (sub-5 K extrapolation). Pre-registered law predictions in "
                           "make_requests_2026-12-24_r3.py. Bars: RMSE/L hold <= 0.012, fail > 0.03."),
               "setup": setup, "instruments": ["tracker"]}
        with open(os.path.join(OUT, f"{n:03d}.json"), "w") as f: json.dump(req, f, indent=2)
        preds.setdefault("_ids", {})[f"{n:03d}"] = name
preds.pop("_ids", None)
print(json.dumps(preds, indent=1))
json.dump(preds, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "predictions_2026-12-24_r3.json"), "w"), indent=1)
