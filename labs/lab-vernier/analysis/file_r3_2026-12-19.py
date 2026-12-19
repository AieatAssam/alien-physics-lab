"""Write lab-vernier round-3 request files for 2026-12-19 (grant 001, research 002-007).
Each research run is checked against the frozen model: every pair >= 2.0 over its duration, else not written.
Usage: python3 -I file_r3_2026-12-19.py   (writes under out/requests/2026-12-19/r3/lab-vernier/)"""
import importlib.util, json, math, os

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT = os.path.join(REPO, "out/requests/2026-12-19/r3/lab-vernier")
spec = importlib.util.spec_from_file_location("cm", os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)


def part(sp, pos, vel):
    return {"species": sp, "pos": [float(pos[0]), float(pos[1])], "vel": [float(vel[0]), float(vel[1])]}


def min_sep(parts, T, dt):
    setup = {"particles": parts, "duration": T, "sample_dt": dt}
    dmin = 1e9
    for fr in cm.predict(setup):
        ps = fr["particles"]
        dmin = min(dmin, min(math.dist(ps[i]["pos"], ps[j]["pos"]) for i in range(len(ps)) for j in range(i+1, len(ps))))
    return dmin


# grant: identical to grants/2026-12-19/proposals/lab-vernier.json
rows = [0.0]  # placeholder for alignment
grant_sp = "ABCABCAB"
grant_xs = [2.0, 4.2, 6.4, 8.6]
grant_parts = []
for row, (y, v) in enumerate([(4.0, (0.3, 0.0)), (6.2, (-0.3, 0.0))]):
    for k, x in enumerate(grant_xs):
        grant_parts.append(part(grant_sp[row*4+k], (x, y), v))

REQS = [
    ("001", "grant", "Grant main event (proposal 2026-12-19, lab-vernier): 8 mixed particles ABCABCAB on a 2.2 grid, rows "
     "moving +0.3x (top) and -0.3x (bottom), T 20. Pre-reg: first model miss (RMSE/L>0.02) within 0.3 of the first sub-1 approach "
     "(model t~0.8), not before it.", grant_parts, 20.0, 0.01),
    ("002", "research", "Moving mixed three-body, pre-contact: A(1.5,4) v+0.2x, C(5.5,4) rest, B(9,4) v-0.2x, T 3. Model keeps all "
     "pairs >= 3.2. Pre-reg bar RMSE/L<=0.02 over the run; a miss inside the window refutes moving three-body at sep ~4.",
     [part("A", (1.5, 4.0), (0.2, 0.0)), part("C", (5.5, 4.0), (0.0, 0.0)), part("B", (9.0, 4.0), (-0.2, 0.0))], 3.0, 0.01),
    ("003", "research", "Same setup as 002 at T 6: long-duration version of the moving mixed three-body pre-contact check. Pre-reg "
     "bar RMSE/L<=0.02 over the run, valid while every pair stays >= 2.0 in the model.",
     [part("A", (1.5, 4.0), (0.2, 0.0)), part("C", (5.5, 4.0), (0.0, 0.0)), part("B", (9.0, 4.0), (-0.2, 0.0))], 6.0, 0.01),
    ("004", "research", "Moving mixed triangle with rotation: A(3,3) v(0,+0.25), B(7,3) v(0,-0.25), C(5,6.46) at rest, T 1.5. "
     "Model keeps all pairs >= 3.4. Pre-reg bar RMSE/L<=0.02.",
     [part("A", (3.0, 3.0), (0.0, 0.25)), part("B", (7.0, 3.0), (0.0, -0.25)), part("C", (5.0, 6.46), (0.0, 0.0))], 1.5, 0.01),
    ("005", "research", "C-C same species at sep 5.0, both at rest, T 3. Tests whether the same-species domain reaches sep 5 "
     "(C-C sep 3 failed late, sep 4.5 early departure). Pre-reg bar RMSE/L<=0.02 over the run.",
     [part("C", (3.0, 3.0), (0.0, 0.0)), part("C", (8.0, 3.0), (0.0, 0.0))], 3.0, 0.01),
    ("006", "research", "B-B same species at sep 5.0, moving toward each other at 0.15, T 3. Tests a moving same-species pair at "
     "sep 5. Pre-reg bar RMSE/L<=0.02 over the run.",
     [part("B", (3.0, 3.0), (0.15, 0.0)), part("B", (8.0, 3.0), (-0.15, 0.0))], 3.0, 0.01),
    ("007", "research", "A-A same species at sep 5.0, both at rest, window cut at T 2.5 (model first pair below 2.0 at ~2.65). "
     "Pre-reg bar RMSE/L<=0.02 over the run.",
     [part("A", (3.0, 3.0), (0.0, 0.0)), part("A", (8.0, 3.0), (0.0, 0.0))], 2.5, 0.01),
]

os.makedirs(OUT, exist_ok=True)
total = 0.0
for nnn, acct, purpose, parts, T, dt in REQS:
    k = 0.02
    cost = 1 + k * len(parts) * T
    sep = min_sep(parts, T, dt)
    if acct == "research" and sep < 2.0:
        print(json.dumps({"id": nnn, "skipped": "model pair below 2.0 in window", "min_sep": round(sep, 3)}))
        continue
    total += cost
    req = {
        "request_id": f"2026-12-19/r3/lab-vernier/{nnn}",
        "lab": "lab-vernier",
        "account": acct,
        "purpose": purpose,
        "setup": {"particles": parts, "duration": T, "sample_dt": dt},
        "instruments": ["tracker"],
    }
    with open(os.path.join(OUT, f"{nnn}.json"), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
    print(json.dumps({"id": nnn, "account": acct, "n": len(parts), "T": T, "cost": round(cost, 2),
                      "model_min_sep": round(sep, 3)}))
print(json.dumps({"research_plus_grant_cost": round(total, 2)}))
