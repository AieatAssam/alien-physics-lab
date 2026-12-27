"""Signed separation error (measured minus law C) and measured separation timeline for 2026-12-27/r2 001-005.
Usage: python3 -I sep_sign_2026-12-27_r2.py <repo_root>"""
import importlib.util, json, math, os, sys
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("sc", os.path.join(root, "out/labs/lab-c/analysis/score_2026-12-27_r2.py"))
# reuse sim() without re-running the scorer body: exec only the function definitions
src = open(os.path.join(root, "out/labs/lab-c/analysis/score_2026-12-27_r2.py")).read()
head = src.split("# pre-registered bars")[0].replace("root = sys.argv[1]", "root = %r" % root)
g = {}; exec(compile(head, "h", "exec"), g)
for rid in ["001", "002", "003", "004", "005"]:
    req = json.load(open(os.path.join(root, f"requests/2026-12-27/r2/lab-c/{rid}.json")))
    res = json.load(open(os.path.join(root, f"results/2026-12-27/r2/lab-c/{rid}.json")))
    st = req["setup"]; pred = g["sim"](st["particles"], st["duration"], st["sample_dt"])
    print("==", rid)
    for k, s in enumerate(res["samples"]):
        if k % 50 != 0 or k >= len(pred): continue
        m = s["particles"]; d_meas = math.dist(m[0]["pos"], m[1]["pos"])
        d_pred = math.dist(pred[k][0], pred[k][1])
        print(f"   t={s['t']:.2f} sep_meas={d_meas:.3f} sep_law={d_pred:.3f} diff={d_meas-d_pred:+.3f}")
