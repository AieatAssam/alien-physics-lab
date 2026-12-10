# Writes lab-c round-3 requests for 2026-12-10 (stdlib + numpy for the P-0046 check).
# Research (budget 32.64 left today): 001-016 (A-C, B-C, A-A/C-C controls, triple and quad crowds).
# Review (budget 4.0 left today, cites P-0046): 101-102, two in-domain B-B runs, 2 x 1.96 = 3.92.
# Usage: python3 make_requests_2026-12-10_r3.py <repo_root>
import importlib.util, json, math, os, sys
import numpy as np
ROOT = sys.argv[1]
OUT = os.path.join(ROOT, "out/requests/2026-12-10/r3/lab-c")
os.makedirs(OUT, exist_ok=True)
K = 0.02
RESEARCH_MAX, REVIEW_MAX = 32.64, 4.0
spent = {"research": 0.0, "review": 0.0}

def part(sp, pos, vel):
    return {"species": sp, "pos": pos, "vel": vel}

def cost(n, T):
    return 1 + K * n * T

def write(num, account, purpose, parts, T, dt, cites=None):
    spent[account] += cost(len(parts), T)
    req = {"request_id": f"2026-12-10/r3/lab-c/{num}", "lab": "lab-c", "account": account,
           "purpose": purpose, "setup": {"particles": parts, "duration": T, "sample_dt": dt},
           "instruments": ["tracker"]}
    if cites:
        req["cites_paper"] = cites
    with open(os.path.join(OUT, f"{num}.json"), "w") as f:
        json.dump(req, f, indent=2); f.write("\n")

R = []
R.append(("001", "A-C head-on at separation 5.0, speed 1.5 each, T10. P-0036 pair law predicts min sep 2.17 and no contact. Falsifier: RMSE/L <= 0.01 over the run and min sep > 1.9.",
          [part("A", [2.5, 5.0], [1.5, 0.0]), part("C", [7.5, 5.0], [-1.5, 0.0])], 10.0, 0.01))
R.append(("002", "A-C receding from separation 4.0 at speed 1.5 each: both reach the walls near t 2, reflect, and return. Tests wall reflection at speed under a repulsive pair. Law predicts min sep 2.02 on the return. Falsifier: RMSE/L <= 0.01 over T10.",
          [part("A", [3.0, 5.0], [-1.5, 0.0]), part("C", [7.0, 5.0], [1.5, 0.0])], 10.0, 0.01))
R.append(("003", "A-C staggered as 2026-12-10 r2/002, extended to T30 (exam duration). Tests the speed-1.5 A-C law at long time. Law predicts min sep 3.03. Falsifier: RMSE/L <= 0.01 over T30 and min sep > 2.5.",
          [part("A", [2.0, 4.0], [1.5, 0.0]), part("C", [8.0, 6.0], [-1.5, 0.0])], 30.0, 0.02))
R.append(("004", "A-C pair at rest at separation 5.0 for T30. P-0036 covers at-rest pairs only to T2. Law predicts repulsion to the walls and return, with min sep 5.00 (the initial value). Falsifier: RMSE/L <= 0.01 over T30.",
          [part("A", [2.5, 5.0], [0.0, 0.0]), part("C", [7.5, 5.0], [0.0, 0.0])], 30.0, 0.02))
R.append(("005", "Replicate of 2026-12-10 r2/001 (B-C staggered, speed 1.5) with both y coordinates raised by 0.5. Tests whether the measured min sep 2.48 (law 2.63) is tracker noise. Falsifier: RMSE/L <= 0.01 for t<=4 and min sep > 2.5.",
          [part("B", [2.0, 4.5], [1.5, 0.0]), part("C", [8.0, 6.5], [-1.5, 0.0])], 4.0, 0.01))
R.append(("006", "B-C staggered as 2026-12-10 r2/001, extended to T10 (wall bounces). Law predicts min sep 2.63. Falsifier: RMSE/L <= 0.01 over T10.",
          [part("B", [2.0, 4.0], [1.5, 0.0]), part("C", [8.0, 6.0], [-1.5, 0.0])], 10.0, 0.01))
R.append(("007", "Three moving particles A, C, B, mixed: A-C and B-C repel, A-B attracts. Law predicts A-B contact (min 0.11) and C-B min 2.24 by T10. Falsifier: RMSE/L <= 0.01 for t<=2, before the predicted A-B approach.",
          [part("A", [2.0, 2.0], [1.0, 0.0]), part("C", [8.0, 2.0], [-1.0, 0.0]), part("B", [5.0, 7.0], [0.0, -0.5])], 10.0, 0.01))
R.append(("008", "Four moving particles A, B, C, C. Law predicts A-B contact (min 0.20) and C-C contact (0.06) by T10. Falsifier: RMSE/L <= 0.01 for t<=1, before the first predicted approach.",
          [part("A", [1.5, 1.5], [0.8, 0.2]), part("B", [8.5, 1.5], [-0.6, 0.5]), part("C", [1.5, 8.5], [0.4, -0.8]), part("C", [8.5, 8.5], [-0.5, -0.5])], 10.0, 0.01))
