"""Lab-a round 3 (2026-12-06): pre-registered tests of the species-C law at N = 4 and longer T.

Written BEFORE any round-3 data exist. Model: P-0043 predict() with q_C = -0.5, m_C = 0.42 (same K table).
Pre-registered rules (per config):
  pass: RMSE/L <= 0.010 per run against this prediction (noise floor is about 0.005).
  refuted: two or more runs in one config above 0.020.
  discrimination: law-vs-null (null = zero K) >= 0.010 for a config to count as a test, else consistency only.
  trusted window: every predicted pair separation in [5.2, 9.0] for the whole run. A config that leaves
  the window is NOT run and is listed.
Writes requests to out/requests/2026-12-06/r3/lab-a/ only when WRITE=1.
Run: python3 -I out/labs/lab-a/analysis/make_2026-12-06_r3.py
"""
import importlib.util
import json
import math
import os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT = os.path.join(ROOT, "out/requests/2026-12-06/r3/lab-a")
spec = importlib.util.spec_from_file_location("p43", os.path.join(ROOT, "papers/P-0043/model.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.Q["C"] = -0.5
m.M["C"] = 0.42
SAMPLE_DT = 0.01


def part(sp, x, y, vx=0.0, vy=0.0):
    return {"species": sp, "pos": [float(x), float(y)], "vel": [float(vx), float(vy)]}


def seps(samples):
    lo, hi = 1e9, 0.0
    for s in samples:
        pp = [p["pos"] for p in s["particles"]]
        for i in range(len(pp)):
            for j in range(i + 1, len(pp)):
                d = math.dist(pp[i], pp[j])
                lo, hi = min(lo, d), max(hi, d)
    return lo, hi


def cost(n, T):
    return 1 + 0.02 * n * T


# Layouts chosen by a window search (search_r3 run this round): T = 3 and T = 5 four-particle
# layouts all leave [5.2, 9] (attractive pairs at 6 collapse), and the 3-particle T = 10 trio
# collapses to 0.02. The rectangle below (sides 6 and 5.5, diagonals 8.1 to 8.4) stays in window at T = 2.
RECT = [(2.0, 2.0), (8.0, 2.0), (8.0, 7.5), (2.0, 7.5)]
CONFIGS = [
    # A, B, C, C on a 6 x 5.5 rectangle at rest, N = 4, T = 2. Covers A-B, A-C, B-C and C-C pairs.
    ("ABCC_rect_rest", [part("A", *RECT[0]), part("B", *RECT[1]), part("C", *RECT[2]), part("C", *RECT[3])],
     2.0, ["rep1", "mirror"]),
    # Same rectangle with a common drift of 0.1 in x (moving, no relative velocity), T = 2.
    ("ABCC_rect_drift", [part("A", RECT[0][0], RECT[0][1], 0.1, 0.0), part("B", RECT[1][0], RECT[1][1], 0.1, 0.0),
                         part("C", RECT[2][0], RECT[2][1], 0.1, 0.0), part("C", RECT[3][0], RECT[3][1], 0.1, 0.0)],
     2.0, ["rep1"]),
    # A-C repulsive pair at rest, T = 10 (duration beyond 5 for a mixed pair; in window).
    ("AC_rest_T10", [part("A", 1.75, 5.0), part("C", 8.25, 5.0)], 10.0, ["rep1", "mirror"]),
]


def mirror_x(parts):
    return [part(p["species"], 10.0 - p["pos"][0], p["pos"][1], -p["vel"][0], p["vel"][1]) for p in parts]


plan = []
for name, parts, T, variants in CONFIGS:
    for v in variants:
        ps = mirror_x(parts) if v == "mirror" else parts
        setup = {"particles": ps, "duration": T, "sample_dt": SAMPLE_DT}
        try:
            samples = m.predict(setup)
        except ValueError as e:
            print(f"{name:14s} {v:7s} REFUSED: {e}")
            continue
        lo, hi = seps(samples)
        ok = lo >= 5.2 and hi <= 9.0
        plan.append({"config": name, "variant": v, "setup": setup, "pred_min": lo, "pred_max": hi,
                     "cost": round(cost(len(ps), T), 2), "in_window": ok})
        print(f"{name:14s} {v:7s} N={len(ps)} T={T:<5} pred sep [{lo:.3f}, {hi:.3f}] "
              f"cost {cost(len(ps), T):.2f} {'IN WINDOW' if ok else 'OUT OF WINDOW (not run)'}")

total = sum(p["cost"] for p in plan if p["in_window"])
print("total cost of in-window runs:", round(total, 2), "(research remaining 13.72)")

if __name__ == "__main__" and os.environ.get("WRITE") == "1":
    os.makedirs(OUT, exist_ok=True)
    i = 0
    for p in plan:
        if not p["in_window"]:
            continue
        i += 1
        req = {
            "request_id": f"2026-12-06/r3/lab-a/{i:03d}",
            "lab": "lab-a",
            "account": "research",
            "purpose": (f"Species-C extension, config {p['config']} ({p['variant']}). Mass-aware law with C "
                        f"(q_C -0.5, m_C 0.42, P-0043 table). Pass if RMSE/L <= 0.010; refuted if >=2 runs > 0.020. "
                        f"Pre-registered in make_2026-12-06_r3.py."),
            "setup": {"particles": p["setup"]["particles"], "duration": p["setup"]["duration"],
                      "sample_dt": p["setup"]["sample_dt"]},
            "instruments": ["tracker"],
        }
        with open(os.path.join(OUT, f"{i:03d}.json"), "w") as f:
            json.dump(req, f, indent=2)
    print("wrote", i, "requests")
