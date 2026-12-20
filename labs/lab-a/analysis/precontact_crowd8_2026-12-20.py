"""Time to first pair contact (min pair sep < 1.0 and < 0.5) for the seeded 8-particle layouts from
scan_crowd8_apart_2026-12-20.py, under the K-table + p1.5 tail law. Used to pick a pre-contact window.
Run: python3 -I precontact_crowd8_2026-12-20.py"""
import importlib.util, json, math, random, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", f"{ROOT}/labs/lab-a/analysis/triple_additivity_2026-12-13.py")
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
K_BASE = ta.K
ta.K = lambda r: K_BASE(r) if r <= 9.0 else 11.624 * (9.0 / r) ** 1.5
def first_below(law, thr):
    for t in sorted(law):
        pos = law[t]
        for i in range(8):
            for j in range(i + 1, 8):
                if math.dist(pos[i], pos[j]) < thr: return t
    return None
best = json.load(open(os.path.join(HERE, "scan_crowd8_apart_2026-12-20_best.json")))
for T in (3.0,):
    req = json.loads(json.dumps(best)); req["setup"]["duration"] = T
    law = ta.run(req)
    print("layout from scan, T", T, "first contact <1.0:", first_below(law, 1.0), "<0.5:", first_below(law, 0.5))
    print("  verified inbox:", all(0 <= x <= 10 and 0 <= y <= 10 for p in law.values() for x, y in p))
