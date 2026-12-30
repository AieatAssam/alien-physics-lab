"""Write round-2 (2026-12-30) requests for lab-c. Usage: python3 -I make_requests_2026-12-30_r2.py <repo_root>"""
import json, os, sys
root = sys.argv[1]
DATE, ROUND, LAB = "2026-12-30", "r2", "lab-c"
out_dir = os.path.join(root, "out", "requests", DATE, ROUND, LAB)
os.makedirs(out_dir, exist_ok=True)

def P(sp, pos, vel):
    return {"species": sp, "pos": pos, "vel": vel}

def req(n, account, purpose, parts, dur, dt, cites=None):
    d = {
        "request_id": f"{DATE}/{ROUND}/{LAB}/{n:03d}",
        "lab": LAB,
        "account": account,
        "purpose": purpose,
        "setup": {"particles": parts, "duration": dur, "sample_dt": dt},
        "instruments": ["tracker"],
    }
    if cites:
        d["cites_paper"] = cites
    return d

R = []
# Determinism: identical input to 2026-12-29/r2/lab-c/001 (escape at t3, sep 9.08) and r3/001 (sep 1.75 at t3).
ab_close = [P("A", [3.0, 5.0], [1.0, 0.0]), P("B", [5.0, 5.4], [-1.0, 0.0])]
R.append(req(1, "research", "Third run of the identical input to 2026-12-29/r2/lab-c/001 (A-B, offset 0.4, speed 1). Prior runs: r2/001 sep at t3 9.08 (escaped); r3/001 sep at t3 1.75 (bound). Tests whether the post-pass outcome is reproducible at fixed input. Pre-registered: if sep at t3 is within 0.5 of 1.75 or 9.08 for this run alone, outcome is not decided; if the three runs spread by more than 1.0 at t3, the post-contact outcome is not reproducible.", ab_close, 4.0, 0.01))
R.append(req(2, "research", "Fourth run of the identical input to 2026-12-29/r2/lab-c/001 (see 001). Same pre-registered spread test over four runs.", ab_close, 4.0, 0.01))

# Non-contact control: repulsive A-C at rest, centres 2.0 apart. No close pass expected.
ac_rest = [P("A", [4.0, 5.0], [0.0, 0.0]), P("C", [6.0, 5.0], [0.0, 0.0])]
R.append(req(3, "research", "Non-contact control: repulsive A-C at rest, centres 2.0 apart, T 4. No close pass expected, so no contact-driven amplification. Paired with 004 to test whether run-to-run divergence needs a close pass. Pre-registered: sep at t3 agrees between 003 and 004 within 0.2 (tracker noise about 0.07).", ac_rest, 4.0, 0.01))
R.append(req(4, "research", "Repeat of 003 (repulsive A-C at rest, centres 2.0 apart, T 4). Pre-registered: sep at t3 agrees with 003 within 0.2.", ac_rest, 4.0, 0.01))

# Head-on A-A (H-core; same as the proposal). Law C: first contact t 0.51, min sep 0.006, sep t1 2.05, t2 0.29, t3 2.39.
aa_head = [P("A", [4.0, 5.0], [0.5, 0.0]), P("A", [6.0, 5.0], [-0.5, 0.0])]
R.append(req(5, "research", "Head-on A-A pass at relative speed 1.0, centres 2.0 apart (H-core test, same setup as the grant proposal). Law C: first contact t 0.51, min sep 0.006; sep t1 2.05, t2 0.29, t3 2.39. Falsifies the core-depth form if first-pass min sep exceeds 0.3. Run 6 repeats it.", aa_head, 3.0, 0.005))
R.append(req(6, "research", "Repeat of 005 (head-on A-A, relative speed 1.0). Tests whether the first-pass core depth is reproducible.", aa_head, 3.0, 0.005))

# Long non-contact repeats: repulsive A-C at rest to T 30.
R.append(req(7, "research", "Long-duration non-contact control: repulsive A-C at rest, centres 2.0 apart, T 30. Tests whether two runs of an interacting pair without close passes stay reproducible to T 30 (exam durations are 5 to 30). Compare with 008.", ac_rest, 30.0, 0.02))
R.append(req(8, "research", "Repeat of 007 (repulsive A-C at rest, T 30). Pre-registered: positions at each common sample agree within 0.3 (about 6 tracker noise floors) at every t, or the interacting pair is not reproducible without contact.", ac_rest, 30.0, 0.02))

# Review requests (review account, cite P-0058): single free particle, in domain, long durations, edges of the domain.
rev = [
    (9, "Review of P-0058 (single free particle, walls): corner approach, species B, speed 4.24, T 30. In domain: one particle, species B, any start and velocity, T 30.", P("B", [9.5, 9.5], [3.0, 3.0])),
    (10, "Review of P-0058: fast wall-bounce run, species C, speed 5.6, starts near the left wall, T 30. In domain: one particle, species C, T 30.", P("C", [0.2, 7.0], [-5.5, 2.3])),
    (11, "Review of P-0058: slow particle near the bottom wall, moving down, species A, speed 0.4, T 30. In domain: one particle, species A, T 30. Tests a start near the wall with a small normal velocity.", P("A", [5.0, 0.02], [0.0, -0.4])),
    (12, "Review of P-0058: tangential run at y 1.0, species C, speed 6.0, T 30. In domain: one particle, species C, T 30. Tests many wall bounces at high speed close to a wall.", P("C", [1.0, 1.0], [6.0, 0.0])),
    (13, "Review of P-0058: start at the right wall, species A, speed 2.0, T 30. In domain: one particle, species A, T 30. Tests a start on the wall boundary with an inward velocity.", P("A", [9.99, 4.0], [-0.9, 1.7])),
]
for n, purpose, p in rev:
    R.append(req(n, "review", purpose, [p], 30.0, 0.02, cites="P-0058"))

for d in R:
    with open(os.path.join(out_dir, d["request_id"].split("/")[-1] + ".json"), "w") as f:
        json.dump(d, f, indent=2)
        f.write("\n")
    print(d["request_id"], d["account"], round(1 + 0.02 * sum(1 for _ in d["setup"]["particles"]) * d["setup"]["duration"], 2))
