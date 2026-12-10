"""Round-1 requests (2026-12-10), lab-vernier. Writes out/requests/2026-12-10/r1/lab-vernier/NNN.json.
Research account (tracker, T 30, sample_dt 0.015 = 30/2000):
  001-008 two-body long-duration tests (is the table pair law still valid at T 30, separations 3.5-6?)
  009-010 four-body mixed crowd at spacing 4 (at rest and co-moving), T 30.
Review account, cites P-0045 (lab-a, B-B pair law at separation 7-8.5 to T 30; reviewed against its claim domain):
  011-016 in-domain B-B pairs, T 30: eccentric, circular and oriented cases at separations 7.1-8.45.
Costs: cost = 1 + 0.02 * particles * duration (k = 0.02, confirmed by 2026-11-30/r3 002, 007)."""
import json, math, os

OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-10/r1/lab-vernier"
os.makedirs(OUT, exist_ok=True)
DT30 = 0.015  # 30 / 2000


def P(sp, x, y, vx=0.0, vy=0.0):
    return {"species": sp, "pos": [x, y], "vel": [vx, vy]}


def pair_h(sp1, sp2, r, vt=0.0, c=(5.0, 5.0)):
    """Horizontal pair centred at c, separation r, tangential velocities +-vt (vertical)."""
    x1, x2 = c[0] - r / 2, c[0] + r / 2
    return [P(sp1, x1, c[1], 0.0, -vt), P(sp2, x2, c[1], 0.0, vt)]


reqs = []
# research batch
reqs.append(("two-body AB at rest, separation 6.0, T 30: does the table pair law hold to exam durations at r 6?", "research", pair_h("A", "B", 6.0), 30.0))
reqs.append(("two-body AA at rest, separation 6.0, T 30: same-species long-duration pair law at r 6.", "research", pair_h("A", "A", 6.0), 30.0))
reqs.append(("two-body CC at rest, separation 6.0, T 30: C-C long-duration pair law at r 6.", "research", pair_h("C", "C", 6.0), 30.0))
reqs.append(("two-body BB at rest, separation 6.0, T 30: B-B pair law below the P-0045 domain (r 6).", "research", pair_h("B", "B", 6.0), 30.0))
reqs.append(("two-body AB at rest, separation 3.5, T 30: collapse threshold for the attractive A-B pair.", "research", pair_h("A", "B", 3.5), 30.0))
reqs.append(("two-body AA at rest, separation 3.5, T 30: collapse threshold for the attractive A-A pair.", "research", pair_h("A", "A", 3.5), 30.0))
reqs.append(("two-body BC at rest, separation 6.0, T 30: repulsive B-C pair with wall bounces.", "research", pair_h("B", "C", 6.0), 30.0))
reqs.append(("two-body AB moving, separation 6.0, tangential +-0.3, T 30: moving versus at-rest 001 at long duration.", "research", pair_h("A", "B", 6.0, vt=0.3), 30.0))
crowd_pos = [(3.0, 3.0, "A"), (7.0, 3.0, "B"), (3.0, 7.0, "C"), (7.0, 7.0, "A")]
reqs.append(("four-body mixed A,B,C,A square at spacing 4, at rest, T 30: additivity of the pair sum over a crowd at long duration.",
             "research", [P(s, x, y) for x, y, s in crowd_pos], 30.0))
reqs.append(("four-body mixed A,B,C,A square at spacing 4, co-moving (0.3, 0), T 30: moving crowd at long duration, same layout as 009.",
             "research", [P(s, x, y, 0.3, 0.0) for x, y, s in crowd_pos], 30.0))
# review batch (cites P-0045): in-domain B-B pairs, separations 7.1-8.45 (initial), T 30
rev = [
    ("Review of P-0045 (lab-a). B-B pair, separation 7.1, eccentric outward (tangential 1.25 x circular speed, about 0.47), horizontal, T 30. In domain: N 2, species B, r0 7.1 in [7.0, 8.5].",
     pair_h("B", "B", 7.1, vt=0.47)),
    ("Review of P-0045 (lab-a). B-B pair, separation 8.4, eccentric inward (0.75 x circular speed, about 0.22), horizontal, T 30. In domain: N 2, species B, r0 8.4.",
     pair_h("B", "B", 8.4, vt=0.22)),
    ("Review of P-0045 (lab-a). B-B pair, separation 8.0, circular (tangential 0.32), horizontal, T 30. Paper claims circular at 7 and 8.5 at T 30 only, so 8.0 is an interpolation test. In domain.",
     pair_h("B", "B", 8.0, vt=0.32)),
    ("Review of P-0045 (lab-a). B-B pair, separation 7.5, tangential 1.1 x circular (0.38), horizontal, T 30. Eccentric at T 30 inside the claim's edge. In domain.",
     pair_h("B", "B", 7.5, vt=0.38)),
    ("Review of P-0045 (lab-a). B-B pair, separation 8.45 on the diagonal (orientation test), tangential 0.37 perpendicular to the separation, T 30. In domain.",
     [P("B", 5 - 4.225 / math.sqrt(2), 5 - 4.225 / math.sqrt(2), 0.37 / math.sqrt(2), -0.37 / math.sqrt(2)),
      P("B", 5 + 4.225 / math.sqrt(2), 5 + 4.225 / math.sqrt(2), -0.37 / math.sqrt(2), 0.37 / math.sqrt(2))]),
    ("Review of P-0045 (lab-a). B-B pair, separation 7.8, vertical orientation, tangential 0.35 along x, T 30. In domain; checks orientation at T 30.",
     [P("B", 5.0, 5 - 3.9, 0.35, 0.0), P("B", 5.0, 5 + 3.9, -0.35, 0.0)]),
]
for purpose, parts in rev:
    reqs.append((purpose, "review", parts, 30.0))

total = {"research": 0.0, "review": 0.0}
for k, (purpose, account, parts, T) in enumerate(reqs, start=1):
    req = {
        "request_id": f"2026-12-10/r1/lab-vernier/{k:03d}",
        "lab": "lab-vernier",
        "account": account,
        "purpose": purpose[:500],
        "setup": {"particles": parts, "duration": T, "sample_dt": DT30},
        "instruments": ["tracker"],
    }
    if account == "review":
        req["cites_paper"] = "P-0045"
    with open(os.path.join(OUT, f"{k:03d}.json"), "w") as f:
        json.dump(req, f, indent=2)
    cost = 1 + 0.02 * len(parts) * T
    total[account] += cost
    print(f"{k:03d} {account:8s} n={len(parts)} T={T} cost={cost:.2f}")
print({a: round(v, 2) for a, v in total.items()})
