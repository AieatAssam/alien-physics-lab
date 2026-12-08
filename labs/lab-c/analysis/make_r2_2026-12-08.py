# Round-2 (2026-12-08) research requests for lab-c. Written before any round-2 data.
import json, math, os
ROOT = os.path.join(os.environ.get("OUT", "out"), "requests", "2026-12-08", "r2", "lab-c")
os.makedirs(ROOT, exist_ok=True)
s2 = math.sqrt(2)
def diag(c, sep, sp1, sp2):
    o = sep / (2 * s2)
    return [{"species": sp1, "pos": [round(c[0]-o, 4), round(c[1]-o, 4)], "vel": [0.0, 0.0]},
            {"species": sp2, "pos": [round(c[0]+o, 4), round(c[1]+o, 4)], "vel": [0.0, 0.0]}]
reqs = [
 ("001", "H-energy magnitude vs start sep: A-A wall-free diagonal at sep 1.5 (r1 001 used sep 2.0 -> over-init +12.1). Rest, T 4. Predicts post-contact max sep >= 3.0.",
  {"particles": diag((5, 5), 1.5, "A", "A"), "duration": 4.0, "sample_dt": 0.01}),
 ("002", "H-energy magnitude vs start sep: A-A wall-free diagonal at sep 2.5, rest, T 4. Compare with sep 1.5 (001) and sep 2.0 (r1 001).",
  {"particles": diag((5, 5), 2.5, "A", "A"), "duration": 4.0, "sample_dt": 0.01}),
 ("003", "Species check: C-C wall-free diagonal at sep 2.0, rest, T 4. C-C is same-sign (attractive by our P-0036 charges). Tests whether overshoot appears for C.",
  {"particles": diag((5, 5), 2.0, "C", "C"), "duration": 4.0, "sample_dt": 0.01}),
 ("004", "Species magnitude: B-B wall-free diagonal at sep 3.0, rest, T 4. Round-1 B-B at sep 2.0 gave over-init +1.08 only; this tests whether B-B overshoot grows with start sep.",
  {"particles": diag((5, 5), 3.0, "B", "B"), "duration": 4.0, "sample_dt": 0.01}),
 ("005", "Third particle: A, B, C equilateral-ish triangle, sides 2.0 (A(4,4.5) B(6,4.5) C(5,6.232)), at rest, T 4. Tests whether the pair overshoot survives a repulsive third particle (A-C, B-C repulsive by P-0036).",
  {"particles": [{"species": "A", "pos": [4.0, 4.5], "vel": [0.0, 0.0]},
                 {"species": "B", "pos": [6.0, 4.5], "vel": [0.0, 0.0]},
                 {"species": "C", "pos": [5.0, 6.232], "vel": [0.0, 0.0]}],
   "duration": 4.0, "sample_dt": 0.01}),
 ("006", "Long window: A-A wall-free diagonal at sep 2.0, rest, T 10, sample 0.05. Does the pair keep oscillating through contact (bounded) or escape to the walls? Replicate of r1 001 to T 10.",
  {"particles": diag((5, 5), 2.0, "A", "A"), "duration": 10.0, "sample_dt": 0.05}),
 ("007", "Isotropy/position replicate: A-A diagonal at sep 1.5 centred (4,6) instead of (5,5). Compare with 001 for wall and centre dependence.",
  {"particles": diag((4, 6), 1.5, "A", "A"), "duration": 4.0, "sample_dt": 0.01}),
 ("008", "Negative control: A-C repulsive diagonal at sep 2.0, rest, T 4. Repulsive pairs should separate monotonically and not overshoot their start (no contact expected).",
  {"particles": diag((5, 5), 2.0, "A", "C"), "duration": 4.0, "sample_dt": 0.01}),
]
for n, purpose, setup in reqs:
    rid = f"2026-12-08/r2/lab-c/{n}"
    body = {"request_id": rid, "lab": "lab-c", "account": "research", "purpose": purpose,
            "setup": {"particles": [dict(p, pos=[round(x, 4) for x in p["pos"]]) for p in setup["particles"]],
                      "duration": setup["duration"], "sample_dt": setup["sample_dt"]},
            "instruments": ["tracker", "census"]}
    cost = 1 + 0.02 * len(setup["particles"]) * setup["duration"]
    body["_est_cost"] = round(cost, 2)
    with open(os.path.join(ROOT, n + ".json"), "w") as f:
        json.dump({k: v for k, v in body.items() if k != "_est_cost"}, f, indent=2)
    print(n, "est cost", round(cost, 2))
print("total", round(sum(1 + 0.02*len(s["particles"])*s["duration"] for _, _, s in reqs), 2))
