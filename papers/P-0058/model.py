"""P-0058 predictor (lab-a): one free particle, species A, B or C, with specular reflection at the chamber walls.

Closed form by unfolding the chamber: x(t) = unfold(x0 + vx t) on a period-20 line, folded into [0, 10].
No forces, so the closed form is the exact integration. Accepts any initial position in [0, 10]^2, any velocity,
any duration up to 30 (and beyond, without claim), any sample_dt. Refuses only inputs outside the claim
(more than one particle, or species not in A, B, C). Imports only math.
"""
import math

L = 10.0
SPECIES = ("A", "B", "C")


def _fold(x0, v, t):
    u = (x0 + v * t) % (2.0 * L)
    return u if u <= L else 2.0 * L - u


def predict(setup):
    parts = setup["particles"]
    if len(parts) != 1:
        raise ValueError("claim covers one particle")
    p = parts[0]
    if p["species"] not in SPECIES:
        raise ValueError("claim covers species A, B and C")
    x0, y0 = float(p["pos"][0]), float(p["pos"][1])
    vx, vy = float(p["vel"][0]), float(p["vel"][1])
    dur = float(setup["duration"])
    dt = float(setup["sample_dt"])
    if dur <= 0 or dt <= 0:
        raise ValueError("duration and sample_dt must be positive")
    n = int(round(dur / dt))
    samples = []
    for i in range(n + 1):
        t = round(i * dt, 9)
        x = _fold(x0, vx, t)
        y = _fold(y0, vy, t)
        samples.append({"t": t, "particles": [{"id": 0, "species": p["species"], "pos": [x, y]}]})
    return samples
