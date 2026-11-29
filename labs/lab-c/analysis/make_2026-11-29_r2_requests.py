"""Round-2 replicate requests (lab-c, 2026-11-29), pre-registered in NOTEBOOK before results.

Identical inputs to 2026-11-29/r1/lab-c/009 (dt 0.0045) and r1/001 (dt 0.003):
two A at rest at (3.875, 5.0) and (6.125, 5.0), r0 2.25, T 2.5, tracker only, research account.
- 001-003: dt 0.0045 (3 new replicates; with 003, 004 and r1 009 this makes six).
- 004-005: dt 0.003 (2 new replicates; with r3 001/002 and r1 001 this makes five).
Cost 1 + 0.02 * 2 * 2.5 = 1.10 each.
Usage: python3 -I make_2026-11-29_r2_requests.py <repo_root>
"""
import json, re, sys
from pathlib import Path

root = Path(sys.argv[1])
out_dir = root / "out" / "requests" / "2026-11-29" / "r2" / "lab-c"
out_dir.mkdir(parents=True, exist_ok=True)

PARTICLES = [
    {"species": "A", "pos": [3.875, 5.0], "vel": [0.0, 0.0]},
    {"species": "A", "pos": [6.125, 5.0], "vel": [0.0, 0.0]},
]
plan = [(0.0045, "dt 0.0045 replicate of identical starts (dt 0.0045 divergence test)")] * 3 \
     + [(0.003, "dt 0.003 replicate of identical starts (dt 0.003 reproducibility control)")] * 2

PAT = re.compile(r"^\d{4}-\d{2}-\d{2}/r\d+/lab-[a-z0-9-]+/\d{3}$")
for i, (dt, note) in enumerate(plan, start=1):
    rid = f"2026-11-29/r2/lab-c/{i:03d}"
    req = {
        "request_id": rid,
        "lab": "lab-c",
        "account": "research",
        "purpose": (f"{note}. A-A at rest, r0 2.25, T 2.5, tracker only. Identical inputs to "
                    "r1/009 (dt 0.0045) or r1/001 (dt 0.003). Pre-registered in NOTEBOOK round 2."),
        "setup": {"particles": PARTICLES, "duration": 2.5, "sample_dt": dt},
        "instruments": ["tracker"],
    }
    # minimal schema checks (protocol/request.schema.json)
    assert PAT.match(rid) and len(req["purpose"]) <= 500
    assert len(req["setup"]["particles"]) <= 16 and req["setup"]["duration"] <= 100.0
    assert req["setup"]["duration"] / dt <= 2000
    (out_dir / f"{i:03d}.json").write_text(json.dumps(req, indent=2) + "\n")
    print(rid, "dt", dt, "cost", 1 + 0.02 * 2 * 2.5)
