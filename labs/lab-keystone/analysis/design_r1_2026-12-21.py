"""Round 1, 2026-12-21 designs (lab-keystone).
Writes:
  out/requests/2026-12-21/r1/lab-keystone/001-010.json  research account: out-of-sample held-out check of P-0052 (corrected P-0050)
  out/requests/2026-12-21/r1/lab-keystone/011-016.json  review account, cites P-0051 (A-C pair, our review evidence)
  out/labs/lab-keystone/analysis/prereg_P0052_2026-12-21.json
Usage: python3 -I design_r1_2026-12-21.py <repo_root>
"""
import json, math, os, random, sys, hashlib

root = sys.argv[1]
req_dir = os.path.join(root, "out", "requests", "2026-12-21", "r1", "lab-keystone")
ana_dir = os.path.join(root, "out", "labs", "lab-keystone", "analysis")
os.makedirs(req_dir, exist_ok=True)
rng = random.Random(20261221)
SAMPLE_DT = 0.05


def sample_held_out(n):
    """N particles, species random from A,B,C, every pair in [5,9], walls clear, speeds <= 0.2 per component."""
    while True:
        pos = [[rng.uniform(1.0, 9.0), rng.uniform(1.0, 9.0)] for _ in range(n)]
        ok = True
        for i in range(n):
            for j in range(i + 1, n):
                d = math.dist(pos[i], pos[j])
                if not (5.0 <= d <= 9.0):
                    ok = False
        if ok:
            break
    parts = []
    for p in pos:
        parts.append({"species": rng.choice("ABC"),
                      "pos": [round(p[0], 4), round(p[1], 4)],
                      "vel": [round(rng.uniform(-0.2, 0.2), 4), round(rng.uniform(-0.2, 0.2), 4)]})
    return parts


def write(path, obj):
    with open(path, "w") as f:
        json.dump(obj, f, indent=2)
        f.write("\n")


held = []
plan = [4, 4, 4, 4, 4, 4, 3, 3, 3, 3]  # 6 x N=4 (3.4 each), 4 x N=3 (2.8 each)
for k, n in enumerate(plan, start=1):
    parts = sample_held_out(n)
    rid = "2026-12-21/r1/lab-keystone/%03d" % k
    setup = {"particles": parts, "duration": 30.0, "sample_dt": SAMPLE_DT}
    req = {
        "request_id": rid, "lab": "lab-keystone", "account": "research",
        "purpose": ("P-0052 out-of-sample check (pre-registered 2026-12-21, prereg_P0052_2026-12-21.json): "
                    "random mixed-species N=%d, all pairs 5-9 apart, speeds <= 0.2 per component, T 30. "
                    "Scored against P-0052 c2 (bound 0.4) and c1 on clean runs (min sep >= 2.5)." % n),
        "setup": setup, "instruments": ["tracker"],
    }
    write(os.path.join(req_dir, "%03d.json" % k), req)
    held.append({"request_id": rid, "N": n, "species": "".join(p["species"] for p in parts), "setup": setup})

# Review runs for P-0051 (A-C pair, 2 particles, sep 1.5-7.0, T 30). Cost 2.2 each -> 13.2 of 15.
review_setups = [
    # 011 moderate separation, both moving, interior
    [("A", [4.0, 5.0], [0.6, 0.2]), ("C", [6.0, 5.0], [-0.1, 0.4])],
    # 012 separation at the lower edge 1.5, fast relative motion
    [("A", [5.0, 3.0], [-0.4, 0.8]), ("C", [6.5, 3.0], [0.5, -0.3])],
    # 013 separation at the upper edge 7.0, A driven toward the left wall
    [("A", [1.5, 5.0], [-0.9, 0.0]), ("C", [8.5, 5.0], [0.3, 0.0])],
    # 014 high speed (2.0 and 1.5) through the middle, wall reflections expected
    [("A", [5.0, 2.0], [2.0, 1.0]), ("C", [5.0, 4.5], [-1.5, 0.0])],
    # 015 diagonal separation ~5.3, A moving toward the bottom wall
    [("A", [2.0, 8.0], [0.2, -0.7]), ("C", [5.5, 4.0], [0.0, 0.3])],
    # 016 separation ~5.3, both near walls
    [("A", [8.0, 1.0], [-0.9, 0.9]), ("C", [4.0, 4.5], [0.0, 0.0])],
]
for k, parts in enumerate(review_setups, start=11):
    rid = "2026-12-21/r1/lab-keystone/%03d" % k
    sp = [{"species": s, "pos": p, "vel": v} for s, p, v in parts]
    r = math.dist(parts[0][1], parts[1][1])
    assert 1.5 <= r <= 7.0, r
    req = {
        "request_id": rid, "lab": "lab-keystone", "account": "review", "cites_paper": "P-0051",
        "purpose": ("Review of P-0051 (A-C pair, sep 1.5-7.0, any velocity, T up to 30). In-domain: species A,C, "
                    "2 particles, initial sep %.2f. Tests interior motion, both separation edges, speeds to 2.0, and wall approaches." % r),
        "setup": {"particles": sp, "duration": 30.0, "sample_dt": SAMPLE_DT},
        "instruments": ["tracker"],
    }
    write(os.path.join(req_dir, "%03d.json" % k), req)

# Validate required keys and ranges (jsonschema not installed here).
for fn in sorted(os.listdir(req_dir)):
    d = json.load(open(os.path.join(req_dir, fn)))
    assert d["request_id"].endswith(fn[:-5]) and d["lab"] == "lab-keystone"
    assert 1 <= len(d["setup"]["particles"]) <= 16 and d["setup"]["duration"] <= 100
    assert d["setup"]["duration"] / d["setup"]["sample_dt"] <= 2000
    for p in d["setup"]["particles"]:
        assert p["species"] in "ABCDE" and len(p["pos"]) == 2 and len(p["vel"]) == 2
print("wrote", len(os.listdir(req_dir)), "requests")

cost_research = sum(1 + 0.02 * len(h["setup"]["particles"]) * 30 for h in held)
print("research expected cost", round(cost_research, 2))
model_sha = hashlib.sha256(open(os.path.join(root, "papers", "P-0050", "model.py"), "rb").read()).hexdigest()
prereg = {
    "paper": "P-0052 (corrects P-0050; same model.py)",
    "date": "2026-12-21",
    "model_sha256": model_sha,
    "expected_cost_total": round(cost_research, 2),
    "criteria": {
        "c2_bound": 0.4,
        "c1_bound": 0.1,
        "c2_pass_if": "all 10 runs at or below 0.4 (no run above 0.4)",
        "c1_pass_if": "every run with min measured pair separation >= 2.5 at or below 0.1",
        "revise_if": "any run above 0.4, or any clean run above 0.1",
    },
    "runs": [{"request_id": h["request_id"], "N": h["N"], "species": h["species"]} for h in held],
    "review_runs_for_P0051": ["2026-12-21/r1/lab-keystone/%03d" % k for k in range(11, 17)],
}
write(os.path.join(ana_dir, "prereg_P0052_2026-12-21.json"), prereg)
print("prereg written")
