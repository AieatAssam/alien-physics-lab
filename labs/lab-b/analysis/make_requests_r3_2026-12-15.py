"""Write round-3 requests for lab-b (2026-12-15). Usage: python3 -I make_requests_r3_2026-12-15.py <out_root>"""
import json, os, sys
root = sys.argv[1]
d = os.path.join(root, "requests/2026-12-15/r3/lab-b")
os.makedirs(d, exist_ok=True)
DUR, DT = 30.0, 0.02
reqs = {
 "001": dict(purpose="Bound A-A orbit, r0 7, tangential 0.6 each way, predicted pericentre 2.81 (flat K, no core). Tests whether the P-0037 K table holds over a long bound orbit when the pair never enters the core (min sep >= 2.5). Pre-registered: RMSE/L <= 0.01 to T30.",
             parts=[("A", [1.5, 5.0], [0.0, -0.6]), ("A", [8.5, 5.0], [0.0, 0.6])]),
 "002": dict(purpose="Bound B-B orbit, r0 8, tangential 0.3 each way, predicted pericentre 2.98 (flat K). Species test of the same long-orbit question for B. Pre-registered: RMSE/L <= 0.01 to T30.",
             parts=[("B", [1.0, 5.0], [0.0, -0.3]), ("B", [9.0, 5.0], [0.0, 0.3])]),
 "003": dict(purpose="A-C repulsive pair, start sep 3.0, moving apart, T30. Tests the K table at 3.0 (below P-0037's A-A range) for a mixed-species pair over a long run. Predicted min sep 3.00 (at start); walls reflect. Pre-registered: RMSE/L <= 0.01 to T30.",
             parts=[("A", [4.0, 5.0], [0.0, 0.5]), ("C", [7.0, 5.0], [0.0, -0.5])]),
}
for nnn, r in reqs.items():
    obj = {
        "request_id": "2026-12-15/r3/lab-b/" + nnn,
        "lab": "lab-b",
        "account": "research",
        "purpose": r["purpose"],
        "setup": {
            "particles": [{"species": s, "pos": p, "vel": v} for s, p, v in r["parts"]],
            "duration": DUR,
            "sample_dt": DT,
        },
        "instruments": ["tracker"],
    }
    json.dump(obj, open(os.path.join(d, nnn + ".json"), "w"), indent=2)
    print("wrote", nnn, "cost", round(1 + 0.02 * len(r["parts"]) * DUR, 2))
