"""Writes 2026-12-25/r3 lab-c requests: grant main event 001 (the proposal) and research 002-010."""
import json, os, sys
root = sys.argv[1]
D = os.path.join(root, "out/requests/2026-12-25/r3/lab-c")
os.makedirs(D, exist_ok=True)
def P(s, x, y, vx=0.0, vy=0.0):
    return {"species": s, "pos": [x, y], "vel": [vx, vy]}
reqs = {
 "001": ("grant", "Grant main event (proposal lab-c 2026-12-25, won 2026-12-25): eight mixed A/B/C particles, rows counter-streaming at 0.25, spacing 0.7 in row and between rows, T 30, tracker dt 0.015. Pre-registered: falsified if the bounded law's RMSE/L > 0.03 over t <= 10 while the unscaled law stays within 0.015.",
   {"particles": [P("A",4.0,4.0,0.25),P("B",4.7,4.0,0.25),P("C",5.4,4.0,0.25),P("A",6.1,4.0,0.25),
                  P("B",4.0,4.7,-0.25),P("C",4.7,4.7,-0.25),P("A",5.4,4.7,-0.25),P("B",6.1,4.7,-0.25)],
    "duration": 30.0, "sample_dt": 0.015}),
 "002": ("research", "Pre-contact attraction, A-B at rest, sep 2.0 (dt 0.01, T 1.0): tests whether the attractive A-B pre-contact law holds at rest before the close pass that failed in 2026-12-24/r3/002. Pre-registered prediction: bounded law error <= 0.010 at t <= 0.8, before predicted min sep 0.03 at t 0.83.",
   {"particles": [P("A",4.0,5.0),P("B",6.0,5.0)], "duration": 1.0, "sample_dt": 0.01}),
 "003": ("research", "Same-species attraction, A-A at rest, sep 2.0 (T 1.0). Tests whether same-species attractive pairs follow the same pre-contact law as A-B. Pre-registered: bounded law error <= 0.010 at t <= 0.6.",
   {"particles": [P("A",4.0,5.0),P("A",6.0,5.0)], "duration": 1.0, "sample_dt": 0.01}),
 "004": ("research", "Same-species attraction, B-B at rest, sep 2.0 (T 1.0). Pre-registered: bounded law error <= 0.010 at t <= 0.6.",
   {"particles": [P("B",4.0,5.0),P("B",6.0,5.0)], "duration": 1.0, "sample_dt": 0.01}),
 "005": ("research", "Same-species attraction, C-C at rest, sep 2.0 (T 1.0). Pre-registered: bounded law error <= 0.010 at t <= 0.8.",
   {"particles": [P("C",4.0,5.0),P("C",6.0,5.0)], "duration": 1.0, "sample_dt": 0.01}),
 "006": ("research", "Repulsive A-C at contact distance, sep 0.7, at rest (T 2.0). Fills the sep-0.7 gap for A-C in the claim domain, which only had B-C at 0.70 to 0.73. Pre-registered: bounded law error <= 0.012 at t <= 2.",
   {"particles": [P("A",4.0,5.0),P("C",4.7,5.0)], "duration": 2.0, "sample_dt": 0.01}),
 "007": ("research", "A-B attraction, low speed head-on (0.1 each), sep 1.5 (T 2.0). Tests whether the 2026-12-24/r3/002 contact failure depends on closing speed. Model predicts close pass at t about 1.5 (min sep 0.011). Pre-registered: bounded law error <= 0.010 at t <= 1.0, before that pass.",
   {"particles": [P("A",4.25,5.0,0.1),P("B",5.75,5.0,-0.1)], "duration": 2.0, "sample_dt": 0.01}),
 "008": ("research", "A-B off-axis pass at impact 1.2, speed 0.3 each, sep 1.5 start (T 2.0). Attraction still closes the pair under the model (predicted close pass at t about 0.65). Pre-registered: bounded law error <= 0.010 at t <= 0.5, before that pass.",
   {"particles": [P("A",4.0,5.0,0.3,0.0),P("B",5.5,6.2,-0.3,0.0)], "duration": 2.0, "sample_dt": 0.01}),
 "009": ("research", "Same-species attraction in motion, A-A head-on at speed 0.3, sep 1.5 (T 1.0). Pre-registered: bounded law error <= 0.010 at t <= 0.3.",
   {"particles": [P("A",4.0,5.0,0.3,0.0),P("A",5.5,5.0,-0.3,0.0)], "duration": 1.0, "sample_dt": 0.01}),
 "010": ("research", "Same-species attraction in motion, C-C head-on at speed 0.3, sep 1.5 (T 1.0). Pre-registered: bounded law error <= 0.010 at t <= 0.4.",
   {"particles": [P("C",4.0,5.0,0.3,0.0),P("C",5.5,5.0,-0.3,0.0)], "duration": 1.0, "sample_dt": 0.01}),
}
for rid, (acct, purpose, setup) in reqs.items():
    obj = {"request_id": f"2026-12-25/r3/lab-c/{rid}", "lab": "lab-c", "account": acct,
           "purpose": purpose, "setup": setup, "instruments": ["tracker", "census"]}
    with open(os.path.join(D, f"{rid}.json"), "w") as f:
        json.dump(obj, f, indent=2); f.write("\n")
    n = len(setup["particles"]); T = setup["duration"]
    print(rid, acct, "cost", round(1 + 0.02 * n * T, 3), "purpose_len", len(purpose))
