"""Build P-0054 (extension of P-0052 to r_range [3.5, 9]) and the round-2 pre-registered requests.
Usage: python3 -B -I build_P0054_2026-12-26.py <repo_root> <out_root>
"""
import sys, os, json, math, copy, importlib.util

repo, out = sys.argv[1], sys.argv[2]
P52 = os.path.join(repo, "papers/P-0052")
P54 = os.path.join(out, "papers/P-0054")
os.makedirs(P54, exist_ok=True)

# ---- model: P-0052 law, floor lowered to 3.5 (K table already has nodes 2.5, 3.0, 3.5) ----
src = open(os.path.join(P52, "model.py")).read()
reps = [
    ('"""P-0050 predictor (lab-keystone): charge-mass pair-sum law for species A, B, C, 1 to 4 particles, pairwise separations 5 to 9.',
     '"""P-0054 predictor (lab-keystone): charge-mass pair-sum law for species A, B, C, 1 to 4 particles, pairwise separations 3.5 to 9.\n'
     'Same law and K table as P-0052 (P-0050 form). Domain floor lowered from 5 to 3.5 on the strength of 2026-12-25/r3/lab-keystone 001-010.'),
    ("DOM_LO, DOM_HI = 5.0, 9.0", "DOM_LO, DOM_HI = 3.5, 9.0"),
    ('raise ValueError("initial pair separation outside [5, 9]")', 'raise ValueError("initial pair separation outside [3.5, 9]")'),
    ("Domain (inputs outside raise ValueError): 1 to 4 particles, species in {A, B, C}, every initial pairwise distance in [5, 9].",
     "Domain (inputs outside raise ValueError): 1 to 4 particles, species in {A, B, C}, every initial pairwise distance in [3.5, 9]."),
]
for a, b in reps:
    assert src.count(a) == 1, a[:60]
    src = src.replace(a, b)
assert "pairwise separations 5 to 9" not in src
open(os.path.join(P54, "model.py"), "w").write(src)

# ---- claim: P-0052 claims widened to [3.5, 9]; evidence adds the probe runs ----
c52 = json.load(open(os.path.join(P52, "claim.json")))
probe_clean = ["2026-12-25/r3/lab-keystone/003", "2026-12-25/r3/lab-keystone/004",
               "2026-12-25/r3/lab-keystone/008", "2026-12-25/r3/lab-keystone/009"]
probe_contact = ["2026-12-25/r3/lab-keystone/001", "2026-12-25/r3/lab-keystone/002",
                 "2026-12-25/r3/lab-keystone/005", "2026-12-25/r3/lab-keystone/006",
                 "2026-12-25/r3/lab-keystone/007", "2026-12-25/r3/lab-keystone/010"]
c1 = copy.deepcopy(c52["claims"][0])
c2 = copy.deepcopy(c52["claims"][1])
c1["claim_id"], c2["claim_id"] = "P-0054-c1", "P-0054-c2"
for c in (c1, c2):
    c["domain"]["r_range"] = [3.5, 9.0]
c1["statement"] = ("Particles of species A, B, C, 1 to 4, every initial pairwise separation in [3.5, 9], any initial velocity, duration up to 100. "
    "CLEAN runs only: runs in which no pair of measured positions comes within 2.5 at any sample. For these, the pair-sum law of P-0052 "
    "(a_i = q_i q_j K(r) / (r^2.5 m_i), P-0037 K table, flat-K extension below 5) predicts tracker positions to RMSE/L 0.12 or better. "
    "Evidence: 200 clean runs at separations 5 to 9 (P-0050 set; max 0.114) and 4 clean two-body repulsive runs (A-C, B-C) at separations 3.5 and 4.5 "
    "(2026-12-25/r3/lab-keystone 003, 004, 008, 009; RMSE/L 0.005 to 0.006, T 10). No clean attractive run exists below 5: every A-A, A-B and C-C run at 3.5 or 4.5 came within 2.5 (contact).")
c1["predicted_error"] = 0.12
c1["evidence"] = c52["claims"][0]["evidence"] + probe_clean
c2["statement"] = ("All in-domain runs, including those in which a pair comes within 2.5 (contact), at separations 3.5 to 9. The law does not predict "
    "which contacts bind and which inject, so the bound for all in-domain runs is 0.4 RMSE/L. Evidence: P-0052 c2 evidence (5 to 9), plus the six "
    "two-body contact runs at 3.5 and 4.5 (2026-12-25/r3/lab-keystone 001, 002, 005, 006, 007, 010; full-run RMSE/L 0.15 to 0.28, and t <= 2 RMSE/L "
    "0.004 to 0.016, which is inside the 0.036 window). Multi-body (3 to 4 particles) runs with a pair at 3.5 to 5 are NOT yet tested; see the paper.")
