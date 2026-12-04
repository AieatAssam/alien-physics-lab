import json, math, os
OUT = "out/requests/2026-12-04/r2/lab-keystone"
os.makedirs(OUT, exist_ok=True)
S = 1 / math.sqrt(2)

def pair_h(x, y, r):
    return [[x, y], [x + r, y]]

def pair_d(x, y, r):
    return [[x, y], [x + r * S, y + r * S]]

def req(n, account, purpose, pts, extra=None):
    body = {
        "request_id": f"2026-12-04/r2/lab-keystone/{n:03d}",
        "lab": "lab-keystone",
        "account": account,
        "purpose": purpose,
        "setup": {
            "particles": [{"species": "B", "pos": p, "vel": [0.0, 0.0]} for p in pts],
            "duration": 0.3,
            "sample_dt": 0.00015,
        },
        "instruments": ["tracker"],
    }
    if extra:
        body.update(extra)
    with open(os.path.join(OUT, f"{n:03d}.json"), "w") as f:
        json.dump(body, f, indent=2)
        f.write("\n")

rev = {"cites_paper": "P-0042"}
REVP = ("Review of P-0042 (lab-vernier), edge of stated domain: B-B pair at rest, r0 {r}, T 0.3, tracker, "
        "{layout}. Tests the constant-K claim at its lower/upper edge (r0 0.95 and 1.05) and in a diagonal orientation.")
req(1, "review", REVP.format(r="0.95", layout="horizontal at (4.0, 5.0)"), pair_h(4.0, 5.0, 0.95), rev)
req(2, "review", REVP.format(r="1.05", layout="horizontal at (5.0, 3.0)"), pair_h(5.0, 3.0, 1.05), rev)
req(3, "review", REVP.format(r="0.95", layout="diagonal from (2.0, 7.0)"), pair_d(2.0, 7.0, 0.95), rev)
RESP = ("Research (lab-keystone): edge-of-domain B-B pair for a per-run K fit of P-0042 (not a review run). "
        "B at rest, T 0.3, tracker, {r}, {layout}.")
req(4, "research", RESP.format(r="r0 0.95", layout="vertical from (8.0, 2.0)"), [[8.0, 2.0], [8.0, 2.95]])
req(5, "research", RESP.format(r="r0 1.05", layout="diagonal from (7.0, 3.0)"), pair_d(7.0, 3.0, 1.05))
print("written")
