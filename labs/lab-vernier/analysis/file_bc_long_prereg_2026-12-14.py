"""File three B-C long-duration research runs (round 1, 2026-12-14, ids 009-011) and store their PRE-REGISTERED predictions.

Charge-mass form with the unified A-C shape K(r) (unified_AC_params_2026-12-13.json, K nodes 1.5-7):
    a_i = q_i q_j K(r) / (m_i r^2.5) * u_{i->j}
with q_A 1.0, q_B 0.5, q_C -0.5 and m_A 1.00, m_B 0.72, m_C 0.42 (P-0036 charge-mass values; the at-rest B-C
ratio k_B/k_C = 0.60 measured on 2026-12-12 r3 001-007 is consistent with these). Coefficients for B-C:
  c_B = q_B q_C / m_B = -0.347, c_C = q_C q_B / m_C = -0.595 (per K_unified / r^2.5).
Pre-registered falsifier: full-run RMSE/L above 0.03 for any of the three runs -> B-C does not follow the
A-C K(r) shape at 2.5-6 for T up to 30. RMSE/L <= 0.02 for all three -> supports the extension to B-C.

Writes requests to out/requests/2026-12-14/r1/lab-vernier/ (research account) and predictions to
out/labs/lab-vernier/analysis/prereg_bc_long_2026-12-14.json. Usage: python3 -I <this file> <repo root> <out root>
"""
import importlib.util, json, math, os, sys
ROOT, OUT = sys.argv[1], sys.argv[2]
DATE, RND, LAB = "2026-12-14", "r1", "lab-vernier"
spec = importlib.util.spec_from_file_location("uam", os.path.join(ROOT, "labs/lab-vernier/analysis/unified_AC_model_2026-12-13.py"))
uam = importlib.util.module_from_spec(spec); spec.loader.exec_module(uam)
C = {"B": -0.347, "C": -0.595}
L, H = 10.0, 0.002

def accel(pos, sp):
    dx, dy = pos[1][0] - pos[0][0], pos[1][1] - pos[0][1]
    r = math.hypot(dx, dy); ux, uy = dx / r, dy / r
    h = uam._k(r) / r ** 2.5
    a0, a1 = C[sp[0]] * h, C[sp[1]] * h
    return [[a0 * ux, a0 * uy], [-a1 * ux, -a1 * uy]]

def predict(setup):
    pos = [list(p["pos"]) for p in setup["particles"]]
    vel = [list(p["vel"]) for p in setup["particles"]]
    sp = [p["species"] for p in setup["particles"]]
    dt, dur = setup["sample_dt"], setup["duration"]
    n = int(round(dur / dt)); out = []; t = 0.0
    for i in range(n + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            h = min(H, target - t)
            k1v, k1a = vel, accel(pos, sp)
            p2 = [[pos[a][b] + h / 2 * k1v[a][b] for b in range(2)] for a in range(2)]
            v2 = [[vel[a][b] + h / 2 * k1a[a][b] for b in range(2)] for a in range(2)]
            k2v, k2a = v2, accel(p2, sp)
            p3 = [[pos[a][b] + h / 2 * k2v[a][b] for b in range(2)] for a in range(2)]
            v3 = [[vel[a][b] + h / 2 * k2a[a][b] for b in range(2)] for a in range(2)]
            k3v, k3a = v3, accel(p3, sp)
            p4 = [[pos[a][b] + h * k3v[a][b] for b in range(2)] for a in range(2)]
            v4 = [[vel[a][b] + h * k3a[a][b] for b in range(2)] for a in range(2)]
            k4v, k4a = v4, accel(p4, sp)
            for a in range(2):
                for b in range(2):
                    pos[a][b] += h / 6 * (k1v[a][b] + 2 * k2v[a][b] + 2 * k3v[a][b] + k4v[a][b])
                    vel[a][b] += h / 6 * (k1a[a][b] + 2 * k2a[a][b] + 2 * k3a[a][b] + k4a[a][b])
                    if pos[a][b] < 0:
                        pos[a][b], vel[a][b] = -pos[a][b], -vel[a][b]
                    elif pos[a][b] > L:
                        pos[a][b], vel[a][b] = 2 * L - pos[a][b], -vel[a][b]
            t += h
        out.append({"t": target, "pos": [list(p) for p in pos]})
    return out

RUNS = [
    ("B-C at rest, sep 4.5, T 30: repulsive long run to the walls.",
     [{"species": "B", "pos": [2.0, 5.0], "vel": [0.0, 0.0]}, {"species": "C", "pos": [6.5, 5.0], "vel": [0.0, 0.0]}], 30.0, 0.015),
    ("B-C moving, sep 5.66, B at 0.36 speed, T 30: oblique repulsive run at 4-7.",
     [{"species": "B", "pos": [2.0, 2.0], "vel": [0.3, 0.2]}, {"species": "C", "pos": [6.0, 6.0], "vel": [0.0, 0.0]}], 30.0, 0.015),
    ("B-C moving, sep 2.5, B at speed 0.3 along y, T 30: short-range long run; drift test.",
     [{"species": "B", "pos": [4.0, 5.0], "vel": [0.0, 0.3]}, {"species": "C", "pos": [6.5, 5.0], "vel": [0.0, 0.0]}], 30.0, 0.015),
]
pred = {}
for k, (note, particles, dur, dt) in enumerate(RUNS, start=9):  # 009-011: 001-008 are the P-0049 review requests
    rid = f"{DATE}/{RND}/{LAB}/{k:03d}"
    setup = {"particles": particles, "duration": dur, "sample_dt": dt}
    req = {"request_id": rid, "lab": LAB, "account": "research",
           "purpose": ("B-C long-duration test of the charge-mass K(r) form at separation 2.5-6. " + note +
                       " Pre-registered falsifier: full-run RMSE/L > 0.03 means B-C does not follow the A-C shape.")[:500],
           "setup": setup, "instruments": ["tracker"]}
    d = os.path.join(OUT, "requests", DATE, RND, LAB)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, f"{k:03d}.json"), "w") as f:
        json.dump(req, f, indent=2); f.write("\n")
    pred[rid] = predict(setup)
    print(rid, "predicted", len(pred[rid]), "samples; cost", round(1 + 0.02 * 2 * dur, 2))
ap = os.path.join(ROOT, "labs/lab-vernier/analysis")
with open(os.path.join(OUT, "labs", LAB, "analysis", "prereg_bc_long_2026-12-14.json"), "w") as f:
    json.dump({"coefficients": C, "K_nodes": uam.NODES, "predictions": pred}, f)
print("filed", len(RUNS), "research requests; total research cost", round(sum(1 + 0.02 * 2 * r[2] for r in RUNS), 2), "of 40")
