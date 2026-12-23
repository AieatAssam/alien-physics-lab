import importlib.util, json, math, sys
spec = importlib.util.spec_from_file_location("p52", "/home/runner/work/alien-physics-lab/alien-physics-lab/papers/P-0052/model.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.N_MAX = 5
base = "/home/runner/work/alien-physics-lab/alien-physics-lab"
for k in ["001","002","003"]:
    req = json.load(open(f"{base}/requests/2026-12-22/r3/lab-keystone/{k}.json"))
    res = json.load(open(f"{base}/results/2026-12-22/r3/lab-keystone/{k}.json"))
    pred = m.predict(req["setup"])
    se=0.0; cnt=0; mins=1e9
    for ps, pp in zip(res["samples"], pred):
        meas={q["id"]:q["pos"] for q in ps["particles"]}
        for q in pp["particles"]:
            mp=meas[q["id"]]
            se += (q["pos"][0]-mp[0])**2 + (q["pos"][1]-mp[1])**2; cnt+=1
    rmse = math.sqrt(se/(2*cnt))
    print(k, "n_samples", len(res["samples"]), len(pred), "RMSE/L", round(rmse/10.0,4))
