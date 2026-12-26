"""P-0054 predictor (lab-a, Plumbline): a single free particle in the chamber [0, 10]^2 with elastic walls.

Each axis moves at constant velocity and reflects specularly at x = 0 and x = L. Closed form via unfolding:
    y = x0 + v t  (mod 2L),  reflected into [0, L]
No interaction, no species dependence. Imports only math.

Domain: exactly 1 particle, species B or C. Other inputs raise ValueError.
"""
import math

L = 10.0
SPECIES = {"B", "C"}


def _unfold(x0, v, t):
    u = (x0 + v * t) % (2.0 * L)
    if u > L:
        u = 2.0 * L - u
    return u


def predict(setup):
    parts = setup["particles"]
    if len(parts) != 1:
        raise ValueError("claim covers 1 particle")
    p = parts[0]
    if p["species"] not in SPECIES:
        raise ValueError("claim covers species B and C")
    x0, y0 = float(p["pos"][0]), float(p["pos"][1])
    vx, vy = float(p["vel"][0]), float(p["vel"][1])
    dur = float(setup["duration"])
    dt = float(setup["sample_dt"])
    if dur <= 0 or dt <= 0:
        raise ValueError("duration and sample_dt must be positive")
    n_samp = int(round(dur / dt))
    samples = []
    for i in range(n_samp + 1):
        t = round(i * dt, 9)
        samples.append({"t": t, "particles": [
            {"id": 0, "species": p["species"],
             "pos": [_unfold(x0, vx, t), _unfold(y0, vy, t)]}]})
    return samples
