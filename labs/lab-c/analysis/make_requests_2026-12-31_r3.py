"""Write round-3 requests (research account) and pre-register law-C predictions before filing.
Usage: python3 -I <this> <repo_root>"""
import json, math, os, sys
root = sys.argv[1]
src = open(os.path.join(root, "out/labs/lab-c/analysis/nbody_pairlaw_stdlib.py")).read().replace("\nmain()\n", "\n")
ns = {}; exec(compile(src, "nb", "exec"), ns)
K0 = ns["K"]; ns["K"] = lambda r: min(1.0, 0.39 + 0.30 * r) * K0(r)
simulate = ns["simulate"]
rd = os.path.join(root, "out/requests/2026-12-31/r3/lab-c")
os.makedirs(rd, exist_ok=True)
C1 = {"species": "C", "pos": [3.75, 4.278312], "vel": [0.15, -0.259808]}
C2 = {"species": "C", "pos": [6.25, 4.278312], "vel": [0.15, 0.259808]}
A0 = {"species": "A", "pos": [5.0, 6.443376], "vel": [-0.3, 0.0]}
reqs = {
  "001": {"purpose": "Pair-only control: the two C particles of 2026-12-31/r2/lab-c/001 at the same initial state, no A. Pre-registered law-C prediction in out/labs/lab-c/analysis/prereg_r3_2026-12-31.json (key 001). Tests whether the triangle's C-C deviation needs the A particle. Scored t <= 1.5.",
          "parts": [C1, C2], "T": 2.0, "dt": 0.01, "name": "CC_triangle_init"},
  "002": {"purpose": "Exact repeat of 2026-12-31/r2/lab-c/001 (A, C, C triangle), T 2.0, dt 0.01. Tests whether the t<=1.5 C-particle deviation (0.6 to 0.8 at t 1.5) reproduces at fixed input.",
          "parts": [A0, C1, C2], "T": 2.0, "dt": 0.01, "name": "triangle_repeat"},
  "003": {"purpose": "C-C pair at rest, separation 2.5 on a horizontal line, centred (5,5), T 2.0, dt 0.01. Law C predicts contact (min sep ~0.02) near t 1.2 (prereg key 003). Tests the C-C attraction timing without a third body.",
          "parts": [{"species": "C", "pos": [3.75, 5.0], "vel": [0.0, 0.0]}, {"species": "C", "pos": [6.25, 5.0], "vel": [0.0, 0.0]}], "T": 2.0, "dt": 0.01, "name": "CC_rest_2.5"},
  "004": {"purpose": "C-C pair at rest, separation 3.5 on a horizontal line, centred (5,5), T 2.0, dt 0.01. Law C predicts min sep ~0.7 at t 2.0 (no contact). Tests the C-C attraction at a wider separation (prereg key 004).",
          "parts": [{"species": "C", "pos": [3.25, 5.0], "vel": [0.0, 0.0]}, {"species": "C", "pos": [6.75, 5.0], "vel": [0.0, 0.0]}], "T": 2.0, "dt": 0.01, "name": "CC_rest_3.5"},
}
pre = {"status": "pre-registered before filing", "law": "standing law C, pair-sum, s(r)K(r)/r^2.5, floor 0.5, RK4 h=0.001", "requests": {}}
for k, r in reqs.items():
    req = {"request_id": f"2026-12-31/r3/lab-c/{k}", "lab": "lab-c", "account": "research",
           "purpose": r["purpose"],
           "setup": {"particles": r["parts"], "duration": r["T"], "sample_dt": r["dt"]},
           "instruments": ["tracker", "census"]}
    json.dump(req, open(os.path.join(rd, k + ".json"), "w"), indent=2)
    traj = simulate(r["parts"], r["T"], r["dt"], h=0.001)
    samples = [{"t": round(i * r["dt"], 4), "pos": [list(p) for p in tr]} for i, tr in enumerate(traj)]
    seps = [(s["t"], math.dist(s["pos"][0], s["pos"][1])) for s in samples]
    pre["requests"][k] = {"name": r["name"], "species": [p["species"] for p in r["parts"]],
                          "min_pair_sep_pred": min(seps, key=lambda q: q[1]),
                          "samples": samples}
    print(k, r["name"], "pred min sep (first pair)", round(min(seps, key=lambda q: q[1])[1], 3), "at", min(seps, key=lambda q: q[1])[0])
json.dump(pre, open(os.path.join(root, "out/labs/lab-c/analysis/prereg_r3_2026-12-31.json"), "w"))
