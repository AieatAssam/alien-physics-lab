"""P-0042 predictor (lab-vernier, Vernier): one close-range B-B pair released at rest, constant K.

Each particle is pulled toward the other with magnitude K / r**2.5, where r is the current separation and
K = 3.86 (the pre-registered candidate; the measured pooled value is 3.84 +/- 0.02). The pair's separation s(t)
obeys s'' = -2 K / s**2.5, s(0) = r0, s'(0) = 0, and the pair stays on its initial line of centres. Equal masses,
so the centre of the pair is fixed. Integration: classical RK4 with internal step at most 1e-4, stepped exactly
onto each sample time. Imports only math.

Domain (predict() refuses anything outside): exactly two particles, both species B, both at rest, initial
separation in [0.95, 1.05] (1e-3 tolerance), both inside the chamber, duration at most 0.3, and no predicted
separation at or below 0.3 (the claim makes no prediction past that point).
"""
import math

L = 10.0
K_CONST = 3.86
R_LO, R_HI = 0.95, 1.05
T_MAX = 0.3
H_MAX = 1e-4
SEP_FLOOR = 0.3
TOL = 1e-3


def _accel(s):
    return -2.0 * K_CONST / s ** 2.5


def _separation_series(r0, ts):
    """Separation s(t) at each t in ts (sorted, t >= 0), RK4 with stepping that lands on every sample time."""
    s, v, t, out = r0, 0.0, 0.0, []
    for tt in ts:
        while t < tt - 1e-12:
            dh = min(H_MAX, tt - t)
            k1s, k1v = v, _accel(s)
            k2s, k2v = v + 0.5 * dh * k1v, _accel(s + 0.5 * dh * k1s)
            k3s, k3v = v + 0.5 * dh * k2v, _accel(s + 0.5 * dh * k2s)
            k4s, k4v = v + dh * k3v, _accel(s + dh * k3s)
            s += dh / 6 * (k1s + 2 * k2s + 2 * k3s + k4s)
            v += dh / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
            t += dh
            if s <= SEP_FLOOR:
                raise ValueError("predicted separation at or below 0.3 inside the duration: outside the claim")
        out.append(s)
    return out


def predict(setup):
    parts = setup["particles"]
    if len(parts) != 2:
        raise ValueError("claim covers exactly two particles")
    if any(p["species"] != "B" for p in parts):
        raise ValueError("claim covers species B only")
    if any(float(c) != 0.0 for p in parts for c in p["vel"]):
        raise ValueError("claim covers particles at rest only")
    p0 = [float(c) for c in parts[0]["pos"]]
    p1 = [float(c) for c in parts[1]["pos"]]
    r0 = math.dist(p0, p1)
    if not R_LO - TOL <= r0 <= R_HI + TOL:
        raise ValueError("initial separation outside [0.95, 1.05]")
    if any(not 0.0 <= c <= L for c in p0 + p1):
        raise ValueError("initial position outside the chamber")
    dur = float(setup["duration"])
    dt = float(setup["sample_dt"])
    if dur > T_MAX + 1e-9:
        raise ValueError("duration above 0.3: outside the claim")
    n_samp = int(round(dur / dt))
    ts = [round(s * dt, 9) for s in range(1, n_samp + 1)]
    seps = _separation_series(r0, ts)

    ex, ey = (p1[0] - p0[0]) / r0, (p1[1] - p0[1]) / r0
    cx, cy = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2

    def frame(s):
        a = [cx - s / 2 * ex, cy - s / 2 * ey]
        b = [cx + s / 2 * ex, cy + s / 2 * ey]
        return [{"id": 0, "species": "B", "pos": a}, {"id": 1, "species": "B", "pos": b}]

    samples = [{"t": 0.0, "particles": frame(r0)}]
    for t, s in zip(ts, seps):
        samples.append({"t": t, "particles": frame(s)})
    for smp in samples:
        for q in smp["particles"]:
            if not all(0.0 <= c <= L for c in q["pos"]):
                raise ValueError("predicted position leaves the chamber: outside the claim")
    return samples
