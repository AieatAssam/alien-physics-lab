"""Writes tonight's grant proposal from the frozen-layout function and checks the pre-registered window
against the frozen charge-mass model. Usage: python3 -I write_grant_2026-12-26.py <charge_mass_model.py> <out.json>"""
import sys, math, json, importlib.util

spec = importlib.util.spec_from_file_location("cmm", sys.argv[1])
cmm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cmm)

CENTER, SIDE, SPEED = (5.0, 5.0), 2.0, 0.2
SPECIES = ["A", "B", "C"]
R = SIDE / math.sqrt(3)
parts = []
for k, sp in enumerate(SPECIES):
    th = math.pi / 2 + 2 * math.pi * k / 3
    x, y = CENTER[0] + R * math.cos(th), CENTER[1] + R * math.sin(th)
    vx, vy = -SPEED * math.sin(th), SPEED * math.cos(th)
    parts.append({"species": sp, "pos": [round(x, 4), round(y, 4)], "vel": [round(vx, 4), round(vy, 4)]})

WINDOW_END = 0.75
setup = {"particles": parts, "duration": 3.0, "sample_dt": 0.01}

grant = {
    "lab": "lab-vernier",
    "date": "2026-12-26",
    "title": "Mixed triangle A, B, C at side 2.0 spinning at 0.2: does the pair sum hold to the first A-B approach?",
    "pitch": ("Three mixed movers (A, B, C) on an interior equilateral triangle, side 2.0, spinning CCW at 0.2. "
              "Under our frozen charge-mass pair sum, no pair is below 1.2 before t 0.75, when A-B first reaches 1.2. "
              "Pre-registered window t <= 0.75, fixed before results: RMSE/L <= 0.012 passes, > 0.036 fails, between is "
              "marginal. Prediction: the frozen model's sub-1 contact blows up after t 0.8 and ejects particles toward the walls, "
              "so the whole run to T 3 is descriptive. Tests the onset rule (misses follow the first sub-1 approach) in a "
              "3-body mixed layout. Cost 1.18."),
    "setup": setup,
}

# checks
assert len(grant["title"]) <= 120, len(grant["title"])
assert len(grant["pitch"]) <= 600, len(grant["pitch"])
res = cmm.predict(setup)
dt = setup["duration"] / (len(res) - 1)
first = {}
xs, ys = [], []
for k, fr in enumerate(res):
    t = k * dt
    P = [p["pos"] for p in fr["particles"]]
    xs += [p[0] for p in P]; ys += [p[1] for p in P]
    for i in range(3):
        for j in range(i + 1, 3):
            r = math.dist(P[i], P[j])
            for thr in (1.5, 1.2, 1.0):
                if r < thr and (i, j, thr) not in first:
                    first[(i, j, thr)] = round(t, 3)
print("first crossings (i,j,thr)->t:", first)
print("coordinate range over run: x", round(min(xs), 3), round(max(xs), 3), " y", round(min(ys), 3), round(max(ys), 3))
print("initial pair seps:", [round(math.dist(parts[i]["pos"], parts[j]["pos"]), 4) for i, j in [(0, 1), (0, 2), (1, 2)]])
with open(sys.argv[2], "w") as f:
    json.dump(grant, f, indent=2)
    f.write("\n")
print("wrote", sys.argv[2], "pitch chars", len(grant["pitch"]))
