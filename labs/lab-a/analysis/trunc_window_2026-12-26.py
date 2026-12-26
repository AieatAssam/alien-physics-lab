import json, sys
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-a/analysis")
import sim2
R = "/home/runner/work/alien-physics-lab/alien-physics-lab/"
for rid in ["001", "003"]:
    req = json.load(open(R + f"requests/2026-12-25/r3/lab-a/{rid}.json"))
    res = json.load(open(R + f"results/2026-12-25/r3/lab-a/{rid}.json"))
    for T in [0.5, 1.0, 2.0, 3.0, 4.0, 8.0]:
        r2 = dict(res); r2["samples"] = [s for s in res["samples"] if s["t"] <= T + 1e-9]
        import tempfile, os
        fd, path = tempfile.mkstemp(suffix=".json", dir="/tmp/lab-a-an"); os.write(fd, json.dumps(r2).encode()); os.close(fd)
        h1 = sim2.score(R + f"requests/2026-12-25/r3/lab-a/{rid}.json", path, {"mode": "H1", "c_att": 1, "c_rep": 1})
        h2 = sim2.score(R + f"requests/2026-12-25/r3/lab-a/{rid}.json", path, {"mode": "H1", "c_att": 1, "c_rep": 0.6})
        os.remove(path)
        print(rid, "T<=", T, "H1 %.4f H2 %.4f" % (h1, h2))
