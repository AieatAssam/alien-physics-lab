"""Design check for the round-1 review of P-0041 (lab-b, 2026-12-03).

Runs the paper's own predict() on candidate layouts (in-domain by initial setup),
reports min predicted pair separation (predict() refuses <= 2.5) and the zero-force
null RMSE/L (judge-style: RMS over samples with t > 0, particles and coordinates, / L).
Usage: python3 -I design_P0041_review_2026-12-03.py <repo_root>
"""
import importlib.util
import math
import sys

root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p0041", root + "/papers/P-0041/model.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
L = 10.0


def setup(pos, T, dt):
    return {
        "particles": [{"species": "B", "pos": p, "vel": [0.0, 0.0]} for p in pos],
        "duration": T,
        "sample_dt": dt,
    }


def run(name, pos, T, dt):
    s = setup(pos, T, dt)
    d0 = [math.dist(pos[i], pos[j]) for i in range(len(pos)) for j in range(i + 1, len(pos))]
    try:
        samples = m.predict(s)
    except ValueError as e:
        print(f"{name}: REFUSED by predict(): {e}")
        return
    min_sep = min(
        math.dist(sa["particles"][i]["pos"], sa["particles"][j]["pos"])
        for sa in samples
        for i in range(len(pos))
        for j in range(i + 1, len(pos))
    )
    sq, cnt = 0.0, 0
    for sa in samples[1:]:
        for k, p in enumerate(sa["particles"]):
            for c in range(2):
                sq += (p["pos"][c] - pos[k][c]) ** 2
                cnt += 1
    null = math.sqrt(sq / cnt) / L
    print(f"{name}: d0 range [{min(d0):.2f}, {max(d0):.2f}], T={T}, dt={dt}, "
          f"n_samples={len(samples)-1}, min predicted sep={min_sep:.3f}, zero-force null RMSE/L={null:.4f}")


# Scalene triangle, sides 4.5 (A-B), 5.5 (B-C), 6.5 (A-C). Not tested by Vernier.
ax, ay = 2.0, 2.0
bx, by = ax + 4.5, ay
# C: |AC| = 6.5, |BC| = 5.5
d_ac, d_bc = 6.5, 5.5
xc = (d_ac**2 - d_bc**2 + 4.5**2) / (2 * 4.5)
yc = math.sqrt(d_ac**2 - xc**2)
scalene = [[ax, ay], [bx, by], [ax + xc, ay + yc]]
run("scalene 4.5/5.5/6.5 T3", scalene, 3.0, 0.0015)

# Equilateral side 7.0 (upper edge), centred at (5,5)
R = 7.0 / math.sqrt(3)
equi7 = [[5 + R * math.cos(math.radians(a)), 5 + R * math.sin(math.radians(a))] for a in (90, 210, 330)]
run("equilateral side 7.0 T3", equi7, 3.0, 0.0015)

# Equilateral side 4.0 (lower edge), T=3 (contact risk)
R4 = 4.0 / math.sqrt(3)
equi4 = [[5 + R4 * math.cos(math.radians(a)), 5 + R4 * math.sin(math.radians(a))] for a in (90, 210, 330)]
run("equilateral side 4.0 T3", equi4, 3.0, 0.0015)

# Rectangle 4.0 x 5.0 (N=4): sides 4,5; diagonal 6.4
rect = [[3.0, 3.0], [7.0, 3.0], [7.0, 8.0], [3.0, 8.0]]
run("rectangle 4x5 T3", rect, 3.0, 0.0015)

# Rhombus side 4.5, 60-degree (short diag 4.5, long diag 7.79 -> exceeds 7.1, refused expected)
rh = [[5.0, 2.0], [5.0 + 4.5 * math.cos(math.radians(30)), 5.0], [5.0, 8.0], [5.0 - 4.5 * math.cos(math.radians(30)), 5.0]]
run("rhombus 4.5 (diag>7.1) T3", rh, 3.0, 0.0015)

# Rhombus side 4.5 with narrow angle, diagonals 4.5 and 7.1 -> all pairs <= 7.1
# Trapezoid-like N=4: 4-point kite with all pair separations in [4,7.1]
kite = [[2.0, 5.0], [6.0, 5.0], [4.0, 2.5], [4.0, 7.5]]
run("kite pairs 4..7.1 T3", kite, 3.0, 0.0015)
