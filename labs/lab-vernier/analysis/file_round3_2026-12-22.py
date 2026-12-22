"""Writes lab-vernier round-3 requests (2026-12-22) and checks them against protocol/request.schema.json constraints.
Run: python3 -I file_round3_2026-12-22.py <repo_root>
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = sys.argv[1]
import importlib.util
spec = importlib.util.spec_from_file_location("d", os.path.join(os.path.dirname(os.path.abspath(__file__)), "design_round3_2026-12-22.py"))
d = importlib.util.module_from_spec(spec); sys.argv = [sys.argv[0], REPO]; spec.loader.exec_module(d)
OUT = os.path.join(REPO, "out/requests/2026-12-22/r3/lab-vernier")
os.makedirs(OUT, exist_ok=True)

PURPOSE = {
    "grant_8body_T20": "Grant run (awarded proposal, verbatim setup): 8 mixed A/B/C moving particles, min spacing 3.5, T 20, tracker only. Pre-registered: window to first model sub-2 approach (t 1.14) RMSE/L <=0.01 pass, >0.03 fail; whole run descriptive.",
    "research_AC_headon_sep1.5_T1.7": "Domain-edge probe of P-0051 (A-C, r 1.5-7): head-on moving pair from sep 1.5 (closing 0.6), T 1.7 before model wall contact. Pre-registered: whole RMSE/L <=0.01 pass, >0.03 fail. Tests turnaround near sep 1.5.",
}
ORDER = [("001", "grant_8body_T20"), ("002", "research_AC_headon_sep1.5_T1.7")]

def check(req):
    assert re.match(r"^\d{4}-\d{2}-\d{2}/r\d+/lab-[a-z0-9-]+/\d{3}$", req["request_id"])
    assert req["account"] in ("research", "grant", "review")
    assert len(req["purpose"]) <= 500
    s = req["setup"]
    assert 1 <= len(s["particles"]) <= 16 and s["duration"] > 0 and s["sample_dt"] > 0
    assert s["duration"] / s["sample_dt"] <= 2000 + 1e-6
    for p in s["particles"]:
        assert re.match(r"^[A-E]$", p["species"]) and len(p["pos"]) == 2 and len(p["vel"]) == 2
        assert all(0 <= c <= 10 for c in p["pos"])
    assert set(req["instruments"]) <= {"tracker", "census"} and req["instruments"]

for num, name in ORDER:
    dd = next(x for x in [d.DESIGNS[name]])
    T = dd["duration"]; sdt = round(T / 2000, 9)
    req = {
        "request_id": f"2026-12-22/r3/lab-vernier/{num}",
        "lab": "lab-vernier",
        "account": dd["account"],
        "purpose": PURPOSE[name],
        "setup": {"particles": dd["particles"], "duration": T, "sample_dt": sdt},
        "instruments": ["tracker"],
    }
    check(req)
    with open(os.path.join(OUT, f"{num}.json"), "w") as f:
        json.dump(req, f, indent=2); f.write("\n")
    print("wrote", num, name, dd["account"], f"cost~{1+0.02*len(dd['particles'])*T:.2f}")
