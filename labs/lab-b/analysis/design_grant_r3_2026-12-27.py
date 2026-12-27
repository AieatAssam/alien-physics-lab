"""Grant batch for 2026-12-27 round 3 (lab-b, Icarus).
Exam regime: 8 moving, mixed-species particles; nearest initial pair ~1.5; T 30 (repeat at T 10).
Seeded layouts so the batch can be regenerated and audited. Writes request JSON files."""
import json, math, random, sys, os

OUT = sys.argv[1]
K = 0.02               # cost per particle-time unit (confirmed from 2026-12-26/r3/lab-b/201: 1.64 = 1 + 0.02*8*4)
BUDGET = 120.0
N_RUNS = 18
SEED = 20261227
SPECIES = ["A", "B", "C"]

def layout(rng):
    """One close pair at ~1.5, six more particles at >= 1.5 from everything. Chamber margin 1.0 from walls."""
    for _ in range(100000):
        pts = []
        x0, y0 = rng.uniform(1.5, 8.5), rng.uniform(1.5, 8.5)
        pts.append([x0, y0])
        a = rng.uniform(0, 2 * math.pi)
        d = 1.5 + rng.uniform(0.0, 0.1)
        pts.append([x0 + d * math.cos(a), y0 + d * math.sin(a)])
        ok = all(1.0 <= p[0] <= 9.0 and 1.0 <= p[1] <= 9.0 for p in pts)
        tries = 0
        while ok and len(pts) < 8 and tries < 5000:
            tries += 1
            q = [rng.uniform(1.0, 9.0), rng.uniform(1.0, 9.0)]
            if all(math.dist(q, p) >= 1.5 for p in pts):
                pts.append(q)
        if len(pts) == 8:
            return pts
    raise RuntimeError("layout failed")

def velocities(rng, n):
    v = []
    for _ in range(n):
        s = rng.uniform(0.2, 1.0)
        th = rng.uniform(0, 2 * math.pi)
        v.append([round(s * math.cos(th), 4), round(s * math.sin(th), 4)])
    return v

def species(rng):
    sp = [rng.choice(SPECIES) for _ in range(8)]
    for s in SPECIES:               # guarantee all three species present
        if s not in sp:
            sp[rng.randrange(8)] = s
    return sp

rng = random.Random(SEED)
runs = []
for _ in range(N_RUNS):
    pts = layout(rng)
    vels = velocities(rng, 8)
    sp = species(rng)
    runs.append({"pos": [[round(c, 4) for c in p] for p in pts], "vel": vels, "sp": sp, "T": 30.0})
# repeat of run 1, truncated to T 10: determinism and noise check
runs.append({"pos": runs[0]["pos"], "vel": runs[0]["vel"], "sp": runs[0]["sp"], "T": 10.0, "repeat_of": 1})

total = 0.0
os.makedirs(os.path.join(OUT, "requests", "2026-12-27", "r3", "lab-b"), exist_ok=True)
summary = []
for i, r in enumerate(runs, start=1):
    n = 8
    cost = 1 + K * n * r["T"]
    total += cost
    minsep = min(math.dist(r["pos"][a], r["pos"][b]) for a in range(n) for b in range(a + 1, n))
    rid = f"2026-12-27/r3/lab-b/{i:03d}"
    if "repeat_of" in r:
        purpose = ("Determinism and noise check: exact repeat of 001 truncated to T 10. "
                   "If the simulator is deterministic, the difference from 001 over t <= 10 is tracker noise only.")
    else:
        purpose = ("Exam regime (grant): 8 moving mixed-species particles, nearest initial pair ~1.5, T 30. "
                   "Tests whether P-0055 (1 to 4 particles, separations 3.5 to 9) extends to the exam regime. "
                   "Out of P-0055 domain by design; scored post hoc in the notebook, not as a review.")
    req = {
        "request_id": rid, "lab": "lab-b", "account": "grant", "purpose": purpose,
        "setup": {
            "particles": [{"species": r["sp"][k], "pos": r["pos"][k], "vel": r["vel"][k]} for k in range(n)],
            "duration": r["T"], "sample_dt": 0.02,
        },
        "instruments": ["tracker", "census"],
    }
    with open(os.path.join(OUT, "requests", "2026-12-27", "r3", "lab-b", f"{i:03d}.json"), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
    summary.append((rid, "".join(r["sp"]), r["T"], round(minsep, 3), round(cost, 2)))

for s in summary:
    print(*s)
print("total cost", round(total, 2), "budget", BUDGET, "ok" if total <= BUDGET else "OVER")
