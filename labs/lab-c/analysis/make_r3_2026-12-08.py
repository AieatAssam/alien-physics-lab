# Generator for 2026-12-08/r3/lab-c 001-008 (research account, round 3).
# Predictions are written to predictions_r3_2026-12-08.json BEFORE these requests are filed.
import json, os, copy
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT_REQ = os.path.join(ROOT, "out/requests/2026-12-08/r3/lab-c")
TEMPL = os.path.join(ROOT, "requests/2026-12-08/r2/lab-c")
os.makedirs(OUT_REQ, exist_ok=True)

def tmpl(n):
    return json.load(open(os.path.join(TEMPL, f"{n:03d}.json")))

def pair_diag(c, d, sp):
    h = d / (2 * 2 ** 0.5)
    return [(sp[0], [round(c - h, 4), round(c - h, 4)], [0.0, 0.0]),
            (sp[1], [round(c + h, 4), round(c + h, 4)], [0.0, 0.0])]

def mk(idx, purpose, particles, T, dt):
    req = {
        "request_id": f"2026-12-08/r3/lab-c/{idx:03d}",
        "lab": "lab-c",
        "account": "research",
        "purpose": purpose,
        "setup": {
            "particles": [{"species": s, "pos": p, "vel": v} for s, p, v in particles],
            "duration": T,
            "sample_dt": dt,
        },
        "instruments": ["tracker"],
    }
    return req

reqs = []
# 001: A-B diagonal pair at sep 2.0 (same as round-1 003), plus a far C at (1,9) ~5.6 from the pair centre.
p = pair_diag(5.0, 2.0, ["A", "B"]) + [("C", [1.0, 9.0], [0.0, 0.0])]
reqs.append(mk(1, "A-B diagonal sep 2.0 centre (5,5), rest, with a far C at (1,9): does a distant third particle change the A-B post-contact overshoot (round-1 pure A-B gave max 11.93 by T4).", p, 4.0, 0.01))

# 002: the round-2 triangle (005 setup) extended to T 10: mixed crowd long window.
t5 = tmpl(5)
r = copy.deepcopy(t5)
r["request_id"] = "2026-12-08/r3/lab-c/002"
r["purpose"] = "Round-2 A,B,C triangle (side 2, rest) extended to T 10 at dt 0.05: does the mixed crowd stay bounded or separate to walls over 10 units."
r["setup"]["duration"] = 10.0
r["setup"]["sample_dt"] = 0.05
reqs.append(r)

# 003: B-B diagonal sep 3.0 at T 10 (round-2 004 reached 7.20 at T4 and was still rising).
t4 = tmpl(4)
r = copy.deepcopy(t4)
r["request_id"] = "2026-12-08/r3/lab-c/003"
r["purpose"] = "B-B diagonal sep 3.0 centre (5,5), rest, extended to T 10 at dt 0.05: is the B-B max separation box-limited, and when does it peak."
r["setup"]["duration"] = 10.0
r["setup"]["sample_dt"] = 0.05
reqs.append(r)

# 004-005: close-start pairs at sep 0.8 (exam regime 'often less than 1 unit apart').
reqs.append(mk(4, "A-A diagonal sep 0.8 centre (5,5), rest, T4: close-start contact and post-contact overshoot below the 1-unit exam regime.", pair_diag(5.0, 0.8, ["A", "A"]), 4.0, 0.01))
reqs.append(mk(5, "A-B diagonal sep 0.8 centre (5,5), rest, T4: close-start mixed pair.", pair_diag(5.0, 0.8, ["A", "B"]), 4.0, 0.01))

# 006: four-particle mixed crowd, square side 1.5 (A,B,A,B), rest, T4.
p = [("A", [4.0, 4.0], [0.0, 0.0]), ("B", [5.5, 4.0], [0.0, 0.0]),
     ("A", [4.0, 5.5], [0.0, 0.0]), ("B", [5.5, 5.5], [0.0, 0.0])]
reqs.append(mk(6, "Four-particle mixed square (A,B,A,B) side 1.5 at rest, T4: crowd contact order and whether any pair flies apart before the others.", p, 4.0, 0.01))

# 007: C-C diagonal sep 0.8 (species-specific close-start check).
reqs.append(mk(7, "C-C diagonal sep 0.8 centre (5,5), rest, T4: does C-C close-start behave like A-A.", pair_diag(5.0, 0.8, ["C", "C"]), 4.0, 0.01))

# 008: A-C diagonal sep 0.8 (repulsive at close start).
reqs.append(mk(8, "A-C diagonal sep 0.8 centre (5,5), rest, T4: repulsive pair at close start; no contact expected.", pair_diag(5.0, 0.8, ["A", "C"]), 4.0, 0.01))

for r in reqs:
    path = os.path.join(OUT_REQ, r["request_id"].split("/")[-1] + ".json")
    with open(path, "w") as f:
        json.dump(r, f, indent=2)
    s = r["setup"]
    k = 0.02
    cost = 1 + k * len(s["particles"]) * s["duration"]
    print(path, len(s["particles"]), s["duration"], round(cost, 3))
