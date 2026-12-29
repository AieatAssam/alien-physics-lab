"""Writes round-1 requests (repeat and shifted copy of 2026-12-28/r3/lab-keystone/002) and grant proposal.
Usage: python3 -B -I make_round1_2026-12-29.py <repo_root>
"""
import json, sys
REPO = sys.argv[1]
src = json.load(open(f"{REPO}/requests/2026-12-28/r3/lab-keystone/002.json"))
base = src["setup"]
def req(n, purpose, setup):
    d = {"request_id": f"2026-12-29/r1/lab-keystone/{n:03d}", "lab": "lab-keystone", "account": "research",
         "purpose": purpose, "setup": setup, "instruments": ["tracker", "census"]}
    json.dump(d, open(f"{REPO}/out/requests/2026-12-29/r1/lab-keystone/{n:03d}.json", "w"), indent=2)
req(1, "Noise and chaos test: exact repeat of 2026-12-28/r3/lab-keystone/002 (N=4, mixed A/C, T 30, the largest "
       "full-run error in the round-3 batch, 0.547). If the two runs agree to RMSE/L <= 0.03 the late error is systematic; "
       "if they differ by >= 0.3 it sits at the noise or chaos floor.", base)
shifted = json.loads(json.dumps(base))
shifted["particles"][0]["pos"][0] = round(shifted["particles"][0]["pos"][0] + 0.01, 4)
req(2, "Sensitivity test: 2026-12-28/r3/lab-keystone/002 with particle 0 x shifted by +0.01. Compared with the "
       "repeat (001): if the measured trajectories diverge by >= 0.3 RMSE/L, late-time error is dominated by "
       "sensitivity to initial conditions, not by the law alone.", shifted)
grant = {"lab": "lab-keystone", "date": "2026-12-29",
         "title": "Eight mixed particles on a 4-unit grid, T 30: where the pair law stops being usable",
         "pitch": ("Eight particles (A, B, C mixed) on a 4-unit lattice at rest-ish speeds, T 30. Every pair starts at "
                   "4 or more, so no close pair exists at t=0. Purpose: measure the first crowd regime the exam can "
                   "contain (up to 8 particles) and how the error grows with N. Our 4-particle law at T 30 gives "
                   "RMSE/L 0.15 to 0.55. Result separates three outcomes: growth with N, a flat plateau, or a jump "
                   "at N >= 5. Each outcome changes the next claim's max_particles."),
         "setup": {"particles": [], "duration": 30.0, "sample_dt": 0.1}}
species = ["A", "B", "C", "A", "B", "C", "A", "B"]
slots = [(1.0, 1.0), (5.0, 1.0), (9.0, 1.0), (1.0, 5.0), (5.0, 5.0), (9.0, 5.0), (1.0, 9.0), (5.0, 9.0)]
for k, (sp, (x, y)) in enumerate(zip(species, slots)):
    grant["setup"]["particles"].append({"species": sp, "pos": [x, y],
                                        "vel": [0.3 if k % 2 == 0 else -0.3, 0.1 if k % 3 == 0 else -0.1]})
json.dump(grant, open(f"{REPO}/out/grants/2026-12-29/proposals/lab-keystone.json", "w"), indent=2)
print("ok")
