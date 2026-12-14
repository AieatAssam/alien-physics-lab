# Writes lab-c round-3 requests for 2026-12-14 (research account, last round of the day).
# Design: test the pair-summed P-0036 law with the short-range multiplier (H-sr-scale) in
# multi-body, mixed-species, moving setups with no contact planned (min separation >= 1.5),
# plus one long A-C pair test at r 3.3 (H-AC-separation, T30).
# Usage: python3 write_requests_r3_2026-12-14.py <repo_root>
import json, math, os, sys

root = sys.argv[1]
out_dir = os.path.join(root, "out/requests/2026-12-14/r3/lab-c")
os.makedirs(out_dir, exist_ok=True)
K_COST = 0.02  # fixed by round-1 result costs (cost = 1 + k * n * T)
L = 10.0


def part(sp, pos, vel):
    return {"species": sp, "pos": pos, "vel": vel}


REQS = [
    ("001",
     "A-C repulsive pair at rest, r 3.3 at (3.35,5)/(6.65,5), T30. Tests late-time drift at r 3.3 "
     "(H-AC-separation): 2026-12-13 r3 004 (A-C r 4.5 at rest) held to T30, 011 (A-C r 3.34, speed 0.3) drifted from t 15. "
     "Falsifier: P-0036 with short-range multiplier F_exp gives full RMSE/L above 0.012 on this run.",
     [part("A", [3.35, 5.0], [0.0, 0.0]), part("C", [6.65, 5.0], [0.0, 0.0])], 30.0, 0.015),
    ("002",
     "Three mixed particles (A, B, C), all pairs >= 3.4 apart, moving 0.3 each, T10. Multi-body check of the pair-summed law "
     "without contact. Falsifier: pair-summed F_exp law full RMSE/L above 0.012 over t<=10.",
     [part("A", [1.5, 2.0], [0.3, 0.0]), part("B", [5.0, 2.0], [0.0, 0.3]), part("C", [3.2, 6.8], [0.0, 0.0])], 10.0, 0.01),
    ("003",
     "Four mixed particles (A, B, C, B), pair separations 3 to 5, moving 0.4, T20. Mixed-species crowd of four with "
     "repulsive A-C and B-C pairs and attractive A-B and B-B pairs. Falsifier: F_exp full RMSE/L above 0.012 over t<=20.",
     [part("A", [2.0, 2.0], [0.4, 0.0]), part("B", [5.0, 2.0], [0.0, 0.4]),
      part("C", [2.0, 5.0], [0.0, -0.4]), part("B", [5.5, 5.5], [-0.3, 0.0])], 20.0, 0.01),
    ("004",
     "Eight mixed particles on a 4x2 grid, spacing 2.5 in x and 5 in y, rows counter-streaming at 0.2, T30. Exam-size crowd "
     "with no planned contact (min initial sep 2.5). Falsifier: F_exp full RMSE/L above 0.012 over t<=30.",
     [part("A", [1.25, 2.5], [0.2, 0.0]), part("B", [3.75, 2.5], [0.2, 0.0]),
      part("C", [6.25, 2.5], [0.2, 0.0]), part("A", [8.75, 2.5], [0.2, 0.0]),
      part("B", [1.25, 7.5], [-0.2, 0.0]), part("C", [3.75, 7.5], [-0.2, 0.0]),
      part("A", [6.25, 7.5], [-0.2, 0.0]), part("B", [8.75, 7.5], [-0.2, 0.0])], 30.0, 0.015),
    ("005",
     "Eight mixed particles in two rows of four, spacing 1.6 within a row and 3.0 between rows, rows moving 0.2 toward each "
     "other, T15. Moderate-separation crowd (min initial sep 1.6, short-range multiplier active). "
     "Falsifier: F_exp full RMSE/L above 0.012 over t<=15 for the run's pre-contact window.",
     [part("A", [3.0, 3.0], [0.0, 0.2]), part("B", [4.6, 3.0], [0.0, 0.2]),
      part("C", [6.2, 3.0], [0.0, 0.2]), part("A", [7.8, 3.0], [0.0, 0.2]),
      part("C", [3.0, 6.0], [0.0, -0.2]), part("B", [4.6, 6.0], [0.0, -0.2]),
      part("A", [6.2, 6.0], [0.0, -0.2]), part("C", [7.8, 6.0], [0.0, -0.2])], 15.0, 0.01),
    ("006",
     "Six mixed particles on a 3x2 grid, spacing 2.5 in x and 3.5 in y, rows counter-streaming at 0.3, T30. "
     "Tests whether a sparse six-body crowd keeps the pair-summed law over 30 time units. Falsifier: F_exp full RMSE/L "
     "above 0.012 over t<=30.",
     [part("A", [2.0, 3.0], [0.3, 0.0]), part("C", [4.5, 3.0], [0.3, 0.0]), part("B", [7.0, 3.0], [0.3, 0.0]),
      part("C", [2.0, 6.5], [-0.3, 0.0]), part("B", [4.5, 6.5], [-0.3, 0.0]), part("A", [7.0, 6.5], [-0.3, 0.0])],
     30.0, 0.015),
]

total = 0.0
for num, purpose, parts, T, dt in REQS:
    assert len(purpose) <= 500, num
    n = len(parts)
    assert 1 <= n <= 16
    assert T / dt <= 2000 + 1e-9, (num, T / dt)
    for p in parts:
        assert all(0.0 <= c <= L for c in p["pos"]), (num, p["pos"])
    mind = min(math.dist(parts[i]["pos"], parts[j]["pos"]) for i in range(n) for j in range(i + 1, n))
    cost = 1 + K_COST * n * T
    total += cost
    req = {
        "request_id": f"2026-12-14/r3/lab-c/{num}",
        "lab": "lab-c",
        "account": "research",
        "purpose": purpose,
        "setup": {"particles": parts, "duration": T, "sample_dt": dt},
        "instruments": ["tracker"],
    }
    with open(os.path.join(out_dir, num + ".json"), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
    print(f"{num}: n={n} T={T} dt={dt} min_init_sep={mind:.2f} est_cost={cost:.2f}")
print(f"wrote {len(REQS)} requests, estimated total {total:.2f} credits (research allowance remaining 31.6)")
