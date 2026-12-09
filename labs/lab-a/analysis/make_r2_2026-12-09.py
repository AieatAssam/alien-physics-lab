"""Write round-2 (2026-12-09) research requests for lab-a. Velocities from the circular-orbit design in
design_r2_2026-12-09.py: v_rel = sqrt(2 c K(r) / r^1.5) (B-B: c = q_B^2/m_B = 0.347; A-A: c = 1), each particle +/- v_rel/2.
Run: python3 -I out/labs/lab-a/analysis/make_r2_2026-12-09.py
"""
import importlib.util, json, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p44", os.path.join(ROOT, "papers/P-0044/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
DATE, RND = "2026-12-09", "r2"
OUT = os.path.join(ROOT, "out/requests", DATE, RND, "lab-a")
os.makedirs(OUT, exist_ok=True)

def circ(sp, r, c):
    v = math.sqrt(2 * c * m._k(r) / r ** 1.5)
    return [(sp, [5 - r/2, 5.0], [0.0, -v/2]), (sp, [5 + r/2, 5.0], [0.0, v/2])], v

jobs = []
for r in (5.5, 6.5, 8.5):
    parts, v = circ("B", r, 0.25 / 0.72)
    jobs.append((f"BB_circ_r{r}_T30", parts, v))
for r in (6.0, 8.0):
    parts, v = circ("A", r, 1.0)
    jobs.append((f"AA_circ_r{r}_T30", parts, v))

reqs = []
for tag, parts, v in jobs:
    for rep in (1, 2):
        label = tag if rep == 1 else tag + "_rep"
        reqs.append({
            "purpose": f"[{label}] {tag.split('_')[0]} model-circular pair, v_rel={v:.4f} (per particle {v/2:.4f}), "
                       f"T=30, tracker only. Long-time test of the P-0044 pair law at this separation. "
                       f"Pre-registered: law RMSE/L <= 0.010 over 30 units and zero-K null >= 0.010 worse; "
                       f"screened: separation stays at r0 under the law.",
            "parts": parts, "duration": 30.0,
        })

for i, rq in enumerate(reqs, 1):
    doc = {
        "request_id": f"{DATE}/{RND}/lab-a/{i:03d}",
        "lab": "lab-a",
        "account": "research",
        "purpose": rq["purpose"],
        "setup": {
            "particles": [{"species": s, "pos": p, "vel": [round(x, 6) for x in vel]} for s, p, vel in rq["parts"]],
            "duration": rq["duration"],
            "sample_dt": 0.05,
        },
        "instruments": ["tracker"],
    }
    with open(os.path.join(OUT, f"{i:03d}.json"), "w") as f:
        json.dump(doc, f, indent=2)
        f.write("\n")
    print(i, doc["purpose"][:60], doc["setup"]["particles"][0]["vel"], doc["setup"]["particles"][1]["vel"])
print("cost each (N=2,T=30):", 1 + 0.02 * 2 * 30, "total:", 10 * (1 + 0.02 * 2 * 30))
