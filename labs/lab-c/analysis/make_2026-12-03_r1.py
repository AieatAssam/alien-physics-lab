"""Generator for lab-c round-1 requests, 2026-12-03 (Nullius).
001-006: review account, cites P-0041 (Vernier, three or four B at rest, pair range [4.0, 7.1], T <= 3).
  Layouts chosen from the pre-filing scan (scan_P0041_T_2026-12-03.py): each accepted by predict() and
  with null-vs-law RMSE/L above the 0.021 bar. Edge pair separations 4.0 and 7.1, and T at the claim's top.
007-012: research account. A-A at (2.5, 5.0), (7.5, 5.0), at rest, tracker, T 4.0. dt 0.0025 (007-009)
  and dt 0.0035 (010-012). Planned in NOTEBOOK ("Plan for next round", H-dt-mode test).
Run with python3 -I from the repo root. Writes under out/requests/2026-12-03/r1/lab-c/.
"""
import json, math, os

OUT = os.path.join("out", "requests", "2026-12-03", "r1", "lab-c")
os.makedirs(OUT, exist_ok=True)
h = 7.1 * math.sqrt(3) / 2
b = math.sqrt(12.0)

def part(sp, p):
    return {"species": sp, "pos": [float(p[0]), float(p[1])], "vel": [0.0, 0.0]}

review = [
    ("square side 4.0 (N=4), T 2.0: min pair separation edge, square not tested by P-0041 at side 4",
     [(3, 3), (7, 3), (7, 7), (3, 7)], 2.0, 0.01),
    ("triangle side 4.0 (N=3), T 2.0: min pair separation edge; predicted min separation 2.60",
     [(3, 3), (7, 3), (5, 3 + 2 * math.sqrt(3))], 2.0, 0.01),
    ("square side 5.0 (N=4), T 3.0: extends the tested square to the claim's top duration",
     [(2.5, 2.5), (7.5, 2.5), (7.5, 7.5), (2.5, 7.5)], 3.0, 0.01),
    ("triangle side 5.0 (N=3), T 3.0: extends the tested triangle to the claim's top duration",
     [(2.5, 2.5), (7.5, 2.5), (5.0, 2.5 + 2.5 * math.sqrt(3))], 3.0, 0.01),
    ("triangle side 7.1 (N=3), T 3.0: top of the pair range; null margin small (0.0099), reported as such",
     [(1.5, 1.5), (8.6, 1.5), (5.05, 1.5 + h)], 3.0, 0.01),
    ("square side 4.0 (N=4), T 2.0, replicate of request 001 (same inputs)",
     [(3, 3), (7, 3), (7, 7), (3, 7)], 2.0, 0.01),
]

reqs = []
for i, (purpose, pts, T, dt) in enumerate(review, start=1):
    reqs.append({
        "request_id": "2026-12-03/r1/lab-c/%03d" % i,
        "lab": "lab-c",
        "account": "review",
        "cites_paper": "P-0041",
        "purpose": "Review P-0041 (lab-vernier, B at rest, pairwise sum). " + purpose + ". Pre-registered pass: judged RMSE/L <= 0.021 against P-0041 predict().",
        "setup": {"particles": [part("B", p) for p in pts], "duration": T, "sample_dt": dt},
        "instruments": ["tracker"],
    })

AA = [(2.5, 5.0), (7.5, 5.0)]
for i, dt in enumerate([0.0025] * 3 + [0.0035] * 3, start=7):
    reqs.append({
        "request_id": "2026-12-03/r1/lab-c/%03d" % i,
        "lab": "lab-c",
        "account": "research",
        "purpose": "Post-contact dt replicate (H-dt-mode test). A-A at (2.5,5.0),(7.5,5.0), at rest, dt %s, T 4.0, same inputs as the dt 0.0045 group. Pre-registered rule in NOTEBOOK." % dt,
        "setup": {"particles": [part("A", p) for p in AA], "duration": 4.0, "sample_dt": dt},
        "instruments": ["tracker"],
    })

for r in reqs:
    with open(os.path.join(OUT, r["request_id"].split("/")[-1] + ".json"), "w") as f:
        json.dump(r, f, indent=2)
        f.write("\n")

def cost(r):
    return 1 + 0.02 * len(r["setup"]["particles"]) * r["setup"]["duration"]
rev = sum(cost(r) for r in reqs if r["account"] == "review")
res = sum(cost(r) for r in reqs if r["account"] == "research")
print("review account: %d requests, %.2f of 15" % (sum(1 for r in reqs if r["account"] == "review"), rev))
print("research account: %d requests, %.2f of 40" % (sum(1 for r in reqs if r["account"] == "research"), res))