R.append(("009", "The quad of 008 at T30 (exam duration). Law predicts contact (A-B 0.03, C-C 0.06). Falsifier: RMSE/L <= 0.01 for t<=1.",
          [part("A", [1.5, 1.5], [0.8, 0.2]), part("B", [8.5, 1.5], [-0.6, 0.5]), part("C", [1.5, 8.5], [0.4, -0.8]), part("C", [8.5, 8.5], [-0.5, -0.5])], 30.0, 0.02))
R.append(("010", "A-C head-on at separation 6.9 (upper edge of P-0047's range), speed 1.5 each, T10. Law predicts min sep 2.33. Falsifier: RMSE/L <= 0.01 over T10 and min sep > 2.0.",
          [part("A", [2.05, 5.0], [1.5, 0.0]), part("C", [8.95, 5.0], [-1.5, 0.0])], 10.0, 0.01))
R.append(("011", "A-C at separation 4.0 with both velocities perpendicular to the separation (A +1.5 in y, C -1.5 in y): a repulsion-driven curved path, no head-on approach. Law predicts min sep 4.00. Falsifier: RMSE/L <= 0.01 over T10.",
          [part("A", [3.0, 5.0], [0.0, 1.5]), part("C", [7.0, 5.0], [0.0, -1.5])], 10.0, 0.01))
R.append(("012", "A-C head-on at separation 3.5, speed 1.5 each, T4: the lower edge at high speed. Law predicts min sep 1.92. Falsifier: RMSE/L <= 0.01 for t<=4 and min sep within 0.1 of 1.92.",
          [part("A", [3.25, 5.0], [1.5, 0.0]), part("C", [6.75, 5.0], [-1.5, 0.0])], 4.0, 0.01))
R.append(("013", "Same-species control: A-A staggered as 2026-12-10 r2/002. A-A is attractive under the same charge-mass law (predicted min sep 0.52). Falsifier: RMSE/L <= 0.01 for t<=2.",
          [part("A", [2.0, 4.0], [1.5, 0.0]), part("A", [8.0, 6.0], [-1.5, 0.0])], 10.0, 0.01))
R.append(("014", "Same-species control: C-C staggered as 2026-12-10 r2/002 (predicted min sep 1.02). Falsifier: RMSE/L <= 0.01 for t<=2.",
          [part("C", [2.0, 4.0], [1.5, 0.0]), part("C", [8.0, 6.0], [-1.5, 0.0])], 10.0, 0.01))
R.append(("015", "Three moving particles A, C, C: A-C repels, C-C attracts. Law predicts C-C min 0.18 and A-C min 3.32 by T10. Falsifier: RMSE/L <= 0.01 for t<=2.",
          [part("A", [2.0, 2.0], [1.0, 0.0]), part("C", [8.0, 2.0], [-1.0, 0.0]), part("C", [5.0, 7.0], [0.0, -0.5])], 10.0, 0.01))
R.append(("016", "B-C head-on at separation 8.0, speed 1.5 each, T10. Law predicts min sep 1.70. Tests B-C at the far edge at high speed. Falsifier: RMSE/L <= 0.01 for t<=4 and min sep > 1.5.",
          [part("B", [1.0, 5.0], [1.5, 0.0]), part("C", [9.0, 5.0], [-1.5, 0.0])], 10.0, 0.01))
for num, purpose, parts, T, dt in R:
    write(num, "research", purpose, parts, T, dt)

# Review account: P-0046 (lab-a), two in-domain B-B runs at T 24 (cost 1.96 each)
REV = "Review of P-0046 (lab-a, B-B pair, initial sep 7-9, T30). In domain: species B only, 2 particles, initial separation inside [7, 9]. Pre-registered: falsified if both 101 and 102 exceed 3 x 0.007 = 0.021 (judged on P-0046's own predict()). Tracker only."
write("101", "review", REV + " Radial outward start at speed 1.5 each, separation 8.9: the high-speed radial start that P-0046 lists as untested. Both reach the walls within t 0.4, reflect, and return.",
      [part("B", [0.55, 5.0], [-1.5, 0.0]), part("B", [9.45, 5.0], [1.5, 0.0])], 24.0, 0.02, "P-0046")
write("102", "review", REV + " Rest infall, separation 8.98, zero initial velocity.",
      [part("B", [0.51, 5.0], [0.0, 0.0]), part("B", [9.49, 5.0], [0.0, 0.0])], 24.0, 0.02, "P-0046")

assert spent["research"] <= RESEARCH_MAX + 1e-9, spent
assert spent["review"] <= REVIEW_MAX + 1e-9, spent
print("research spend %.2f of %.2f; review spend %.2f of %.2f" % (spent["research"], RESEARCH_MAX, spent["review"], REVIEW_MAX))

# P-0046 predict() check on the two review designs (in domain, must not raise)
spec = importlib.util.spec_from_file_location("p46", os.path.join(ROOT, "papers/P-0046/model.py"))
p46 = importlib.util.module_from_spec(spec); spec.loader.exec_module(p46)
for num in ["101", "102"]:
    req = json.load(open(os.path.join(OUT, num + ".json")))
    S = p46.predict(req["setup"])
    d = [math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]) for s in S]
    tc = next((S[k]["t"] for k, x in enumerate(d) if x < 0.5), None)
    print(num, "P-0046 predicted min sep %.3f; first predicted approach below 0.5 at t=%s" % (min(d), tc))
print("wrote", len(os.listdir(OUT)), "request files to", OUT)
