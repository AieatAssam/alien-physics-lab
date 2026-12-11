# Writes lab-c round-1 research requests for 2026-12-11 (research account, 40-credit allowance).
# Usage: python3 make_requests_2026-12-11_r1.py <repo_root>   (needs numpy, runs the pair-law predictions first)
import json, os, sys, math, importlib.util
ROOT = sys.argv[1]
OUT = os.path.join(ROOT, "out/requests/2026-12-11/r1/lab-c")
os.makedirs(OUT, exist_ok=True)
RESEARCH_MAX = 40.0
K = 0.02
spent = 0.0

def part(sp, pos, vel):
    return {"species": sp, "pos": pos, "vel": vel}

def write(num, purpose, parts, T, dt, instruments=("tracker",)):
    global spent
    c = 1 + K * len(parts) * T
    spent += c
    req = {"request_id": f"2026-12-11/r1/lab-c/{num}", "lab": "lab-c", "account": "research",
           "purpose": purpose, "setup": {"particles": parts, "duration": T, "sample_dt": dt},
           "instruments": list(instruments)}
    with open(os.path.join(OUT, f"{num}.json"), "w") as f:
        json.dump(req, f, indent=2); f.write("\n")
    print(num, f"cost {c:.2f}")

write("001", "Replicate of 2026-12-10 r3/003 (A-C staggered, speed 1.5, T30) with y raised by 0.3. That run's RMSE/L rose from 0.005 (t<=10) to 0.049 (t 25-30). Law (P-0036 pairs) predicts RMSE/L <= 0.008 flat. Falsifier: RMSE/L over T30 above 0.024 again, with the same rising trend.",
      [part("A", [2.0, 4.3], [1.5, 0.0]), part("C", [8.0, 6.3], [-1.5, 0.0])], 30.0, 0.02)
write("002", "A-C staggered as r3/003 at speed 1.0 each, T30: drift vs speed. Law predicts min sep 3.26 and no contact. Falsifier: RMSE/L over T30 above 0.012, or a late drift like r3/003 (last 5 units above 0.02).",
      [part("A", [2.0, 4.0], [1.0, 0.0]), part("C", [8.0, 6.0], [-1.0, 0.0])], 30.0, 0.02)
write("003", "B-C staggered at speed 1.5 each, T30 (exam duration). B-C has only T<=10 evidence; the law predicts min sep 2.35 (no contact). Falsifier: RMSE/L over T30 above 0.024.",
      [part("B", [2.0, 4.3], [1.5, 0.0]), part("C", [8.0, 6.3], [-1.5, 0.0])], 30.0, 0.02)
write("004", "Same-species control at moderate separation: A-A perpendicular velocities 0.8, initial sep 5.0, T30. Law predicts min sep 2.41 and no contact. P-0047's domain lists species A and C and would judge A-A pairs in-domain; this tests whether A-A pairs without a close approach follow the law. Falsifier: RMSE/L over T30 above 0.024.",
      [part("A", [2.5, 5.0], [0.0, 0.8]), part("A", [7.5, 5.0], [0.0, -0.8])], 30.0, 0.02)
write("005", "C-C perpendicular velocities 1.0, initial sep 5.0, T10. Law predicts min sep 4.29 (no approach). Same-species control for C-C at moderate separation. Falsifier: RMSE/L over T10 above 0.024.",
      [part("C", [2.5, 5.0], [0.0, 1.0]), part("C", [7.5, 5.0], [0.0, -1.0])], 10.0, 0.01)
write("006", "Four mixed particles A, C, B, C, no predicted contact: speeds 0.3, sides 6 to 9 apart, T30. Law predicts min pair sep 5.39 (B-C) and no contact. Tests the pair-summed law for four species-mixed bodies over exam duration. Falsifier: RMSE/L over T30 above 0.024.",
      [part("A", [1.5, 1.5], [0.3, 0.0]), part("C", [8.5, 1.5], [0.0, 0.3]), part("B", [8.5, 8.5], [-0.3, 0.0]), part("C", [1.5, 8.5], [0.0, -0.3])], 30.0, 0.02)
write("007", "A-C head-on at separation 5.0, speed 1.5 each, T30: geometry replicate of r3/003 at head-on. Tests whether the late drift depends on direction of approach. Falsifier: RMSE/L over T30 above 0.024.",
      [part("A", [2.5, 5.0], [1.5, 0.0]), part("C", [7.5, 5.0], [-1.5, 0.0])], 30.0, 0.02)
write("008", "Replicate of r3/003 with x shifted by 0.3 (A at 2.3, C at 8.3), speed 1.5, T30: second independent replicate of the late drift. Falsifier: RMSE/L over T30 above 0.024.",
      [part("A", [2.3, 4.0], [1.5, 0.0]), part("C", [8.3, 6.0], [-1.5, 0.0])], 30.0, 0.02)
print(f"research spend {spent:.2f} of {RESEARCH_MAX}")
assert spent <= RESEARCH_MAX
