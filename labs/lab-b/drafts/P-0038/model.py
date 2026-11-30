"""P-0038 predictor (lab-b, Icarus): one B-B pair released at rest, pre-contact motion only.

Each particle accelerates toward the other with magnitude rho * K(r) / r**2.5, where r is the current separation,
rho = 0.3505, and K(r) is the piecewise-linear P-0037 node table (flat outside [2.5, 9]). Equal masses, so the
centroid is fixed and the pair stays inside the chamber. RK4 with step 0.001. Imports only math.

Domain: species B only; exactly 2 particles; both at rest; initial separation in [2.5, 9.0]. The claim makes no
prediction after contact: if the predicted separation reaches 2.0 within the duration, predict() raises.
"""
import math

L = 10.0
H = 0.001
RHO = 0.3505
R_LO, R_HI = 2.5, 9.0
CONTACT = 2.0
NODE_R = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]
NODE_K = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]


def K(r):
    if r <= NODE_R[0]:
        return NODE_K[0]
    if r >= NODE_R[-1]:
        return NODE_K[-1]
    for k in range(len(NODE_R) - 1):
        if NODE_R[k] <= r <= NODE_R[k + 1]:
            w = (r - NODE_R[k]) / (NODE_R[k + 1] - NODE_R[k])
            return NODE_K[k] + w * (NODE_K[k + 1] - NODE_K[k])
    raise ValueError("unreachable")


def _accel(p0, p1):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    r = math.hypot(dx, dy)
    g = RHO * K(r) / r ** 3.5
    return [g * dx, g * dy], [-g * dx, -g * dy]


def _step(p0, p1, v0, v1, h):
    def f(a, b):
        return _accel(a, b)

    def lin(x, y, s):
        return [x[0] + s * y[0], x[1] + s * y[1]]

    a1, b1 = f(p0, p1)
    k1p0, k1p1, k1v0, k1v1 = v0, v1, a1, b1
    a2, b2 = f(lin(p0, k1p0, h / 2), lin(p1, k1p1, h / 2))
    k2p0, k2p1 = lin(v0, k1v0, h / 2), lin(v1, k1v1, h / 2)
    a3, b3 = f(lin(p0, k2p0, h / 2), lin(p1, k2p1, h / 2))
    k3p0, k3p1 = lin(v0, a2, h / 2), lin(v1, b2, h / 2)
    a4, b4 = f(lin(p0, k3p0, h), lin(p1, k3p1, h))
    k4p0, k4p1 = lin(v0, a3, h), lin(v1, b3, h)
    newp0 = [p0[k] + h / 6 * (k1p0[k] + 2 * k2p0[k] + 2 * k3p0[k] + k4p0[k]) for k in range(2)]
    newp1 = [p1[k] + h / 6 * (k1p1[k] + 2 * k2p1[k] + 2 * k3p1[k] + k4p1[k]) for k in range(2)]
    newv0 = [v0[k] + h / 6 * (k1v0[k] + 2 * a2[k] + 2 * a3[k] + a4[k]) for k in range(2)]
    newv1 = [v1[k] + h / 6 * (k1v1[k] + 2 * b2[k] + 2 * b3[k] + b4[k]) for k in range(2)]
    return newp0, newp1, newv0, newv1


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
    d0 = math.dist(p0, p1)
    if not R_LO - 1e-3 <= d0 <= R_HI + 1e-3:
        raise ValueError("initial separation outside [2.5, 9.0]")
    if any(not 0.0 <= c <= L for c in p0 + p1):
        raise ValueError("initial position outside the chamber")
    dur = float(setup["duration"])
    dt = float(setup["sample_dt"])
    n_samp = int(round(dur / dt))
    steps_per = int(round(dt / H))
    if abs(steps_per * H - dt) > 1e-9:
        raise ValueError("sample_dt must be a multiple of 0.001")
    v0 = [0.0, 0.0]
    v1 = [0.0, 0.0]
    samples = [{"t": 0.0, "particles": [{"id": 0, "species": "B", "pos": list(p0)},
                                        {"id": 1, "species": "B", "pos": list(p1)}]}]
    for s in range(1, n_samp + 1):
        for _ in range(steps_per):
            p0, p1, v0, v1 = _step(p0, p1, v0, v1, H)
            if math.dist(p0, p1) <= CONTACT:
                raise ValueError("predicted contact (separation <= 2.0) inside the duration: outside the claim")
        t = round(s * dt, 9)
        samples.append({"t": t, "particles": [{"id": 0, "species": "B", "pos": list(p0)},
                                              {"id": 1, "species": "B", "pos": list(p1)}]})
    return samples
