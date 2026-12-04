"""Constant-K ODE curves for close-range B-B pairs at rest (H_close design check, round 3, 2026-12-04).

Relative motion: s'' = -2K / s**2.5, s(0)=r0, s'(0)=0. No floor applied; reports s(t) and time to reach thresholds.
Usage: python3 -I h_close_sim_2026-12-04_r3.py
"""
import math

K = 3.86


def acc(s):
    return -2.0 * K / s ** 2.5


def run(r0, T=0.3, h=1e-5):
    s, v, t = r0, 0.0, 0.0
    marks = {0.05: None, 0.1: None, 0.2: None, 0.3: None, 0.4: None}
    out = {}
    tgrid = [0.02, 0.05, 0.07, 0.1, 0.11, 0.15, 0.2, 0.25, 0.3]
    gi = 0
    thresholds = [0.4, 0.3, 0.2, 0.1, 0.05]
    tcross = {}
    while t < T - 1e-12 and s > 0.02:
        dh = min(h, T - t)
        k1s, k1v = v, acc(s)
        k2s, k2v = v + 0.5 * dh * k1v, acc(s + 0.5 * dh * k1s)
        k3s, k3v = v + 0.5 * dh * k2v, acc(s + 0.5 * dh * k2s)
        k4s, k4v = v + dh * k3v, acc(s + dh * k3s)
        s_new = s + dh / 6 * (k1s + 2 * k2s + 2 * k3s + k4s)
        v += dh / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        t += dh
        for th in thresholds:
            if th not in tcross and s_new <= th:
                tcross[th] = t
        s = s_new
        while gi < len(tgrid) and t >= tgrid[gi] - 1e-12:
            out[tgrid[gi]] = s
            gi += 1
    return out, tcross, s, v


if __name__ == "__main__":
    for r0 in (0.5, 0.7, 1.0):
        out, tc, s_end, v_end = run(r0)
        print(f"r0={r0}")
        print("  s(t):", {k: round(v, 4) for k, v in out.items()})
        print("  time to reach s:", {k: round(v, 4) for k, v in tc.items()})
        print(f"  end s={s_end:.4f} v={v_end:.3f}")
