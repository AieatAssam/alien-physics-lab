"""Design three pre-registered N=5 pentagon runs (mixed species, side 5.5, all pairs in [5,9]).

Predictions come from P-0052's model with N_MAX lifted to 5 (out of its claim domain; used only
to pre-register predicted minimum pair separation). Usage: python3 -B -I design_N5_pentagon_2026-12-22.py <repo_root>
"""
import importlib.util, json, math, os, sys

root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p52", os.path.join(root, "papers/P-0052/model.py"))
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)
model.N_MAX = 5

SIDE = 5.5
R = SIDE / (2 * math.sin(math.pi / 5))
CX = CY = 5.0
ANG = [math.pi / 2 + 2 * math.pi * k / 5 for k in range(5)]
POS = [[round(CX + R * math.cos(a), 6), round(CY + R * math.sin(a), 6)] for a in ANG]

def vel(tangential):
    return [[round(-tangential * math.sin(a), 6), round(tangential * math.cos(a), 6)] for a in ANG]

DESIGNS = [
    dict(id="001", species=["A", "B", "C", "A", "B"], tang=0.0, T=10.0,
         purpose="Mixed N=5 pentagon, side 5.5, all at rest, T 10. Tests whether the pair-sum law holds beyond N=4 with mixed species."),
    dict(id="002", species=["C", "A", "B", "C", "A"], tang=0.1, T=15.0,
         purpose="Mixed N=5 pentagon, side 5.5, tangential speed 0.1 counter-clockwise, T 15."),
    dict(id="003", species=["A", "C", "B", "A", "C"], tang=0.0, T=30.0,
         purpose="Mixed N=5 pentagon, side 5.5, all at rest, T 30 (exam-length duration)."),
]

out_dir = sys.argv[2]
os.makedirs(out_dir, exist_ok=True)
manifest = []
for d in DESIGNS:
    V = vel(d["tang"])
    parts = [dict(species=s, pos=POS[k], vel=V[k]) for k, s in enumerate(d["species"])]
    setup = dict(particles=parts, duration=d["T"], sample_dt=0.05)
    req = dict(request_id=f"2026-12-22/r3/lab-keystone/{d['id']}", lab="lab-keystone", account="research",
               purpose=d["purpose"] + " Clean status (min pair sep >= 2.5 at all samples) decided after the run. Pre-registered in analysis/prereg_N5_pentagon_2026-12-22.json.",
               setup=setup, instruments=["tracker"])
    cost = 1 + 0.02 * len(parts) * d["T"]
    pred = model.predict(setup)
    seps = [math.dist(pred[0]["particles"][i]["pos"], pred[0]["particles"][j]["pos"]) for i in range(5) for j in range(i + 1, 5)]
    minsep = min(min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"]) for i in range(5) for j in range(i + 1, 5)) for s in pred)
    with open(os.path.join(out_dir, d["id"] + ".json"), "w") as f:
        json.dump(req, f, indent=2)
    manifest.append(dict(id=d["id"], species="".join(d["species"]), T=d["T"], cost=round(cost, 2),
                         init_pair_seps=[round(x, 3) for x in seps],
                         predicted_min_pair_sep=round(minsep, 3)))
print(json.dumps(manifest, indent=1))
