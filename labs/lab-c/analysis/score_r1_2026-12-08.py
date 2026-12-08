# Score 2026-12-08/r1/lab-c/001-004 against predictions_r1_2026-12-08.json (pre-registered).
import json, math, sys, os
base = sys.argv[1]
runs = {"001": ("A-A diag", 3.0, 2.2), "002": ("A-A anti-diag", 3.0, 2.2),
        "003": ("A-B diag", 3.0, 2.2), "004": ("B-B diag", 3.0, 2.2)}
for rid, (name, pred, fals) in runs.items():
    d = json.load(open(os.path.join(base, rid + ".json")))
    seps = []
    for smp in d["samples"]:
        p = {q["id"]: q["pos"] for q in smp["particles"]}
        seps.append((smp["t"], math.dist(p[0], p[1])))
    init = sum(x for _, x in seps[:5]) / 5
    tc = next((t for t, x in seps if x < 0.5), None)
    minsep = min(x for _, x in seps)
    if tc is None:
        print(f"{rid} {name}: no contact (min sep {minsep:.3f}); init {init:.2f}"); continue
    post = [(t, x) for t, x in seps if t >= tc]
    mx, tmx = max((x, t) for t, x in post)
    tend = seps[-1][0]
    verdict = "overshoot (>= pred)" if mx >= pred else ("FALSIFIER (< 2.2)" if mx < fals else "between")
    censored = "censored (max at window end)" if abs(tmx - tend) < 1e-9 else ""
    print(f"{rid} {name}: init {init:.2f} first_contact t={tc:.2f} min_sep={minsep:.3f} "
          f"post_max={mx:.2f} at t={tmx:.2f} over_init={mx-init:+.2f} cost={d['cost']} {verdict} {censored}")
    # sample trajectory summary: sep every 0.5
    print("   sep(t):", " ".join(f"{t:.1f}:{x:.2f}" for t, x in seps if abs(t*10-round(t*10))<1e-6 and round(t*10)%5==0))
