"""Write lab-c round-3 requests for 2026-12-30.
001-006: research repeats of the A-B offset-0.4 speed-1 input (T 4, dt 0.01), cost 1.16 each (6.96 total).
007-008: review-account edge probes for P-0058 (cites_paper P-0058), T 30, dt 0.02, cost 1.6 each (3.2 total).
Usage: python3 -I make_requests_2026-12-30_r3.py <repo_root>
"""
import json, os, sys
root = sys.argv[1]
base = os.path.join(root, "out", "requests", "2026-12-30", "r3", "lab-c")
os.makedirs(base, exist_ok=True)
AB = [{"species": "A", "pos": [3.0, 5.0], "vel": [1.0, 0.0]},
      {"species": "B", "pos": [5.0, 5.4], "vel": [-1.0, 0.0]}]
reqs = []
for i in range(1, 7):
    reqs.append({
        "request_id": f"2026-12-30/r3/lab-c/{i:03d}", "lab": "lab-c", "account": "research",
        "purpose": ("Repeat %d of the identical A-B offset-0.4 speed-1 input (2026-12-29/r2/001, r3/001, "
                    "2026-12-30/r2/001 and 002). Rate estimate for post-pass divergence: escape-type run if sep(t 4) > 4." % i),
        "setup": {"particles": AB, "duration": 4.0, "sample_dt": 0.01},
        "instruments": ["tracker"]})
reqs.append({
    "request_id": "2026-12-30/r3/lab-c/007", "lab": "lab-c", "account": "review",
    "purpose": "Review of P-0058 edge probe: C starts exactly at the corner (10, 10) moving inward, T 30. In domain: one particle, species C, T 30.",
    "setup": {"particles": [{"species": "C", "pos": [10.0, 10.0], "vel": [-2.0, -1.0]}], "duration": 30.0, "sample_dt": 0.02},
    "instruments": ["tracker"], "cites_paper": "P-0058"})
reqs.append({
    "request_id": "2026-12-30/r3/lab-c/008", "lab": "lab-c", "account": "review",
    "purpose": "Review of P-0058 edge probe: A at (5, 5), speed 14.2 (high-speed tunnelling test), T 30. In domain: one particle, species A, T 30.",
    "setup": {"particles": [{"species": "A", "pos": [5.0, 5.0], "vel": [11.0, 9.0]}], "duration": 30.0, "sample_dt": 0.02},
    "instruments": ["tracker"], "cites_paper": "P-0058"})
for r in reqs:
    path = os.path.join(base, r["request_id"].split("/")[-1] + ".json")
    with open(path, "w") as f:
        json.dump(r, f, indent=2)
        f.write("\n")
    print("wrote", path)
