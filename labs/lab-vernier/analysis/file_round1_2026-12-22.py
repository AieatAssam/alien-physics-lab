"""Generates lab-vernier's round 1 (2026-12-22) request files. Run: python3 -I file_round1_2026-12-22.py <repo_root>
Writes out/requests/2026-12-22/r1/lab-vernier/NNN.json. Checks each file against the required fields and ranges of
protocol/request.schema.json (no jsonschema package here), and checks the review designs against P-0050's domain
using the paper's own predict() (read-only, from papers/P-0050/model.py).

001-005 review account, cites P-0050 (lab-keystone). Designs chosen by a pre-filing screen (design_review_P0050_2026-12-22.py
and the random search in the same folder): every initial pair in [5, 9], species A/B/C, at most 4 particles; the paper's
own model keeps every pair above 3.0 for the whole run. This is a selection on the paper's predicted trajectory, disclosed in
the request purpose. Four-body runs at T 12 and T 30 were all predicted to collapse by the paper's model and are not cited.
006-008 research account: A-C probes (edge of P-0051 domain at 1.5, and below it at 1.0) and an 8-body mixed moving window test.
"""
import importlib.util, json, math, os, sys

REPO = sys.argv[1]
OUT = os.path.join(REPO, "out/requests/2026-12-22/r1/lab-vernier")
os.makedirs(OUT, exist_ok=True)

def P(sp, x, y, vx, vy):
    return {"species": sp, "pos": [x, y], "vel": [vx, vy]}

def setup(parts, T, dt):
    return {"particles": parts, "duration": T, "sample_dt": dt}

REQS = {
    "001": ("review", "P-0050", "Review of P-0050 (AC pair, moving, T 30). Pre-filed screen: paper model keeps all pairs above 3.",
            setup([P("A", 1.098, 1.899, 0.135, 0.011), P("C", 4.143, 6.471, 0.077, -0.106)], 30.0, 0.015)),
    "002": ("review", "P-0050", "Review of P-0050 (CA pair, moving, T 30). Pre-filed screen: paper model keeps all pairs above 3.",
            setup([P("C", 3.919, 8.641, 0.049, -0.132), P("A", 2.683, 2.735, 0.102, -0.043)], 30.0, 0.015)),
    "003": ("review", "P-0050", "Review of P-0050 (BC pair, moving, T 30). Pre-filed screen: paper model keeps all pairs above 3.",
            setup([P("B", 6.88, 7.947, 0.069, -0.092), P("C", 6.209, 2.747, 0.096, -0.005)], 30.0, 0.015)),
    "004": ("review", "P-0050", "Review of P-0050 (BBC, moving, T 20, three particles). Pre-filed screen: paper model keeps all pairs above 3.",
            setup([P("B", 4.23, 2.172, 0.11, -0.096), P("B", 4.016, 8.907, -0.068, 0.085), P("C", 8.679, 6.016, -0.042, 0.086)], 20.0, 0.01)),
    "005": ("review", "P-0050", "Review of P-0050 (BCB, moving, T 20, three particles). Pre-filed screen: paper model keeps all pairs above 3.",
            setup([P("B", 2.292, 8.815, -0.039, -0.084), P("C", 5.622, 5.043, -0.052, -0.088), P("B", 1.869, 1.53, 0.068, -0.062)], 20.0, 0.01)),
    "006": ("research", None, "A-C pair at rest, separation 1.5 (edge of P-0051 domain). Does the repulsive A-C law hold at its lower edge?",
            setup([P("A", 5.0, 5.0, 0.0, 0.0), P("C", 6.5, 5.0, 0.0, 0.0)], 1.5, 0.00075)),
    "007": ("research", None, "A-C pair at rest, separation 1.0 (below P-0051 domain). Probes the short-range A-C law; exam pairs are often under 1.",
            setup([P("A", 5.0, 5.0, 0.0, 0.0), P("C", 6.0, 5.0, 0.0, 0.0)], 1.5, 0.00075)),
    "008": ("research", None, "8-body mixed A/B/C, moving, min spacing 3.5, T 4. Window test: does the frozen charge-mass model hold to the first sub-2 approach?",
            setup([P("A", 1.5, 1.5, 0.3, 0.0), P("B", 5.0, 1.5, 0.0, 0.3), P("C", 8.5, 1.5, -0.3, 0.0),
                   P("A", 1.5, 5.0, 0.0, -0.3), P("B", 5.0, 5.0, 0.3, 0.3), P("C", 8.5, 5.0, -0.2, 0.2),
                   P("A", 1.5, 8.5, 0.3, -0.2), P("B", 5.0, 8.5, 0.0, -0.3)], 4.0, 0.002)),
}

# P-0050 domain check (paper's own predict), for the review requests only
spec = importlib.util.spec_from_file_location("p50", os.path.join(REPO, "papers/P-0050/model.py"))
p50 = importlib.util.module_from_spec(spec); spec.loader.exec_module(p50)

def check_common(rid, req):
    assert set(req) >= {"request_id", "lab", "account", "purpose", "setup", "instruments"}, rid
    s = req["setup"]
    assert 1 <= len(s["particles"]) <= 16 and s["duration"] > 0 and s["sample_dt"] > 0
    assert s["duration"] / s["sample_dt"] <= 2000 + 1e-6, (rid, s["duration"] / s["sample_dt"])
    for p in s["particles"]:
        assert p["species"] in list("ABCDE") and len(p["pos"]) == 2 and len(p["vel"]) == 2

for key, (acct, cites, purpose, st) in REQS.items():
    rid = f"2026-12-22/r1/lab-vernier/{key}"
    req = {"request_id": rid, "lab": "lab-vernier", "account": acct, "purpose": purpose,
           "setup": st, "instruments": ["tracker"]}
    if acct == "review":
        req["cites_paper"] = cites
        ps = st["particles"]
        ok_dom = 1 <= len(ps) <= 4 and all(p["species"] in "ABC" for p in ps) and all(
            5.0 - 1e-3 <= math.dist(ps[i]["pos"], ps[j]["pos"]) <= 9.0 + 1e-3
            for i in range(len(ps)) for j in range(i + 1, len(ps)))
        assert ok_dom, f"{key} out of P-0050 domain"
        samp = p50.predict(st)
        m = min(math.dist(s2["pos"], s3["pos"]) for smp in samp
                for i, s2 in enumerate(smp["particles"]) for j, s3 in enumerate(smp["particles"]) if j > i)
        print(f"{key}: review cite P-0050, paper-model min pair separation {m:.3f}")
    check_common(rid, req)
    with open(os.path.join(OUT, f"{key}.json"), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
    cost = 1 + 0.02 * len(st["particles"]) * st["duration"]
    print(f"wrote {key} account={acct} particles={len(st['particles'])} T={st['duration']} cost={cost:.2f}")
