"""Score the pre-registered C-C third-separation test (2027-01-01/r2/lab-c/001, 002).
Usage: python3 -I score_cc_third_sep_2027-01-01.py <repo_root>
Stdlib only. Uses tracker separations; reports first t with sep < 0.3 and min sep."""
import json, math, sys, os

root = sys.argv[1]
prereg = json.load(open(os.path.join(root, "labs/lab-c/analysis/prereg_cc_third_sep_2027-01-01.json")))
runs = {"2027-01-01/r2/lab-c/001": "1.5", "2027-01-01/r2/lab-c/002": "3.0"}
for rid, key in runs.items():
    res = json.load(open(os.path.join(root, "results", rid + ".json")))
    pr = prereg["law_C"][key]
    seps = []
    for s in res["samples"]:
        p0, p1 = s["particles"][0]["pos"], s["particles"][1]["pos"]
        seps.append((s["t"], math.dist(p0, p1)))
    first = next((t for t, d in seps if d < 0.3), None)
    tmin, dmin = min(seps, key=lambda x: x[1])
    print(f"{rid} r0={key} status={res.get('status')}")
    print(f"  tracker first sep<0.3 at t={first}  (law C {pr['law_C_t_first_sep_below_0.3']})")
    print(f"  tracker min sep {dmin:.3f} at t={tmin:.2f}  (law C {pr['law_C_min_sep']} at {pr['law_C_t_min']})")
    print(f"  sep at t=0: {seps[0][1]:.3f}; sep at t=0.5: {[round(d,3) for t,d in seps if abs(t-0.5)<1e-9]}")
    print(f"  fails falsifier? first-t diff>0.3: {first is None or abs(first-pr['law_C_t_first_sep_below_0.3'])>0.3}; min-sep diff>0.3: {abs(dmin-pr['law_C_min_sep'])>0.3}")
