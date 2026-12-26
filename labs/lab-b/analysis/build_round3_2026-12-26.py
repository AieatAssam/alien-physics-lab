# Builds round-3 (2026-12-26) lab-b request files under out/requests/2026-12-26/r3/lab-b/.
import json, math, os, copy
OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-26/r3/lab-b"
R2 = "/home/runner/work/alien-physics-lab/alien-physics-lab/requests/2026-12-26/r2/lab-b/%03d.json"
os.makedirs(OUT, exist_ok=True)
K = 0.02
reqs = []  # (number, account, purpose, setup, cites or None, instruments)

def P(sp, x, y, vx=0.0, vy=0.0):
    return {"species": sp, "pos": [x, y], "vel": [vx, vy]}

def cost(setup):
    n = len(setup["particles"])
    return 1 + K * n * setup["duration"]

def sup(parts, dur, dt=0.02):
    return {"particles": parts, "duration": dur, "sample_dt": dt}

# ---- grant (120 credits): proposal layout, mirror replicate, two-body baselines at identical positions
cell1 = [P("A", 2.1, 2.5), P("B", 2.9, 2.5)]
cell2 = [P("A", 6.5, 2.5), P("A", 8.5, 2.5)]
cell3 = [P("C", 1.4, 7.5, 0.0, 0.3), P("C", 3.6, 7.5, 0.0, -0.3)]
cell4 = [P("A", 6.35, 7.5), P("B", 8.65, 7.5)]
layout8 = cell1 + cell2 + cell3 + cell4
mirror8 = [P(p["species"], 10.0 - p["pos"][0], p["pos"][1], -p["vel"][0], p["vel"][1]) for p in layout8]
GRANT = [
    (201, "Proposal layout, 8 particles, all four failing pair classes in one chamber, rest/tangential, T 4. Measured against 203-206 at identical positions.", sup(layout8, 4.0), None),
    (202, "Mirror-image replicate of the proposal layout (x -> 10-x, vx negated), 8 particles, T 4. Tests whether cell error depends on chamber position.", sup(mirror8, 4.0), None),
    (203, "Single-pair baseline for cell 1 (A-B 0.8, rest), T 4, at the proposal's absolute positions.", sup(cell1, 4.0), None),
    (204, "Single-pair baseline for cell 2 (A-A 2.0, rest), T 4, at the proposal's absolute positions.", sup(cell2, 4.0), None),
    (205, "Single-pair baseline for cell 3 (C-C 2.2, tangential +/-0.3), T 4, at the proposal's absolute positions.", sup(cell3, 4.0), None),
    (206, "Single-pair baseline for cell 4 (A-B 2.3, rest), T 4, at the proposal's absolute positions.", sup(cell4, 4.0), None),
    (207, "Proposal layout, 8 particles, T 30: do cell-local failures persist or grow over the exam duration range?", sup(layout8, 30.0), None),
    (208, "Mirror-image replicate of the proposal layout, 8 particles, T 30.", sup(mirror8, 30.0), None),
    (209, "Single-pair baseline cell 1 (A-B 0.8, rest), T 30, for comparison with 207/208.", sup(cell1, 30.0), None),
    (210, "Single-pair baseline cell 2 (A-A 2.0, rest), T 30.", sup(cell2, 30.0), None),
    (211, "Single-pair baseline cell 3 (C-C 2.2, tangential), T 30.", sup(cell3, 30.0), None),
    (212, "Single-pair baseline cell 4 (A-B 2.3, rest), T 30.", sup(cell4, 30.0), None),
]
for n, purpose, setup, cites in GRANT:
    reqs.append((n, "grant", purpose, setup, cites, ["tracker"]))

# ---- research (16.16 left today): repeats of round-2 runs (noise/reproducibility) + one transition probe
def repeat(src, new_n, purpose):
    d = json.load(open(R2 % src))
    return (new_n, "research", purpose, d["setup"], None, ["tracker"])
