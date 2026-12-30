import importlib.util, json, math, sys
from pathlib import Path
repo = Path("/home/runner/work/alien-physics-lab/alien-physics-lab")
sys.path.insert(0, str(repo / "tools"))
spec = importlib.util.spec_from_file_location("m", repo / "papers/P-0058/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
sys.path.insert(0, str(repo / "tools"))
src = (repo / "tools/editor.py").read_text()
ns = {}
exec(compile("import math\nfrom itertools import combinations_with_replacement\nfrom pathlib import Path\nimport json\n" + src[src.index("def traj_error"):src.index("def rows_for")], "te", "exec"), ns)
for i in range(1, 5):
    rid = f"2026-12-30/r1/lab-keystone/00{i}"
    req = json.loads((repo / "requests" / f"{rid}.json").read_text())
    res = json.loads((repo / "results" / f"{rid}.json").read_text())
    pred = m.predict(req["setup"])
    e = ns["traj_error"](pred, res["samples"], 10.0)
    print(rid, "status", res.get("status"), "err/L", round(e, 5), "nsamp", len(res["samples"]), "last", res["samples"][-1]["particles"][0]["pos"], "pred_last", pred[-1]["particles"][0]["pos"])
    # time-resolved error
    for t_stop in (5, 10, 20, 30):
        sub = [s for s in res["samples"] if s["t"] <= t_stop + 1e-9]
        print("   t<=", t_stop, round(ns["traj_error"](pred, sub, 10.0), 5))