c2["predicted_error"] = 0.4
c2["evidence"] = c52["claims"][1]["evidence"] + probe_contact
claim = {
    "paper_id": "P-0054",
    "lab": "lab-keystone",
    "title": "Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9: floor lowered from 5 to 3.5 (extends and supersedes P-0052)",
    "claims": [c1, c2],
    "cites": ["P-0037", "P-0050", "P-0052"],
    "supersedes": ["P-0052"],
}
json.dump(claim, open(os.path.join(P54, "claim.json"), "w"), indent=2)

# ---- pre-registered round-2 requests (research account) ----
R = os.path.join(out, "requests/2026-12-26/r2/lab-keystone")
os.makedirs(R, exist_ok=True)
c = 0.6 * math.sqrt(3) / 2 * 0 + 2.0  # placeholder to keep names explicit
side = 3.6
R_circ = side / math.sqrt(3)
cx, cy = 5.0, 5.0
omega = 0.144
tri = []
for ang, sp in ((90, "A"), (210, "C"), (330, "B")):
    th = math.radians(ang)
    x, y = cx + R_circ * math.cos(th), cy + R_circ * math.sin(th)
    vx, vy = -omega * (y - cy), omega * (x - cx)
    tri.append({"species": sp, "pos": [round(x, 4), round(y, 4)], "vel": [round(vx, 4), round(vy, 4)]})
reqs = {
    "001": dict(purpose="P-0054 extension test (pre-registered): mixed square of side 3.6 at rest (A B C A), T 30. Tests N=4 with pairs at 3.6 and 5.1 (diagonal), contact expected for attractive sides; checks the 0.4 bound for N=4 at the new floor.",
        particles=[("A", [3.2, 3.2], [0, 0]), ("B", [6.8, 3.2], [0, 0]), ("C", [6.8, 6.8], [0, 0]), ("A", [3.2, 6.8], [0, 0])],
        duration=30.0, sample_dt=0.05),
    "002": dict(purpose="P-0054 extension test (pre-registered): mixed equilateral triangle, side 3.6, spinning CCW at speed 0.3 about (5,5), T 30. Tests N=3 moving at the new floor.",
        particles=[(p["species"], p["pos"], p["vel"]) for p in tri], duration=30.0, sample_dt=0.05),
    "003": dict(purpose="P-0054 duration test (pre-registered): repulsive B-C pair at rest, separation 4.0, T 60. Tests the claimed duration beyond 30 for the 3.5 to 5 floor (claim says up to 100).",
        particles=[("B", [3.0, 5.0], [0, 0]), ("C", [7.0, 5.0], [0, 0])], duration=60.0, sample_dt=0.1),
}
preds = {}
spec = importlib.util.spec_from_file_location("p54", os.path.join(out, "papers/P-0054/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for k, r in reqs.items():
    setup = {"particles": [{"species": s, "pos": p, "vel": v} for s, p, v in r["particles"]],
             "duration": r["duration"], "sample_dt": r["sample_dt"]}
    rid = f"2026-12-26/r2/lab-keystone/{k}"
    cost = 1 + 0.02 * len(setup["particles"]) * setup["duration"]
    req = {"request_id": rid, "lab": "lab-keystone", "account": "research", "purpose": r["purpose"],
           "setup": setup, "instruments": ["tracker", "census"]}
    json.dump(req, open(os.path.join(R, f"{k}.json"), "w"), indent=2)
    pred = m.predict(setup)
    seps = []
    first = None
    for s in pred:
        ps = s["particles"]
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                d = math.dist(ps[i]["pos"], ps[j]["pos"])
                if d < 2.5 and first is None:
                    first = s["t"]
                seps.append((d, s["t"]))
    dmin, tmin = min(seps)
    preds[rid] = {"cost": round(cost, 2), "pred_min_sep": round(dmin, 3), "pred_t_min": tmin,
                  "pred_first_below_2p5": first, "pred_final_positions": pred[-1]["particles"]}
json.dump(preds, open(os.path.join(out, "labs/lab-keystone/analysis/prereg_P0054_2026-12-26.json"), "w"), indent=2)
print(json.dumps({k: {x: y for x, y in v.items() if x != "pred_final_positions"} for k, v in preds.items()}, indent=1))
print("total cost", sum(v["cost"] for v in preds.values()))
