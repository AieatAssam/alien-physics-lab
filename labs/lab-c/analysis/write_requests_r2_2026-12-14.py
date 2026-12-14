# Writes lab-c round-2 requests for 2026-12-14 (short-range K multiplier, repulsive pairs). Usage: python3 <this> <repo_root>
import json, os, sys
root = sys.argv[1]
out_dir = os.path.join(root, "out/requests/2026-12-14/r2/lab-c")
os.makedirs(out_dir, exist_ok=True)
DAY_RND = "2026-12-14/r2/lab-c"
def part(sp, pos, vel): return {"species": sp, "pos": pos, "vel": vel}
REQS = [
 ("001", "B-C repulsive pair at rest, r 1.5 at (5,5)/(6.5,5), T1.5. Measures the short-range K multiplier at r 1.5 "
         "(fits so far: s(1)=0.70, s(2)=0.90 on P-0036 K). Candidates: F_exp s=1-0.28exp(-(r-1)) and F_inv2 s=1-0.28/r^2 "
         "differ by 0.002 here; unscaled P-0036 differs by 0.006. Falsifier for both scaled forms: full RMSE/L above 0.012 over t<=1.5.",
  {"particles": [part("B", [5.0, 5.0], [0.0, 0.0]), part("C", [6.5, 5.0], [0.0, 0.0])], "duration": 1.5, "sample_dt": 0.005}),
 ("002", "A-C repulsive pair at rest, r 0.7 at (4.5,5)/(5.2,5), T1.0. Tail test below r 1: F_exp and F_inv2 differ by 0.007 "
         "and each differs from unscaled P-0036 by 0.026 to 0.033. Falsifier: full RMSE/L above 0.012 for the better of F_exp and F_inv2.",
  {"particles": [part("A", [4.5, 5.0], [0.0, 0.0]), part("C", [5.2, 5.0], [0.0, 0.0])], "duration": 1.0, "sample_dt": 0.005}),
 ("003", "B-C repulsive pair moving toward each other at 0.4 each, r 1.5 at (3,5)/(4.5,5), T2.0. Velocity-independence check of the "
         "short-range multiplier (run 001 is at rest). Predicted min separation 1.44. Falsifier: full RMSE/L above 0.012 for the better "
         "scaled form, which would mean a velocity term is needed.",
  {"particles": [part("B", [3.0, 5.0], [0.4, 0.0]), part("C", [4.5, 5.0], [-0.4, 0.0])], "duration": 2.0, "sample_dt": 0.005}),
 ("004", "A-C repulsive pair, A moving tangentially at 0.5 past C at rest, separation 1.2 along y, T2.0. Tests the multiplier for a "
         "non-radial velocity at r 1.2. Predicted pair differences: F_exp vs F_inv2 0.004, vs unscaled 0.014 to 0.018. "
         "Falsifier: full RMSE/L above 0.012 for the better scaled form.",
  {"particles": [part("A", [5.0, 3.0], [0.5, 0.0]), part("C", [5.0, 4.2], [0.0, 0.0])], "duration": 2.0, "sample_dt": 0.005}),
 ("005", "B-C repulsive pair at rest, r 0.5 at (5,5)/(5.5,5), T0.6. Tests the tail below r 1 at the spacing the exam often uses. "
         "F_exp vs F_inv2 differ by 0.029 and unscaled vs F_exp by 0.021. Falsifier: full RMSE/L above 0.012 for F_exp; "
         "if F_exp fails and F_inv2 holds, the tail is 1/r^2-like.",
  {"particles": [part("B", [5.0, 5.0], [0.0, 0.0]), part("C", [5.5, 5.0], [0.0, 0.0])], "duration": 0.6, "sample_dt": 0.005}),
]
for num, purpose, setup in REQS:
    assert len(purpose) <= 500, num
    req = {
        "request_id": f"2026-12-14/r2/lab-c/{num}",
        "lab": "lab-c",
        "account": "research",
        "purpose": purpose,
        "setup": setup,
        "instruments": ["tracker"],
    }
    with open(os.path.join(out_dir, num + ".json"), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")
print("wrote", len(REQS))
