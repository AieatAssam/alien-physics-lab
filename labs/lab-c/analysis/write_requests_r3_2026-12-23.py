"""Writes lab-c round-3 (2026-12-23) research requests under out/requests. Usage: python3 -I <this> <repo_root>"""
import json, os, sys
root = sys.argv[1]
out_dir = os.path.join(root, "out/requests/2026-12-23/r3/lab-c")
os.makedirs(out_dir, exist_ok=True)

reqs = {
 "001": {
  "purpose": "Pre-registered grant design, run on research account (grant lost to lab-vernier). Eight particles, four moving A-C/B-C pairs at sep 0.9, T 1.5. Bars (t<=1 RMSE/L, vs unscaled P-0036 and vs linear scale s=0.39+0.30r): support H-sr-scale if scaled <=0.012 and beats unscaled; falsify if >=0.03.",
  "setup": {"particles": [
    {"species":"A","pos":[2.05,2.5],"vel":[0.0928,0.0371]},{"species":"C","pos":[2.95,2.5],"vel":[0.0928,0.0371]},
    {"species":"B","pos":[7.05,2.5],"vel":[-0.0514,0.0857]},{"species":"C","pos":[7.95,2.5],"vel":[-0.0514,0.0857]},
    {"species":"A","pos":[2.05,7.5],"vel":[0.0707,-0.0707]},{"species":"C","pos":[2.95,7.5],"vel":[0.0707,-0.0707]},
    {"species":"B","pos":[7.05,7.5],"vel":[-0.0894,-0.0447]},{"species":"C","pos":[7.95,7.5],"vel":[-0.0894,-0.0447]}],
    "duration": 1.5, "sample_dt": 0.02},
  "instruments": ["tracker"]},
 "002": {
  "purpose": "Moving short-range test. Head-on repulsive A-C pair, sep 1.0, speed 0.3 each, T 1.5. Predicted t<=1 RMSE/L difference unscaled vs linear scale = 0.015 (about 2x noise floor). Tests the scale on moving particles rather than at rest.",
  "setup": {"particles": [
    {"species":"A","pos":[4.5,5.0],"vel":[0.3,0.0]},{"species":"C","pos":[5.5,5.0],"vel":[-0.3,0.0]}],
    "duration": 1.5, "sample_dt": 0.01},
  "instruments": ["tracker"]},
 "003": {
  "purpose": "Far-field check of the linear scale. Two A-C particles at rest, sep 2.5, T 2. Linear scale 0.39+0.30r exceeds 1 beyond r=2.03 and predicts 14% extra repulsion here; unscaled P-0036 predicts none. Predicted t<=2 RMSE/L difference 0.015.",
  "setup": {"particles": [
    {"species":"A","pos":[3.75,5.0],"vel":[0.0,0.0]},{"species":"C","pos":[6.25,5.0],"vel":[0.0,0.0]}],
    "duration": 2.0, "sample_dt": 0.02},
  "instruments": ["tracker"]},
}
for k, body in reqs.items():
    doc = {"request_id": f"2026-12-23/r3/lab-c/{k}", "lab": "lab-c", "account": "research", **body}
    with open(os.path.join(out_dir, f"{k}.json"), "w") as f:
        json.dump(doc, f, indent=2); f.write("\n")
    cost = 1 + 0.02 * len(body["setup"]["particles"]) * body["setup"]["duration"]
    print(k, "cost", round(cost, 2))
