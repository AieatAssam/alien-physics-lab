"""Round-1 requests and grant proposal for 2026-12-01, lab-c.

Pre-registered (written before any result exists for these inputs):
- Post-contact replicate, identical inputs: two A at rest, separation 5.0 (x = 2.5 and 7.5, y = 5.0), T = 4.0.
  Contact occurs inside T at this separation (from 2026-11-29/30 data: r0 5.0 reaches about 2.35 at t 2.5).
- dt 0.003 (001-004): reproducible if max pairwise separation spread over t <= 4.0 across the four runs <= 0.5.
- dt 0.0045 (005-008): reproducible if the same spread is <= 0.5; not reproducible if any spread > 0.5 at t >= 3.0.
Pass/fail is judged from the scorer written next session, not from reading the traces.
"""
import json, os

REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
DATE, ROUND, LAB = "2026-12-01", "r1", "lab-c"
OUT = os.path.join(REPO, "out/requests", DATE, ROUND, LAB)
os.makedirs(OUT, exist_ok=True)

def setup(dt, T):
    return {
        "particles": [
            {"species": "A", "pos": [2.5, 5.0], "vel": [0.0, 0.0]},
            {"species": "A", "pos": [7.5, 5.0], "vel": [0.0, 0.0]},
        ],
        "duration": T,
        "sample_dt": dt,
    }

reqs = []
for i in range(1, 5):
    reqs.append((f"{i:03d}", 0.003, "post-contact replicate, r0 5.0 A-A at rest, dt 0.003 (identical inputs to 005-008 dt 0.0045 group)"))
for i in range(5, 9):
    reqs.append((f"{i:03d}", 0.0045, "post-contact replicate, r0 5.0 A-A at rest, dt 0.0045 (identical inputs to 001-004 dt 0.003 group)"))

for n, dt, purpose in reqs:
    doc = {
        "request_id": f"{DATE}/{ROUND}/{LAB}/{n}",
        "lab": LAB,
        "account": "research",
        "purpose": purpose,
        "setup": setup(dt, 4.0),
        "instruments": ["tracker"],
    }
    with open(os.path.join(OUT, n + ".json"), "w") as f:
        json.dump(doc, f, indent=2)
        f.write("\n")

grant_dir = os.path.join(REPO, "out/grants", DATE, "proposals")
os.makedirs(grant_dir, exist_ok=True)
grant = {
    "lab": LAB,
    "date": DATE,
    "title": "Two A at rest from 5.0 through contact and rebound: one 6.0-unit run at dt 0.003",
    "pitch": ("Tests the post-contact law, which no lab has measured past t 2.5. Two A at rest at separation 5.0 "
              "(x 2.5 and 7.5, y 5.0), tracker only, dt 0.003, duration 6.0 (2000 samples, the cap). "
              "The run covers the approach, contact at about t 3, and the post-contact separation. "
              "Lab-c has four identical dt 0.003 runs queued for T 4.0 at the same inputs, so this main-event "
              "run extends the same inputs past rebound. Pre-contact prediction: the approach matches the "
              "P-0037/P-0038 pre-contact law. The contact outcome is unpredicted and will be published as "
              "measured."),
    "setup": setup(0.003, 6.0),
}
with open(os.path.join(grant_dir, "lab-c.json"), "w") as f:
    json.dump(grant, f, indent=2)
    f.write("\n")
print("wrote", len(reqs), "requests and grant proposal")
