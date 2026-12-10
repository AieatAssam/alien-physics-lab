"""Write lab-a round-2 research requests (2026-12-10). Run: python3 -I write_r2_2026-12-10.py
Each design is screened with the pair law (min/max separation over T=30) before writing.
"""
import importlib.util, json, math, os, sys
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
OUT = os.path.join(ROOT, "out/requests/2026-12-10/r2/lab-a")
sys.argv = sys.argv[:1]
spec = importlib.util.spec_from_file_location("s", os.path.join(ROOT, "out/labs/lab-a/analysis/score_generic_2026-12-10.py"))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
base6 = json.load(open(f"{ROOT}/requests/2026-12-08/r2/lab-a/001.json"))["setup"]["particles"]
base8 = json.load(open(f"{ROOT}/requests/2026-12-08/r2/lab-a/002.json"))["setup"]["particles"]
f = 0.99
ecc8 = [{"species": "A", "pos": base8[0]["pos"], "vel": [0.0, base8[0]["vel"][1] * f]},
        {"species": "B", "pos": base8[1]["pos"], "vel": [0.0, base8[1]["vel"][1] * f]}]
rest_ac = [{"species": "A", "pos": [1.5, 5.0], "vel": [0.0, 0.0]}, {"species": "C", "pos": [8.5, 5.0], "vel": [0.0, 0.0]}]
rest_bc = [{"species": "B", "pos": [1.5, 5.0], "vel": [0.0, 0.0]}, {"species": "C", "pos": [8.5, 5.0], "vel": [0.0, 0.0]}]
DESIGNS = [
 ("001", "CIRC_AB_r6_T30 repeat 1 of 2026-12-08 r2 001 (exact same setup, new noise). Second look at the A-B r0=6 point that anchors the A-B claim.", base6),
 ("002", "CIRC_AB_r8_T30 repeat 1 of 2026-12-08 r2 002 (exact same setup). Second look at the A-B r0=8 point that anchors the A-B claim.", base8),
 ("003", "ECC_AB_r8_T30 (f=0.99 of circular relative speed; law pericentre 6.70, apocentre 8.00). Tests A-B on a mild eccentric orbit inside [6,8], where 2026-12-08 r1 001 at r0=7 gave 0.0126.", ecc8),
 ("004", "ECC_AB_r8_T30 repeat of 003 (same setup). Pre-registered: pass if law RMSE/L <= 0.010 and null worse by >= 0.010.", ecc8),
 ("005", "REP_AC_rest_r7_T30: A and C at rest, repulsive pair (q_A q_C < 0), x-axis gap 7, T=30 with wall bounces. Tests the mixed repulsive pair at exam duration; no A-C T=30 run exists.", rest_ac),
 ("006", "REP_AC_rest_r7_T30 repeat of 005 (same setup).", rest_ac),
 ("007", "REP_BC_rest_r7_T30: B and C at rest, repulsive pair, x-axis gap 7, T=30 with wall bounces. No B-C run beyond T=6 exists.", rest_bc),
 ("008", "REP_BC_rest_r7_T30 repeat of 007 (same setup).", rest_bc),
]
os.makedirs(OUT, exist_ok=True)
for num, purpose, parts in DESIGNS:
    setup = {"particles": parts, "duration": 30.0, "sample_dt": 0.05}
    out = S.simulate({"setup": setup}, False)
    seps = [math.dist(v[0], v[1]) for v in out.values()]
    req = {
        "request_id": f"2026-12-10/r2/lab-a/{num}",
        "lab": "lab-a",
        "account": "research",
        "purpose": purpose[:500],
        "setup": setup,
        "instruments": ["tracker"],
    }
    with open(os.path.join(OUT, f"{num}.json"), "w") as fh:
        json.dump(req, fh, indent=2); fh.write("\n")
    sp = "".join(p["species"] for p in parts)
    print(num, sp, "min sep %.3f max %.3f" % (min(seps), max(seps)), "cost", 1 + 0.02 * len(parts) * 30.0)
