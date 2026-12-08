# Scorer for 2026-12-08/r2/lab-c 001-008 (contact-overshoot round).
# Reads results JSON only. Reports per-pair separation summaries.
import json, math, sys, os
BASE = "/home/runner/work/alien-physics-lab/alien-physics-lab/results/2026-12-08/r2/lab-c"
L = 10.0

def load(n):
    with open(os.path.join(BASE, f"{n:03d}.json")) as f:
        return json.load(f)

def pair_series(res):
    out = []
    for s in res["samples"]:
        ps = s["particles"]
        out.append((s["t"], ps))
    return out

def summarize(n, label):
    res = load(n)
    ser = pair_series(res)
    npart = len(ser[0][1])
    pairs = [(i, j) for i in range(npart) for j in range(i + 1, npart)]
    print(f"== run {n:03d}: {label}  samples={len(ser)} T_end={ser[-1][0]} events={len(res.get('events', []))}")
    for (i, j) in pairs:
        si = ser[0][1][i]["species"]; sj = ser[0][1][j]["species"]
        seps = []
        for t, ps in ser:
            a = ps[i]["pos"]; b = ps[j]["pos"]
            seps.append((t, math.dist(a, b)))
        s0 = seps[0][1]
        first_contact = next((t for t, d in seps if d < 0.5), None)
        min_sep = min(d for _, d in seps)
        if first_contact is None:
            post_max = None
        else:
            post = [(t, d) for t, d in seps if t >= first_contact]
            tmax, dmax = max(post, key=lambda x: x[1])
            post_max = (dmax, tmax)
        mx = max(seps, key=lambda x: x[1])
        print(f"  pair {i}{sj}-{j}{si}: start={s0:.3f} min={min_sep:.3f} "
              f"contact_t={first_contact} post_max={None if post_max is None else (round(post_max[0],3), post_max[1])} "
              f"global_max={round(mx[1],3)} at t={mx[0]}")
    return res, ser

if __name__ == "__main__":
    labels = {
        1: "A-A diag c(5,5) sep1.5 T4",
        2: "A-A diag c(5,5) sep2.5 T4",
        3: "C-C diag c(5,5) sep2.0 T4",
        4: "B-B diag c(5,5) sep3.0 T4",
        5: "A,B,C triangle side2.0 T4",
        6: "A-A diag c(5,5) sep2.0 T10 dt0.05",
        7: "A-A diag c(4,6) sep1.5 T4",
        8: "A-C diag c(5,5) sep2.0 T4",
    }
    for n in range(1, 9):
        summarize(n, labels[n])
