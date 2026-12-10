# Writes lab-c round-2 requests for 2026-12-10 (stdlib only).
# Review account (cites P-0045): five in-domain B-B runs, all initial separations in [7.0, 8.5].
# Research account: staggered fast-pair controls and far-C range checks.
import json, os, sys
ROOT = sys.argv[1]
OUT = os.path.join(ROOT, "out/requests/2026-12-10/r2/lab-c")
os.makedirs(OUT, exist_ok=True)

def part(sp, pos, vel):
    return {"species": sp, "pos": pos, "vel": vel}

def write(num, account, purpose, parts, T, dt, cites=None):
    req = {
        "request_id": f"2026-12-10/r2/lab-c/{num}",
        "lab": "lab-c",
        "account": account,
        "purpose": purpose,
        "setup": {"particles": parts, "duration": T, "sample_dt": dt},
        "instruments": ["tracker"],
    }
    if cites:
        req["cites_paper"] = cites
    with open(os.path.join(OUT, f"{num}.json"), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")

REV = "Review of P-0045 (lab-a, B-B pair, sep 7-8.5). In domain: species B only, 2 particles, initial sep in [7, 8.5]. Pre-registered: falsified if error > 3 x 0.007 = 0.021. Tracker only."
write("101", "review", REV + " Head-in start, relative speed 1.0 (each 0.5), sep 8.45. Model predicts closing to sep < 0.05 at t 19.", 
      [part("B", [0.775, 5.0], [0.5, 0.0]), part("B", [9.225, 5.0], [-0.5, 0.0])], 30.0, 0.025, "P-0045")
write("102", "review", REV + " Rest infall, sep 8.45 (zero initial velocity). Model predicts closing to sep < 0.05 at t 14.",
      [part("B", [0.775, 5.0], [0.0, 0.0]), part("B", [9.225, 5.0], [0.0, 0.0])], 30.0, 0.025, "P-0045")
write("103", "review", REV + " Sub-circular tangential start (0.5x the circular relative speed), sep 8.45. Model predicts a periapsis near 0.33 at t 16.6.",
      [part("B", [0.775, 5.0], [0.0, 0.15]), part("B", [9.225, 5.0], [0.0, -0.15])], 30.0, 0.025, "P-0045")
write("104", "review", REV + " Fast outward start, speed 1.5 each, sep 7.05. Model predicts the pair turns back and reaches sep < 0.05 at t 10.",
      [part("B", [1.475, 5.0], [-1.5, 0.0]), part("B", [8.525, 5.0], [1.5, 0.0])], 30.0, 0.025, "P-0045")
write("105", "review", REV + " Super-circular tangential start (1.3x circular), sep 8.45. Model predicts a periapsis near 0.13 at t 25.",
      [part("B", [0.775, 5.0], [0.0, 0.388]), part("B", [9.225, 5.0], [0.0, -0.388])], 30.0, 0.025, "P-0045")

# Research: staggered fast-pair controls (min sep above 2.5 under the P-0036 law, so the sub-2.5 weakness is not in play)
write("001", "research", "Fast repulsive B-C, staggered (B (2,4) at +1.5 x, C (8,6) at -1.5 x), sep 6.33, T4. Separates speed from the close approach of r2/002 (min 1.28). P-0036 pair law predicts min sep 2.63. Pre-registered: RMSE/L <= 0.01 for t<=4 and min sep > 2.5.",
      [part("B", [2.0, 4.0], [1.5, 0.0]), part("C", [8.0, 6.0], [-1.5, 0.0])], 4.0, 0.01)
write("002", "research", "Fast repulsive A-C, same staggered geometry as 001 (A (2,4) at +1.5 x, C (8,6) at -1.5 x), T4. Mixed-species control for 001. P-0036 predicts min sep 3.03. Pre-registered: RMSE/L <= 0.01 for t<=4 and min sep > 2.5.",
      [part("A", [2.0, 4.0], [1.5, 0.0]), part("C", [8.0, 6.0], [-1.5, 0.0])], 4.0, 0.01)
write("003", "research", "Rest control for 001: B (2,4) and C (8,6) at rest, sep 6.33, T4. Tests the B-C baseline at this geometry without speed. Prediction: repulsive drift, min sep = initial 6.33.",
      [part("B", [2.0, 4.0], [0.0, 0.0]), part("C", [8.0, 6.0], [0.0, 0.0])], 4.0, 0.01)
write("004", "research", "Far-C range scan, distance 4.8: A-B diagonal sep 2 centred (5,5) at rest, C at (0.2,5), distance 4.8 from the pair centre. Between r3/003 (4.0, no suppression, max 8.83) and the 5.66 run (max 2.47 from notebook). Pre-registered: post-contact A-B max sep < 5.0 means C still suppresses at 4.8.",
      [part("A", [4.2929, 4.2929], [0.0, 0.0]), part("B", [5.7071, 5.7071], [0.0, 0.0]), part("C", [0.2, 5.0], [0.0, 0.0])], 4.0, 0.01)
write("005", "research", "Far-C range scan, distance 5.3: A-B diagonal sep 2 centred (5.6,5) at rest, C at (0.3,5), distance 5.3 from the pair centre. Pre-registered: post-contact A-B max sep < 5.0 means suppression holds at 5.3; > 8 means the range ends between 4.0 and 5.3.",
      [part("A", [4.8929, 4.2929], [0.0, 0.0]), part("B", [6.3071, 5.7071], [0.0, 0.0]), part("C", [0.3, 5.0], [0.0, 0.0])], 4.0, 0.01)
write("006", "research", "Fast repulsive A-C, staggered, extended to T10: as 002 with the duration raised to 10. Tests whether the speed-1.5 A-C law holds beyond T4 through wall bounces. Pre-registered: RMSE/L <= 0.01 for t<=10 and min sep > 2.5.",
      [part("A", [2.0, 4.0], [1.5, 0.0]), part("C", [8.0, 6.0], [-1.5, 0.0])], 10.0, 0.01)
print("wrote", len(os.listdir(OUT)), "requests to", OUT)
