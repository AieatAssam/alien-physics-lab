"""Score round-3 research 2027-01-01/r3/lab-keystone/001-004 (repulsive A-C pairs at rest, T 2) against the
pre-registered P-0059 predictions (pred_r3_<key>.json, written before filing).
Pass rule (prereg_2027-01-01_r3.json): t<=2 RMSE/L <= 0.05 holds the flat K below r 2.5; above 0.1 is a clear failure."""
import json, math, sys
from pathlib import Path
REPO = Path("/home/runner/work/alien-physics-lab/alien-physics-lab")
sys.path.insert(0, str(REPO / "tools"))
from editor import traj_error
AN = REPO / "out/labs/lab-keystone/analysis"
pre = json.loads((AN / "prereg_2027-01-01_r3.json").read_text())
keys = list(pre["entries"].keys())
for i, key in enumerate(keys, start=1):
    rid = f"2027-01-01/r3/lab-keystone/{i:03d}"
    res_path = REPO / "results" / f"{rid}.json"
    if not res_path.exists():
        print(rid, "no result yet"); continue
    res = json.loads(res_path.read_text())
    if res.get("status") != "ok":
        print(rid, "status", res.get("status")); continue
    pred = json.loads((AN / f"pred_r3_{key}.json").read_text())
    e = pre["entries"][key]
    full = traj_error(pred, res["samples"], 10.0)
    early = traj_error(pred, [s for s in res["samples"] if s["t"] <= 2 + 1e-9], 10.0)
    verdict = "PASS" if early <= 0.05 else ("FAIL" if early > 0.1 else "MARGINAL")
    print(rid, f"r={e['r']} full={full:.4f} t<=2={early:.4f} verdict={verdict} cost={res.get('cost')}")
