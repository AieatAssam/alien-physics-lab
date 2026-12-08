import json, math, sys
R = "/home/runner/work/alien-physics-lab/alien-physics-lab"
pre = json.load(open(f"{R}/labs/lab-b/analysis/prereg_round3_2026-12-07.json"))
L = 10.0
for run in pre["runs"][:4]:
    rid = run["request_id"]
    res = json.load(open(f"{R}/results/2026-12-07/r3/lab-b/{rid.split('/')[-1]}.json"))
    meas = {round(s["t"], 4): [p["pos"] for p in s["particles"]] for s in res["samples"]}
    out = [rid]
    for h in ["H_flat", "H_inv2"]:
        pr = run["predictions"][h]
        se, n = 0.0, 0
        for smp in pr["samples_every10"]:
            t = round(smp["t"], 4)
            if t not in meas or t == 0.0:
                continue
            for pm, pp in zip(meas[t], smp["pos"]):
                se += (pm[0]-pp[0])**2 + (pm[1]-pp[1])**2
                n += 2
        rmse = math.sqrt(se/n) if n else float("nan")
        out.append(f"{h}: rmse/L={rmse/L:.5f} (over {n} coords)")
    # measured min pair separation
    ms = min(math.dist(p[0], p[1]) for p in meas.values()) if False else min(math.dist(v[0], v[1]) for v in meas.values())
    out.append(f"meas_min_sep={ms:.3f}")
    # measured separation at t=0.4 and fitted K-scale proxy: change in separation
    t0 = min(meas); tN = max(meas)
    d0 = math.dist(meas[t0][0], meas[t0][1]); dN = math.dist(meas[tN][0], meas[tN][1])
    out.append(f"sep t0={d0:.3f} tN={dN:.3f} tN_t={tN}")
    out.append(f"pred_sep_end flat={math.dist(run['predictions']['H_flat']['samples_every10'][-1]['pos'][0], run['predictions']['H_flat']['samples_every10'][-1]['pos'][1]):.3f} inv2={math.dist(run['predictions']['H_inv2']['samples_every10'][-1]['pos'][0], run['predictions']['H_inv2']['samples_every10'][-1]['pos'][1]):.3f}")
    print(" | ".join(out))
