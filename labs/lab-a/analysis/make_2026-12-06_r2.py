"""Lab-a round 2 (2026-12-06): species-C pair and trio tests inside the P-0043 window.

Mass-aware law with C added (notebook, item 4): q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42},
same K table as P-0043. Predictions are written here BEFORE any round-2 data exist.
Pre-registered rules (per config):
  pass: RMSE/L <= 0.010 per run against the mass-aware prediction (noise floor is about 0.005).
  refuted: two or more runs in one config above 0.020.
  Trusted range: every predicted pair separation must stay in [5, 9] for the whole run;
  a config that leaves the window is dropped (not run) and listed.
Writes requests to out/requests/2026-12-06/r2/lab-a/ and prints predictions.
Run: python3 -I out/labs/lab-a/analysis/make_2026-12-06_r2.py
"""
import importlib.util
import json
import math
import os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT = os.path.join(ROOT, "out/requests/2026-12-06/r2/lab-a")
spec = importlib.util.spec_from_file_location("p43", os.path.join(ROOT, "papers/P-0043/model.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.Q["C"] = -0.5
m.M["C"] = 0.42


def part(sp, x, y, vx=0.0, vy=0.0):
    return {"species": sp, "pos": [float(x), float(y)], "vel": [float(vx), float(vy)]}


def mirror_x(parts):
    return [part(p["species"], 10.0 - p["pos"][0], p["pos"][1], -p["vel"][0], p["vel"][1]) for p in parts]


CONFIGS = [
    # name, parts, T, variants
    ("AC_rest", [part("A", 1.75, 5.0), part("C", 8.25, 5.0)], 3.0, ["rep1", "rep2", "mirror"]),
    ("CC_rest", [part("C", 1.75, 5.0), part("C", 8.25, 5.0)], 3.0, ["rep1", "rep2"]),
    ("BC_rest", [part("B", 1.75, 5.0), part("C", 8.25, 5.0)], 3.0, ["rep1", "rep2"]),
    ("ABC_trio", [part("A", 1.5, 2.0, 0.15, 0.0), part("C", 8.5, 2.0, -0.15, 0.0),
                  part("B", 5.0, 8.06, 0.0, -0.2)], 3.0, ["rep1", "mirror"]),
    ("AC_comove", [part("A", 2.3, 5.0, 0.1, 0.0), part("C", 7.7, 5.0, 0.1, 0.0)], 5.0, ["rep1", "mirror"]),
    ("ABC_trio_T5", [part("A", 1.5, 2.0, 0.15, 0.0), part("C", 8.5, 2.0, -0.15, 0.0),
                     part("B", 5.0, 8.06, 0.0, -0.2)], 5.0, ["rep1", "mirror"]),
]

SAMPLE_DT = 0.01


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


plan = []
for name, parts, T, variants in CONFIGS:
    for v in variants:
        ps = mirror_x(parts) if v == "mirror" else parts
        setup = {"particles": ps, "duration": T, "sample_dt": SAMPLE_DT}
        samples = m.predict(setup)
        lo, hi = seps(samples)
        ok = lo >= 5.0 + 0.2 and hi <= 9.0
        plan.append({"config": name, "variant": v, "setup": setup, "pred_min": lo, "pred_max": hi,
                     "cost": round(cost(len(ps), T), 2), "in_window": ok})
        print(f"{name:10s} {v:7s} N={len(ps)} T={T:<4} pred sep [{lo:.3f}, {hi:.3f}] cost {cost(len(ps), T):.2f} "
              f"{'OK' if ok else 'OUT OF WINDOW'}")

total = sum(p["cost"] for p in plan if p["in_window"])
print("total cost of in-window runs:", round(total, 2))

if __name__ == "__main__" and os.environ.get("WRITE") == "1":
    os.makedirs(OUT, exist_ok=True)
    i = 0
    for p in plan:
        if not p["in_window"]:
            continue
        i += 1
        req = {
            "request_id": f"2026-12-06/r2/lab-a/{i:03d}",
            "lab": "lab-a",
            "account": "research",
            "purpose": (f"Species-C extension test, config {p['config']} ({p['variant']}). Mass-aware law with C "
                        f"(q_C -0.5, m_C 0.42, P-0043 table). Pass if RMSE/L <= 0.010; refuted if >=2 runs > 0.020. "
                        f"Pre-registered in make_2026-12-06_r2.py."),
            "setup": {"particles": p["setup"]["particles"], "duration": p["setup"]["duration"],
                      "sample_dt": p["setup"]["sample_dt"]},
            "instruments": ["tracker"],
        }
        with open(os.path.join(OUT, f"{i:03d}.json"), "w") as f:
            json.dump(req, f, indent=2)
    print("wrote", i, "requests")
