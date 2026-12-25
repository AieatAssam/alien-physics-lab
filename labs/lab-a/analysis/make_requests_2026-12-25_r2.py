"""Writes lab-a round-2 (2026-12-25) request files."""
import json, os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-25/r2/lab-a"
os.makedirs(ROOT, exist_ok=True)

def part(sp, pos, vel=(0.0, 0.0)):
    return {"species": sp, "pos": list(pos), "vel": list(vel)}

def write(nnn, account, purpose, parts, dur, dt=0.01, cites=None):
    req = {
        "request_id": f"2026-12-25/r2/lab-a/{nnn}",
        "lab": "lab-a",
        "account": account,
        "purpose": purpose,
        "setup": {"particles": parts, "duration": dur, "sample_dt": dt},
        "instruments": ["tracker"],
    }
    if cites:
        req["cites_paper"] = cites
    with open(os.path.join(ROOT, f"{nnn}.json"), "w") as f:
        json.dump(req, f, indent=2)
        f.write("\n")

# ---- research account: repulsive long-run (H2) and attractive shape at 1.0-1.2
write("001", "research", "A-C at rest, sep 0.6, T 8, run 1 of 2. Long-run test of H2 (repulsive scale 0.6 below r=5). Pre-registered H2 separation t1,4,8 = 6.97, 6.21, 3.96; H1 = 6.56, 3.85, 7.80. Bars RMSE/L <= 0.012 hold, > 0.03 fail.",
      [part("A", (4.7, 5.0)), part("C", (5.3, 5.0))], 8.0)
write("002", "research", "A-C at rest, sep 0.6, T 8, run 2 of 2 (repeat of 001). Same bars as 001.",
      [part("A", (4.7, 5.0)), part("C", (5.3, 5.0))], 8.0)
write("003", "research", "B-C at rest, sep 0.6, T 8, run 1 of 2. Long-run test of H2 for B-C. H2 predicts separation t1,4,8 = 5.16, 1.07, 1.92 (close pass near t 4). Bars RMSE/L <= 0.012 hold, > 0.03 fail.",
      [part("B", (4.7, 5.0)), part("C", (5.3, 5.0))], 8.0)
write("004", "research", "B-C at rest, sep 0.6, T 8, run 2 of 2 (repeat of 003). Same bars as 003.",
      [part("B", (4.7, 5.0)), part("C", (5.3, 5.0))], 8.0)
write("005", "research", "A-B at rest, sep 1.0, T 1. Attractive channel shape between the failing 0.8 runs and the passing 1.5 runs. H1 predicts separation 0.96 at t 1 (no scale).",
      [part("A", (4.5, 5.0)), part("B", (5.5, 5.0))], 1.0)
write("006", "research", "A-B at rest, sep 1.2, T 1. Attractive channel shape at 1.2. H1 predicts separation 0.66 at t 1; P-0053 bounded scale predicts 0.94.",
      [part("A", (4.4, 5.0)), part("B", (5.6, 5.0))], 1.0)

# ---- review account, cites P-0053 (two particles, A/B/C, separation 0.7-2.5)
REV = "P-0053"
write("011", "review", "P-0053 edge test: A-A at rest, sep 0.8, T 1, run 1 of 2. Same-species pair inside the claim domain. Research run 2026-12-24/r3/003 gives 0.037 under H1 and 0.047 under the P-0053 scale (both above the 0.036 bar).",
      [part("A", (4.0, 5.0)), part("A", (4.8, 5.0))], 1.0, cites=REV)
write("012", "review", "P-0053 edge test: A-B at rest, sep 0.8, T 1, run 1 of 2. Attractive pair inside the claim domain. Research 2026-12-24/r3/015 gives 0.107 under H1 and 0.115 under the P-0053 scale.",
      [part("A", (4.0, 5.0)), part("B", (4.8, 5.0))], 1.0, cites=REV)
write("013", "review", "P-0053 edge test: C-C at rest, sep 0.8, T 1, run 1 of 2. Same-species attractive pair (q_C q_C > 0); the claim lists C and any pair. Research 2026-12-24/r3/011 gives 0.176 under H1 and 0.182 under the P-0053 scale.",
      [part("C", (4.0, 5.0)), part("C", (4.8, 5.0))], 1.0, cites=REV)
write("014", "review", "P-0053 edge test: B-B at rest, sep 0.8, T 1, run 1 of 2. Research 2026-12-24/r3/007 gives 0.029 under H1 and 0.026 under the P-0053 scale (inside the 0.036 bar at T 1).",
      [part("B", (4.0, 5.0)), part("B", (4.8, 5.0))], 1.0, cites=REV)
write("015", "review", "P-0053 edge test: A-A at rest, sep 0.8, T 1, run 2 of 2 (repeat of 011).",
      [part("A", (4.0, 5.0)), part("A", (4.8, 5.0))], 1.0, cites=REV)
write("016", "review", "P-0053 edge test: A-B at rest, sep 0.8, T 1, run 2 of 2 (repeat of 012).",
      [part("A", (4.0, 5.0)), part("B", (4.8, 5.0))], 1.0, cites=REV)
write("017", "review", "P-0053 edge test: C-C at rest, sep 0.8, T 1, run 2 of 2 (repeat of 013).",
      [part("C", (4.0, 5.0)), part("C", (4.8, 5.0))], 1.0, cites=REV)
write("018", "review", "P-0053 edge test: A-B at rest, sep 0.7 (lower end of claim domain), T 1.",
      [part("A", (4.0, 5.0)), part("B", (4.7, 5.0))], 1.0, cites=REV)
write("019", "review", "P-0053 moving test: C-C head-on, sep 0.9, speed 0.2 each toward the centre, T 2. Claim says moving pairs are in domain.",
      [part("C", (4.0, 5.0), (0.2, 0.0)), part("C", (4.9, 5.0), (-0.2, 0.0))], 2.0, cites=REV)
write("020", "review", "P-0053 whole-duration test: A-B at rest, sep 0.8, T 4. The claim makes accuracy statements only to t 2; this run scores the full 4 units.",
      [part("A", (4.0, 5.0)), part("B", (4.8, 5.0))], 4.0, cites=REV)
print("written")