reqs += [
    repeat(1, 1, "Repeat of 2026-12-26/r2/lab-b/001 (A-B 0.8 rest, T4): reproducibility and tracker-noise estimate for the pair map."),
    repeat(2, 2, "Repeat of 2026-12-26/r2/lab-b/002 (A-B 1.0 rest, T4): the only A-B pass in round 2; checks it is not a noise accident."),
    repeat(3, 3, "Repeat of 2026-12-26/r2/lab-b/003 (A-B 1.5 rest, T4): checks the failure at 1.5 that breaks the narrowed P-0053 domain."),
    repeat(17, 4, "Repeat of 2026-12-26/r2/lab-b/017 (A-B 0.8 translating 0.3, T4): Galilean noise estimate against 001."),
    (5, "research", "A-B at separation 1.25, rest, T4: locates the pass/fail transition between 1.0 (pass) and 1.5 (fail).",
     sup([P("A", 4.0, 5.0), P("B", 5.25, 5.0)], 4.0), None, ["tracker"]),
    repeat(7, 6, "Repeat of 2026-12-26/r2/lab-b/007 (A-A 1.0 rest, T4): checks the same-species short-range failure."),
]

# ---- review (15 credits, cites_paper): P-0054 single-particle B/C and P-0055 multi-body edge tests
REV = [
    (101, "P-0054", "Single free particle, species B, speed ~3.9, several wall bounces, T 30: tests straight-line motion with specular walls at long duration.",
     sup([P("B", 5.0, 5.0, 0.7, -3.8)], 30.0), ["tracker"]),
    (102, "P-0054", "Single free particle, species C, speed ~3.6, several wall bounces, T 30.",
     sup([P("C", 7.5, 2.5, -3.1, 1.9)], 30.0), ["tracker"]),
    (103, "P-0055", "Four particles A,C,B,C with an A-C pair at separation 3.6 (repulsive) and all others 4 to 6.4, moving, T 30. Tests the multi-body pair at 3.5 to 5 that P-0055 lists as untested.",
     sup([P("A", 2.0, 2.0, 0.4, 0.1), P("C", 5.6, 2.0, -0.3, 0.2), P("B", 2.0, 6.0, 0.2, -0.3), P("C", 7.0, 6.0, 0.0, -0.2)], 30.0), ["tracker"]),
    (104, "P-0055", "Four particles A,A,B,C with an A-A pair at separation 3.6 (attractive, likely contact), others 3.8 to 6.1, slow motion, T 30. Edge test of the contact regime with a pair at 3.5 to 5.",
     sup([P("A", 2.0, 5.0, 0.1, 0.0), P("A", 5.6, 5.0, -0.1, 0.0), P("B", 2.0, 8.8, 0.0, -0.2), P("C", 6.8, 8.8, 0.1, 0.1)], 30.0), ["tracker"]),
]

def check_setup(setup, label):
    parts = setup["particles"]
    assert 1 <= len(parts) <= 16, label
    for p in parts:
        assert p["species"] in "ABCDE" and len(p["pos"]) == 2
        assert 0 <= p["pos"][0] <= 10 and 0 <= p["pos"][1] <= 10, (label, p["pos"])
    assert setup["duration"] <= 100 and setup["duration"] / setup["sample_dt"] <= 2000, label

totals = {"grant": 0.0, "research": 0.0, "review": 0.0}
files = []
for n, acct, purpose, setup, cites, instr in reqs:
    check_setup(setup, "research/grant %d" % n)
    rid = "2026-12-26/r3/lab-b/%03d" % n
    obj = {"request_id": rid, "lab": "lab-b", "account": acct, "purpose": purpose[:500], "setup": setup, "instruments": instr}
    files.append((n, obj))
    totals[acct] += cost(setup)
for n, cites, purpose, setup, instr in REV:
    check_setup(setup, "review %d" % n)
    rid = "2026-12-26/r3/lab-b/%03d" % n
    obj = {"request_id": rid, "lab": "lab-b", "account": "review", "cites_paper": cites, "purpose": purpose[:500], "setup": setup, "instruments": instr}
    files.append((n, obj))
    totals["review"] += cost(setup)
# P-0055 domain check for review 103/104 (initial pair separations within [3.5, 9], <= 4 particles)
for n, cites, purpose, setup, instr in REV:
    if cites == "P-0055":
        pp = setup["particles"]
        ds = [math.dist(pp[i]["pos"], pp[j]["pos"]) for i in range(len(pp)) for j in range(i + 1, len(pp))]
        assert min(ds) >= 3.5 and max(ds) <= 9.0 and len(pp) <= 4, (n, ds)
for n, obj in files:
    with open(os.path.join(OUT, "%03d.json" % n), "w") as f:
        json.dump(obj, f, indent=2)
print({k: round(v, 3) for k, v in totals.items()}, "files:", len(files))
