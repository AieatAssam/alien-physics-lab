"""Write lab-c round-3 requests for 2026-12-26 (reviews of P-0054, P-0055; research on moving attractive pairs).
Checks: positions in [0,10], P-0055 initial pair separations in [3.5, 9], cost = 1 + 0.02*n*T, samples <= 2000."""
import itertools, json, math, os, sys
root = sys.argv[1]
D = "out/requests/2026-12-26/r3/lab-c"
os.makedirs(os.path.join(root, D), exist_ok=True)
K = 0.02
def req(n, account, purpose, parts, T, dt, cites=None):
    for s in parts:
        assert all(0.0 <= c <= 10.0 for c in s["pos"]), s
    if cites is not None:
        for a, b in itertools.combinations(parts, 2):
            r = math.dist(a["pos"], b["pos"])
            assert 3.5 <= r <= 9.0, (n, r)
    assert T / dt <= 2000 and len(parts) <= 16
    obj = {"request_id": f"2026-12-26/r3/lab-c/{n:03d}", "lab": "lab-c", "account": account,
           "purpose": purpose, "setup": {"particles": parts, "duration": T, "sample_dt": dt},
           "instruments": ["tracker", "census"]}
    if cites: obj["cites_paper"] = cites
    cost = 1 + K * len(parts) * T
    with open(os.path.join(root, D, f"{n:03d}.json"), "w") as f:
        json.dump(obj, f, indent=2); f.write("\n")
    return cost
P = lambda s, x, y, vx, vy: {"species": s, "pos": [x, y], "vel": [vx, vy]}
rev = []
rev.append(req(1, "review", "Review of P-0054 (lab-a, single free particle, B/C, walls). Duration beyond the T 12 evidence: T 30, B, speed about 5.9, several wall bounces on both axes. Replicated if at least 3 in-domain runs have RMSE/L <= 0.024; falsified if all in-domain runs exceed 0.024.", [P("B", 0.3, 9.6, 4.5, -3.8)], 30, 0.02, "P-0054"))
rev.append(req(2, "review", "Review of P-0054: species C, T 30, speed about 6.1, starts at a corner, several bounces. Tests the C species at the duration edge the paper lists as untested.", [P("C", 9.7, 0.4, -5.2, 2.9)], 30, 0.02, "P-0054"))
rev.append(req(3, "review", "Review of P-0054: species B, slow (speed 0.36), T 30, so the particle crosses the chamber several times at low speed. Tests the long-duration claim at low speed.", [P("B", 4.0, 6.0, 0.3, -0.2)], 30, 0.02, "P-0054"))
rev.append(req(4, "review", "Review of P-0054: species C, speed about 5.7 from the centre-left, T 30. Checks wall reflection on the C species at high speed over long time.", [P("C", 2.0, 2.0, 4.6, 3.3)], 30, 0.02, "P-0054"))
rev.append(req(5, "review", "Review of P-0055 (lab-keystone, 1 to 4 particles, A/B/C, separations 3.5 to 9). Four-body mixed (A,B,C,C) on a 5-unit square, all moving, T 20. Multi-body moving run; the paper states multi-body runs with a pair at 3.5 to 5 are untested.", [P("A", 2.0, 2.0, 0.3, 0.2), P("B", 7.0, 2.0, -0.2, 0.3), P("C", 2.0, 7.0, 0.2, -0.3), P("C", 7.0, 7.0, -0.3, -0.2)], 20, 0.02, "P-0055"))
rev.append(req(6, "review", "Review of P-0055: three-body (A,B,C) with an A-B pair at separation 3.6 (inside the untested 3.5 to 5 band), all moving, T 15. Attractive A-B pair at the domain edge with a third particle.", [P("A", 3.0, 3.0, 0.1, 0.0), P("B", 6.6, 3.0, -0.1, 0.0), P("C", 4.8, 6.2, 0.0, -0.2)], 15, 0.02, "P-0055"))
rev.append(req(7, "review", "Review of P-0055: four-body mixed (B,B,A,C), all moving, pairs between 3.5 and 6, T 20. Two-species-heavy crowd at the separation edge with motion on every particle.", [P("B", 3.0, 3.0, 0.3, 0.1), P("B", 7.0, 3.5, -0.2, 0.2), P("A", 5.0, 7.0, 0.0, -0.3), P("C", 1.5, 6.5, 0.3, 0.0)], 20, 0.02, "P-0055"))
res = []
res.append(req(8, "research", "Speed scan for the moving attractive A-B pair (task plan step 3). A-B at separation 2.0, each moving 0.05 toward the other. Pre-registered: first C error above 0.010 falls in t 1.6 to 2.8. Falsified if C exceeds 0.010 before t 1.6 or never by t 2.8.", [P("A", 4.0, 5.0, 0.05, 0.0), P("B", 6.0, 5.0, -0.05, 0.0)], 3.0, 0.01))
res.append(req(9, "research", "Speed scan: A-B at separation 2.0, each moving 0.2 toward the other. Pre-registered: first C error above 0.010 falls in t 0.3 to 0.9. Falsified if outside that window.", [P("A", 4.0, 5.0, 0.2, 0.0), P("B", 6.0, 5.0, -0.2, 0.0)], 1.5, 0.01))
res.append(req(10, "research", "A-A same-species moving pair at separation 2.0, each moving 0.1 toward the other, to compare with A-B 002. Pre-registered: first C error above 0.010 falls in t 0.5 to 1.3. Falsified if outside that window.", [P("A", 4.0, 5.0, 0.1, 0.0), P("A", 6.0, 5.0, -0.1, 0.0)], 1.5, 0.01))
print("review cost", round(sum(rev), 2), "research cost", round(sum(res), 2))
