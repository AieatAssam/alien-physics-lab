"""Plumbline (lab-a), 2026-12-01 round 2: domain-edge checks of P-0039 (charge-mass pair law, A and B).
Lower edge (6.51, 0.01 inside 6.5): AB horizontal, BB diagonal. Upper edge of the paper's own predict() range (7.09,
0.01 inside 7.1): AA horizontal. Research account, tracker, T = 4, dt 0.005 (800 samples). Each run is checked against
P-0039's predict() before the file is written. Pure Python.
Usage: python3 -I make_2026-12-01_r2_requests.py <out_dir> <repo_root>
"""
import importlib.util, json, math, os, sys

OUT, ROOT = sys.argv[1], sys.argv[2]
CENTRE = (5.0, 5.0)
DATE, ROUND, LAB = "2026-12-01", 2, "lab-a"

spec = importlib.util.spec_from_file_location("p39", os.path.join(ROOT, "papers", "P-0039", "model.py"))
p39 = importlib.util.module_from_spec(spec); spec.loader.exec_module(p39)


def pair(sep, d):
    ux, uy = d
    h = sep / 2.0
    return [CENTRE[0] - h * ux, CENTRE[1] - h * uy], [CENTRE[0] + h * ux, CENTRE[1] + h * uy]


DESIGN = [
    ("001", "AB", 6.51, (1.0, 0.0), "Lower domain edge of P-0039 (separation 6.51, 0.01 inside 6.5): AB horizontal, T 4. Out-of-sample for P-0039 at the edge."),
    ("002", "BB", 6.51, (0.6, 0.8), "Lower domain edge of P-0039 (separation 6.51): BB diagonal, T 4. Tests the B-B coupling and mass at the edge."),
    ("003", "AA", 7.09, (1.0, 0.0), "Upper edge of P-0039's predict() range (separation 7.09, 0.01 inside 7.1): AA horizontal, T 4. Above 7.1 predict() refuses, so 7.1 to 7.5 is not scored by the model."),
]

for rid, pr, sep, d, purpose in DESIGN:
    p0, p1 = pair(sep, d)
    sp = [pr[0], pr[1]]
    req = {
        "request_id": f"{DATE}/r{ROUND}/{LAB}/{rid}",
        "lab": LAB,
        "account": "research",
        "purpose": purpose,
        "setup": {
            "particles": [
                {"species": sp[0], "pos": [round(p0[0], 6), round(p0[1], 6)], "vel": [0.0, 0.0]},
                {"species": sp[1], "pos": [round(p1[0], 6), round(p1[1], 6)], "vel": [0.0, 0.0]},
            ],
            "duration": 4.0,
            "sample_dt": 0.005,
        },
        "instruments": ["tracker"],
    }
    s = req["setup"]
    d0 = math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"])
    assert abs(d0 - sep) < 1e-4, (rid, d0)
    assert 2 <= len(s["particles"]) <= 16 and s["duration"] <= 100 and s["duration"] / s["sample_dt"] <= 2000
    try:
        p39.predict(s)
        status = "predict ok"
    except ValueError as e:
        status = f"predict REFUSED: {e}"
    print(rid, pr, f"sep {d0:.4f}", status)
    path = os.path.join(OUT, "requests", DATE, f"r{ROUND}", LAB, f"{rid}.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
    cost = 1 + 0.02 * len(s["particles"]) * s["duration"]
    print("  cost", round(cost, 2), path)
