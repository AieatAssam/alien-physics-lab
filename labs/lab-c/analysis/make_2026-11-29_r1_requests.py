"""Generate lab-c round-1 requests for 2026-11-29 (grid-phase test of H-mech).

Design (pre-registered in NOTEBOOK before results):
- Two A particles at rest on y = 5.0, symmetric about x = 5.0, separation r0.
- Series A: sample_dt 0.003, r0 = 2.25 + 0.001*k, k = 0..7, T = 2.5, tracker.
  Each 0.001 step in r0 shifts the contact time by roughly 0.2 of a sample step,
  so k = 0..7 sweeps about 1.5 sample-step phases of contact.
- Series B: sample_dt 0.0045, r0 = 2.25 + 0.001*k, k = 0, 2, 4, 6, T = 2.5.

Predictions (written before results):
- Series A: all eight runs ejected (s05 about 4.0). Physics-smooth reading: s05 varies
  continuously in k with no adjacent-step jump above 0.3.
- Grid-phase reading (H-mech): an adjacent-step jump above 0.5 in s05, or a verdict flip,
  somewhere in k = 0..7.
- Series B: all four bound (s05 below 1.5). Any ejected run means the bound verdict at
  dt 0.0045 depends on phase.

Usage: python3 make_2026-11-29_r1_requests.py <repo_root>
"""
import json
import sys
from pathlib import Path

root = Path(sys.argv[1])
out_dir = root / "out" / "requests" / "2026-11-29" / "r1" / "lab-c"
out_dir.mkdir(parents=True, exist_ok=True)

L_CENTER = 5.0
Y = 5.0


def pair(r0):
    x1 = L_CENTER - r0 / 2.0
    x2 = L_CENTER + r0 / 2.0
    return [
        {"species": "A", "pos": [round(x1, 6), Y], "vel": [0.0, 0.0]},
        {"species": "A", "pos": [round(x2, 6), Y], "vel": [0.0, 0.0]},
    ]


plan = []
for k in range(8):
    r0 = round(2.25 + 0.001 * k, 6)
    plan.append((r0, 0.003, f"grid-phase series A, dt 0.003, k={k}, r0 {r0:.3f}, T 2.5, replicate-free phase probe"))
for k in (0, 2, 4, 6):
    r0 = round(2.25 + 0.001 * k, 6)
    plan.append((r0, 0.0045, f"grid-phase series B, dt 0.0045, k={k}, r0 {r0:.3f}, T 2.5, bound-verdict phase check"))

for i, (r0, dt, note) in enumerate(plan, start=1):
    rid = f"2026-11-29/r1/lab-c/{i:03d}"
    req = {
        "request_id": rid,
        "lab": "lab-c",
        "account": "research",
        "purpose": (
            f"{note}. A-A at rest, tracker only. Pre-registered in NOTEBOOK "
            "(grid-phase test of H-mech). Verdict on s05 = separation at contact + 0.5: "
            "ejected > 3, bound < 1.5."
        ),
        "setup": {
            "particles": [
                {"species": p["species"], "pos": p["pos"], "vel": p["vel"]} for p in pair(r0)
            ],
            "duration": 2.5,
            "sample_dt": dt,
        },
        "instruments": ["tracker"],
    }
    path = out_dir / f"{i:03d}.json"
    path.write_text(json.dumps(req, indent=2) + "\n")
    print(path.relative_to(root), rid, "r0", r0, "dt", dt)
