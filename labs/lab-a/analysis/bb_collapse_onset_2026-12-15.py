"""Where does the K-table law first depart from measured B-B collapse runs?
Uses existing data only (no credits). Runs 2026-12-12/r3/lab-a 001 (rest r0 8.5), 003 (rest r0 8.75),
005 (radial inward 0.15 r0 8.5). Prints time, measured separation, law separation and per-sample error.
Run: python3 -I bb_collapse_onset_2026-12-15.py"""
import importlib.util, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("ta", os.path.join(ROOT, "labs/lab-a/analysis/triple_additivity_2026-12-13.py"))
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)

for rid in ["2026-12-12/r3/lab-a/001", "2026-12-12/r3/lab-a/003", "2026-12-12/r3/lab-a/005"]:
    req, meas = ta.load(rid)
    law = ta.run(req)
    print(rid, "| overall t<=30 RMSE/L", f"{ta.rmse_upto(law, meas, range(2), 30):.4f}")
    first_err = None; first_sep = None
    rows = []
    for t in sorted(meas):
        if t not in law or round(t * 20) % 20 != 0: continue  # print every 1.0 time unit
        ms = math.dist(meas[t][0], meas[t][1]); ls = math.dist(law[t][0], law[t][1])
        e = math.sqrt(sum((law[t][i][k] - meas[t][i][k]) ** 2 for i in range(2) for k in range(2)) / 4) / ta.L
        rows.append(f"t={t:5.1f} sep_meas={ms:5.2f} sep_law={ls:5.2f} err={e:.4f}")
    print("\n".join(rows[:31]))
    # first time the measured separation drops below 5 (where K is extrapolated in the table's lower end)
    below = [t for t in sorted(meas) if math.dist(meas[t][0], meas[t][1]) < 5.0]
    print("first t with measured sep < 5:", below[0] if below else None)
    print()
