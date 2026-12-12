# Round 3 (2026-12-12) requests for lab-b: pre-registered lawlib predictions.
# Usage: python3 -I make_r3_2026-12-12.py <dir containing lawlib.py> <repo out dir>
import sys, json, math, os
sys.path.insert(0, sys.argv[1])
import lawlib
OUT = sys.argv[2]
DT = 0.05

def particles(spec):
    return [{"species": s, "pos": list(map(float, p)), "vel": list(map(float, v))} for s, p, v in spec]

def swirl(p, c, s):
    dx, dy = p[0] - c[0], p[1] - c[1]
    r = math.hypot(dx, dy)
    return [-s * dy / r, s * dx / r]

grid = [[1.0, 1.0], [4.5, 1.0], [8.0, 1.0], [1.0, 4.5], [8.0, 4.5], [1.0, 8.0], [4.5, 8.0], [8.0, 8.0]]
gsp = ["A", "B", "C", "A", "B", "C", "A", "B"]
c_grid = (4.5, 4.5)

designs = [
    ("001", "8 particles, all species, grid spacing 3.5 at rest; short-time many-body pair-sum test (pre-contact through t 1.0).",
     [(s, p, [0.0, 0.0]) for s, p in zip(gsp, grid)], 1.5),
    ("002", "8 particles, all species, same grid with swirl 0.2 about the centre; moving many-body test to t 3.",
     [(s, p, [v * 0.2 / 1.0 for v in swirl(p, c_grid, 1.0)]) for s, p in zip(gsp, grid)], 3.0),
    ("003", "4 mixed particles (A,B,C,A) on a side-6 square at rest; four-body pre-contact test to t 5.",
     [(s, p, [0.0, 0.0]) for s, p in zip(["A", "B", "C", "A"], [[2, 2], [8, 2], [8, 8], [2, 8]])], 5.0),
    ("004", "C-C pair at separation 8.5 on a rotating (tangential 0.3) configuration; like-species far-range moving test to t 10.",
     [("C", [0.75, 5.0], [0.0, -0.3]), ("C", [9.25, 5.0], [0.0, 0.3])], 10.0),
]

summary = []
for num, purpose, spec, T in designs:
    pos0 = [p for _, p, _ in spec]; vel0 = [v for _, _, v in spec]; sp = [s for s, _, _ in spec]
    n = len(spec)
    times = [round(k * DT, 10) for k in range(int(round(T / DT)) + 1)]
    pred = lawlib.simulate(pos0, vel0, sp, times)
    ms, first25, first10 = 1e9, None, None
    for t, P in zip(times, pred):
        for i in range(n):
            for j in range(i + 1, n):
                d = math.dist(P[i], P[j])
                ms = min(ms, d)
                if first25 is None and d < 2.5: first25 = t
                if first10 is None and d < 1.0: first10 = t
    cost = 1 + 0.02 * n * T
    req = {
        "request_id": f"2026-12-12/r3/lab-b/{num}",
        "lab": "lab-b",
        "account": "research",
        "purpose": purpose,
        "setup": {"particles": particles(spec), "duration": T, "sample_dt": DT},
        "instruments": ["tracker", "census"],
    }
    with open(os.path.join(OUT, f"{num}.json"), "w") as f:
        json.dump(req, f, indent=2)
    summary.append({"id": num, "n": n, "T": T, "cost": round(cost, 2), "pred_min_sep": round(ms, 3),
                    "first_below_2.5": first25, "first_below_1.0": first10})
print(json.dumps(summary, indent=1))
json.dump(summary, open(os.path.join(OUT, "..", "..", "..", "..", "..", "labs", "lab-b", "analysis", "prereg_r3_2026-12-12.json"), "w"), indent=1)
