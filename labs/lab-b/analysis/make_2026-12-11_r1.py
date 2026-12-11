"""Generate lab-b round-1 2026-12-11 requests and lawlib pre-run predictions.

Research (account research): A-A, C-C, A-B circular pairs at r0 5 and 8.5 (T30); mixed crowds.
Review (account review, cites P-0047): A-C pairs inside P-0047's domain (2 particles, sep in [4,7]).
Run: python3 -I make_2026-12-11_r1.py <repo_root>
"""
import sys, os, json, math
root = sys.argv[1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lawlib

DATE, ROUND, LAB = "2026-12-11", "r1", "lab-b"
OUT = os.path.join(root, "out/requests", DATE, ROUND, LAB)
os.makedirs(OUT, exist_ok=True)


def circ_pair(sa, sb, r0, cx=5.0, cy=5.0):
    """Circular (attractive) pair along x through (cx, cy); velocities perpendicular, zero COM drift."""
    F = lawlib.Q[sa] * lawlib.Q[sb] * lawlib.K(r0) / r0 ** lawlib.P
    mu = lawlib.M[sa] * lawlib.M[sb] / (lawlib.M[sa] + lawlib.M[sb])
    vrel = math.sqrt(abs(F) * r0 / mu)
    vA = vrel * lawlib.M[sb] / (lawlib.M[sa] + lawlib.M[sb])
    vB = vrel * lawlib.M[sa] / (lawlib.M[sa] + lawlib.M[sb])
    return [
        {"species": sa, "pos": [cx - r0 / 2, cy], "vel": [0.0, -vA]},
        {"species": sb, "pos": [cx + r0 / 2, cy], "vel": [0.0, vB]},
    ]


def P(sp, x, y, vx, vy):
    return {"species": sp, "pos": [x, y], "vel": [vx, vy]}


research = []  # (purpose, particles, T)
research.append(("A-A circular pair r0=5, T30: scale check of the A self-term at a second radius. "
                 "If 2026-12-10/r3/001 (r0=7, drift 0.086, best fit 1.5% weaker K) is a pure amplitude error, "
                 "this run should also fit at the same scale; a different best scale or shape points to the exponent.",
                 circ_pair("A", "A", 5.0), 30.0))
research.append(("A-A circular pair r0=8.5, T30: second radius on the far side, same question as 001.",
                 circ_pair("A", "A", 8.5), 30.0))
research.append(("C-C circular pair r0=5, T30: C self-term at a second radius (r3/002 at r0=7 drifted 0.154).",
                 circ_pair("C", "C", 5.0), 30.0))
research.append(("C-C circular pair r0=8.5, T30: C self-term far side; tests whether the r0=7 failure is radial.",
                 circ_pair("C", "C", 8.5), 30.0))
research.append(("A-B circular pair r0=5, T30: mixed-pair long-run test at the inner radius (r3/003 at r0=7 drifted 0.015).",
                 circ_pair("A", "B", 5.0), 30.0))
research.append(("A-B circular pair r0=8.5, T30: mixed-pair long-run test at the outer radius.",
                 circ_pair("A", "B", 8.5), 30.0))
# free-fall tests from rest at separation 6 (pre-contact window; lawlib: A-A reaches 2.5 at t=3.7, C-C at 4.8, A-B at 4.8)
def rest_pair(sa, sb, r0=6.0, cx=5.0, cy=5.0):
    return [P(sa, cx - r0 / 2, cy, 0.0, 0.0), P(sb, cx + r0 / 2, cy, 0.0, 0.0)]
research.append(("A-A free fall from rest at separation 6, T4: pre-contact like-species attraction test. "
                 "lawlib predicts the pair reaches separation 2.5 at t=3.7; the run measures K_AA directly, not via orbit phase.",
                 rest_pair("A", "A"), 4.0))
research.append(("C-C free fall from rest at separation 6, T5: pre-contact C-C attraction test (lawlib reaches 2.5 at t=4.8).",
                 rest_pair("C", "C"), 5.0))
research.append(("A-B free fall from rest at separation 6, T4: pre-contact mixed attraction test (lawlib reaches 2.5 at t=4.8).",
                 rest_pair("A", "B"), 4.0))
research.append(("Mixed three-particle free fall: A, B, C triangle of side 6 at rest, T4. Pre-contact test of the full "
                 "pairwise sum (lawlib: A-B closes to 4.48, A-C and B-C stay at 6.0).",
                 [P("A", 5.0, 5.0 + 2 * 6 * math.sqrt(3) / 2 / 3, 0.0, 0.0),
                  P("B", 2.0, 5.0 - 6 * math.sqrt(3) / 2 / 3, 0.0, 0.0),
                  P("C", 8.0, 5.0 - 6 * math.sqrt(3) / 2 / 3, 0.0, 0.0)], 4.0))

# review runs against P-0047 (A-C, 2 particles, initial separation in [4, 7])
review = []
review.append(("P-0047 check: A-C pair, sep 4.5, tangential opposite velocities 0.6, T30 (moving, long duration).",
               [P("A", 2.75, 3.0, 0.0, 0.6), P("C", 7.25, 3.0, 0.0, -0.6)], 30.0))
review.append(("P-0047 check: A-C pair, sep 5.5, approaching at 0.5 each, T30 (moving toward each other).",
               [P("A", 2.25, 5.0, 0.5, 0.0), P("C", 7.75, 5.0, -0.5, 0.0)], 30.0))
review.append(("P-0047 check: A-C pair at the upper edge, sep 7.0, tangential opposite 0.7, T30.",
               [P("A", 1.5, 2.0, 0.0, 0.7), P("C", 8.5, 2.0, 0.0, -0.7)], 30.0))
review.append(("P-0047 check: A-C pair at the lower edge, sep 4.05, at rest, T30 (repulsion, walls).",
               [P("A", 3.0, 7.0, 0.0, 0.0), P("C", 7.05, 7.0, 0.0, 0.0)], 30.0))
review.append(("P-0047 check: A-C pair sep 6.0, A moving at 1.0 toward C at rest, T30.",
               [P("A", 2.0, 5.0, 1.0, 0.0), P("C", 8.0, 5.0, 0.0, 0.0)], 30.0))
review.append(("P-0047 close-approach check: A-C head-on from sep 4.2 at speed 1.5 each, T10. P-0047 predicts "
               "closest approach near 2.0; the judge counts it because its initial separation is in domain.",
               [P("A", 2.9, 4.0, 1.5, 0.0), P("C", 7.1, 4.0, -1.5, 0.0)], 10.0))
review.append(("P-0047 check: A-C co-moving pair sep 5.0, velocity (0.8, -0.2) each, T30 (moving, not approaching).",
               [P("A", 2.0, 8.0, 0.8, -0.2), P("C", 7.0, 8.0, 0.8, -0.2)], 30.0))

SAMPLE_DT = 0.05
K_COST = 0.02
reqs = []
n = 0
for purpose, parts, T in research:
    n += 1
    reqs.append(("research", n, purpose, parts, T))
for purpose, parts, T in review:
    n += 1
    reqs.append(("review", n, purpose, parts, T))

summary = []
for acct, idx, purpose, parts, T in reqs:
    rid = "%s/%s/%s/%03d" % (DATE, ROUND, LAB, idx)
    d = {
        "request_id": rid, "lab": LAB, "account": acct, "purpose": purpose[:500],
        "setup": {"particles": parts, "duration": T, "sample_dt": SAMPLE_DT},
        "instruments": ["tracker"],
    }
    if acct == "review":
        d["cites_paper"] = "P-0047"
    with open(os.path.join(OUT, "%03d.json" % idx), "w") as f:
        json.dump(d, f, indent=2)
    cost = 1 + K_COST * len(parts) * T
    # pre-run prediction: lawlib (A-C domain check via separation for review)
    pos0 = [p["pos"] for p in parts]; vel0 = [p["vel"] for p in parts]; sp = [p["species"] for p in parts]
    seps0 = [math.dist(pos0[i], pos0[j]) for i in range(len(pos0)) for j in range(i + 1, len(pos0))]
    times = [round(i * SAMPLE_DT, 9) for i in range(int(round(T / SAMPLE_DT)) + 1)]
    pred = lawlib.simulate(pos0, vel0, sp, times)
    mind = min(math.dist(a, b) for s in pred for i, a in enumerate(s) for b in s[i + 1:])
    summary.append((rid, acct, len(parts), T, round(cost, 2), round(min(seps0), 2), round(mind, 2)))

for row in summary:
    print(*row)
print("research cost:", round(sum(r[4] for r in summary if r[1] == "research"), 2),
      "review cost:", round(sum(r[4] for r in summary if r[1] == "review"), 2))
