import json, math, os
BASE = "/home/runner/work/alien-physics-lab/alien-physics-lab"
for n in range(4, 27):
    k = f"{n:03d}"
    rq = json.load(open(f"{BASE}/requests/2027-01-01/r1/lab-a/{k}.json"))
    rs = json.load(open(f"{BASE}/results/2027-01-01/r1/lab-a/{k}.json"))
    P = rq["setup"]["particles"]
    sp = "".join(p["species"] for p in P)
    S = rs["samples"]
    r0 = math.dist(S[0]["particles"][0]["pos"], S[0]["particles"][1]["pos"]) if len(P) == 2 else float('nan')
    rl = math.dist(S[-1]["particles"][0]["pos"], S[-1]["particles"][1]["pos"]) if len(P) == 2 else float('nan')
    print(k, sp, "N", len(P), "dur", rq["setup"]["duration"], "dt", rq["setup"]["sample_dt"], "nsamp", len(S), "cost", rs.get("cost"), "budget", rs.get("budget_remaining"), "ev", len(rs.get("events", [])), f"r0={r0:.3f} rend={rl:.3f}", rs.get("status", ""))
