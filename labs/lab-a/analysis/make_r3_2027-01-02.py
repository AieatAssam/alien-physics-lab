"""Round 3 (2027-01-02) research requests: in-domain test of P-0059 at its untested corner.
P-0059 domain: species A/B/C, 1 to 8 particles, every initial pairwise distance in [1.0, 9], duration to 30.
Its evidence has no 8-particle run with min separation below 1.57 and no 4-7 particle run.
Run from repo root: python3 -I out/labs/lab-a/analysis/make_r3_2027-01-02.py
Pre-registered: P-0059 full-run RMSE/L on these runs. Our own judge bar for 'replicates' is 3 x 0.6 = 1.8; we record the
t<=2 and full-run error, and report honestly against the paper's claimed 0.6 bound.
Budget: research 19.08 left. Planned cost 17.6 (G8 T10 x2 = 5.2, G8 T30 x1 = 6.8, G3 T30 x2 = 5.6)."""
import json, math, os

DATE, ROUND, LAB = "2027-01-02", "r3", "lab-a"
OUT = os.path.join("out", "requests", DATE, ROUND, LAB)
DT = 0.05

G8 = [  # 4x2 grid, spacing 1.1, min pair distance 1.1; mixed A/B/C; moving
    ("A", [2.0, 3.5], [0.40, 0.10]),
    ("B", [3.1, 3.5], [-0.30, 0.30]),
    ("C", [4.2, 3.5], [0.20, -0.40]),
    ("A", [5.3, 3.5], [-0.10, 0.40]),
    ("C", [2.0, 4.6], [0.35, -0.20]),
    ("B", [3.1, 4.6], [-0.40, -0.10]),
    ("A", [4.2, 4.6], [0.10, 0.35]),
    ("C", [5.3, 4.6], [-0.20, -0.35]),
]
G3 = [  # min pair distance 1.05; mixed A, B, C; moving
    ("A", [5.0, 5.0], [0.30, 0.20]),
    ("C", [6.05, 5.0], [-0.20, 0.30]),
    ("B", [5.5, 6.7], [0.00, -0.40]),
]

PLAN = [
    ("001", G8, 10.0, "8 mixed A/B/C moving, min separation 1.10 (P-0059 domain, untested band 1.0-1.57), T 10, repeat 1."),
    ("002", G8, 10.0, "Same as 001, repeat 2 (repeat check before trusting any error)."),
    ("003", G8, 30.0, "Same 8-particle layout, T 30 (full exam duration). Tests P-0059 long-run error at min separation 1.10."),
    ("004", G3, 30.0, "3 mixed A/B/C moving, min separation 1.05, T 30, repeat 1 (P-0059 has 3-particle runs at min sep 1.00 only with speeds 0.3)."),
    ("005", G3, 30.0, "Same as 004, repeat 2."),
]

def cost(n, T, k=0.02):
    return 1 + k * n * T

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    total = 0.0
    for num, layout, T, purpose in PLAN:
        parts = [{"species": s, "pos": p, "vel": v} for s, p, v in layout]
        dmin = min(math.dist(a["pos"], b["pos"]) for i, a in enumerate(parts) for b in parts[i + 1:])
        rq = {
            "request_id": f"{DATE}/{ROUND}/{LAB}/{num}",
            "lab": LAB,
            "account": "research",
            "purpose": purpose + f" dmin={dmin:.2f}.",
            "setup": {"particles": parts, "duration": T, "sample_dt": DT},
            "instruments": ["tracker", "census"],
        }
        total += cost(len(parts), T)
        with open(os.path.join(OUT, f"{num}.json"), "w") as f:
            json.dump(rq, f, indent=2)
            f.write("\n")
        print(num, len(parts), T, f"dmin={dmin:.3f}", f"cost={cost(len(parts), T):.2f}")
    print(f"total planned cost {total:.2f} of 19.08")
