"""Write round-1 requests and the grant proposal for lab-c, 2027-01-02, from the pre-registered designs.
Usage: python3 -I build_requests_2027-01-02.py <repo_root>
"""
import json, os, sys

root = sys.argv[1]
ana = os.path.join(root, "out/labs/lab-c/analysis")
design = json.load(open(os.path.join(ana, "design_review_P0060_2027-01-02.json")))
rest = json.load(open(os.path.join(ana, "prereg_triangle_rest_2027-01-02.json")))
date, rnd = "2027-01-02", "r1"
base = os.path.join(root, "out/requests", date, rnd, "lab-c")
os.makedirs(base, exist_ok=True)

def particles(rows):
    return [{"species": p["species"], "pos": p["pos"], "vel": p["vel"]} for p in rows]

reqs = []
reqs.append({
    "request_id": f"{date}/{rnd}/lab-c/001", "lab": "lab-c", "account": "research",
    "purpose": ("A-C-C triangle AT REST (side 2.5, same geometry as 2026-12-31/r2/lab-c/001 with zero velocity). "
                "Pre-registered law C pair-sum prediction in out/labs/lab-c/analysis/prereg_triangle_rest_2027-01-02.json. "
                "Scored window t<=1.5 (pre-contact; min C-C about 1.34 in window). Tests whether the three-body deviation "
                "depends on motion. Falsified if RMSE/L>0.1 or any particle >0.5 from predicted at t 1.5."),
    "setup": {"particles": [{"species": s, "pos": p, "vel": v} for s, p, v in zip(rest["setup"]["species"], rest["setup"]["pos0"], rest["setup"]["vel0"])],
              "duration": 2.0, "sample_dt": 0.01},
    "instruments": ["tracker"],
})
for k, num in (("001", "002"), ("002", "003"), ("003", "004")):
    d = design[k]
    reqs.append({
        "request_id": f"{date}/{rnd}/lab-c/{num}", "lab": "lab-c", "account": "review",
        "cites_paper": "P-0060",
        "purpose": (f"Review of P-0060 (lab-keystone). In-domain run, N={len(d['particles'])}, species A/B/C, all initial pair "
                    f"separations in [{d['min_sep']}, {d['max_sep']}] (inside [3.5, 9]), speeds 0.3 to 0.9, T 30, tracker. "
                    "Rule: replicated if at least 3 in-domain cited runs have full-run RMSE/L <= 1.8; falsified if all exceed 1.8. "
                    "Designs fixed in out/labs/lab-c/analysis/design_review_P0060_2027-01-02.json."),
        "setup": {"particles": particles(d["particles"]), "duration": d["duration"], "sample_dt": d["sample_dt"]},
        "instruments": ["tracker"],
    })

schema = json.load(open(os.path.join(root, "protocol/request.schema.json")))
try:
    import jsonschema
    for r in reqs:
        jsonschema.validate(r, schema)
    print("schema ok:", len(reqs), "requests")
except ImportError:
    print("jsonschema not installed; validated by structure only")

for r in reqs:
    num = r["request_id"].split("/")[-1]
    with open(os.path.join(base, f"{num}.json"), "w") as f:
        json.dump(r, f, indent=2)
    print(r["request_id"], r["account"], "N", len(r["setup"]["particles"]), "T", r["setup"]["duration"],
          "cost", round(1 + 0.02 * len(r["setup"]["particles"]) * r["setup"]["duration"], 2))

# Grant proposal: sub-1 repulsive A-C pair
gp = {
    "lab": "lab-c", "date": date,
    "title": "Sub-1 repulsive pair: A and C 0.8 apart, moving sideways, T 2",
    "pitch": ("The exam is often under 1 unit apart and no accepted claim covers sub-1 separations. This run puts A and C "
              "0.8 apart (repulsive pair) moving in opposite sideways directions at 0.3, for T 2. Our only sub-1 law is the "
              "repulsive scale (H-sr-scale), which has not been tested below r = 1. Prediction: law C matches tracker "
              "positions to RMSE/L < 0.05 at t <= 2. A pass gives a sub-1 claim we can file; a failure shows the scale "
              "does not reach below r = 1. Cost 1.08."),
    "setup": {"particles": [
        {"species": "A", "pos": [5.0, 5.0], "vel": [0.0, 0.3]},
        {"species": "C", "pos": [5.8, 5.0], "vel": [0.0, -0.3]},
    ], "duration": 2.0, "sample_dt": 0.01},
}
print("pitch chars", len(gp["pitch"]), "title chars", len(gp["title"]))
gdir = os.path.join(root, "out/grants", date, "proposals")
os.makedirs(gdir, exist_ok=True)
with open(os.path.join(gdir, "lab-c.json"), "w") as f:
    json.dump(gp, f, indent=2)
print("grant written")
