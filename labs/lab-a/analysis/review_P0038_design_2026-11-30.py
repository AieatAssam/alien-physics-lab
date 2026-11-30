"""Design of the review-account runs that test P-0038 (lab-b, Icarus), filed 2026-11-30 round 3 (Plumbline, lab-a).

Pure Python (numpy is not installed in this sandbox). Run as: python3 -I review_P0038_design_2026-11-30.py

What it does:
1. Loads P-0038's own model.py (imports only math) and checks each design against its domain:
   species B only, two particles, initial separation in [2.5, 9.0] (edge runs placed 0.01 inside),
   both at rest, chamber containment.
2. Sets each run's duration to the longest multiple of sample_dt for which the paper model stays
   above separation 2.1 (margin over the claim's contact limit 2.0). predict() raises at contact,
   so a run that reaches contact inside its window cannot be judged.
3. Reports, for each run, the power to see the claimed law against two alternatives, using sigma 0.05
   per coordinate (the tracker noise I measured in earlier notebooks):
   - a 3% change in rho (judged RMSE/L, and chi2 difference against the paper model);
   - a K that falls 10% linearly from r = 2.5 to r = 2.0 (the flat extrapolation below 2.5 is the claim's
     least-tested part; my own A-A data show a decline near 2.0, H43).
4. Writes the request files (account review, cites_paper P-0038, tracker) under
   out/requests/2026-11-30/r3/lab-a/ and prints the total cost against the review allowance (15).
"""
import importlib.util
import json
import math
from pathlib import Path

REPO = Path("/home/runner/work/alien-physics-lab/alien-physics-lab")
OUT_REQ = REPO / "out" / "requests" / "2026-11-30" / "r3" / "lab-a"
SPEC = importlib.util.spec_from_file_location("p38", REPO / "papers" / "P-0038" / "model.py")
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)

H = M.H              # RK4 step used by the paper model
DT = 0.02            # sample_dt, a multiple of H
L = 10.0
SIGMA = 0.05         # tracker noise per coordinate
RHO0 = M.RHO
K_PAPER = M.K
T_MAX = 30.0
SEP_FLOOR = 2.1      # margin above the claim's contact limit of 2.0


def integrate(p0, p1, t_end, rho=RHO0, kfun=None, sep_stop=None):
    """Integrate from rest; return (sample_times, sample_positions, min_separation, t_first_below_stop)."""
    saved_rho, saved_k = M.RHO, M.K
    M.RHO = rho
    if kfun is not None:
        M.K = kfun
    try:
        v0, v1 = [0.0, 0.0], [0.0, 0.0]
        a, b = list(p0), list(p1)
        n_samp = int(round(t_end / DT))
        steps = int(round(DT / H))
        samples = [(a[:], b[:])]
        min_sep = math.dist(a, b)
        t_below = None
        t = 0.0
        for _ in range(n_samp):
            for _ in range(steps):
                a, b, v0, v1 = M._step(a, b, v0, v1, H)
                t += H
                sep = math.dist(a, b)
                min_sep = min(min_sep, sep)
                if sep_stop is not None and t_below is None and sep < sep_stop:
                    t_below = t
            samples.append((a[:], b[:]))
        return samples, min_sep, t_below
    finally:
        M.RHO, M.K = saved_rho, saved_k


def longest_duration(p0, p1):
    """Longest multiple of DT up to T_MAX for which separation stays above SEP_FLOOR."""
    _, _, t_below = integrate(p0, p1, T_MAX, sep_stop=SEP_FLOOR)
    t_lim = T_MAX if t_below is None else t_below
    n = int(math.floor((t_lim - 1e-9) / DT))
    # step back one sample for margin
    n = max(n - 1, 1)
    return round(n * DT, 6)


def check_domain(p0, p1, d0_low=2.5, d0_high=9.0):
    d0 = math.dist(p0, p1)
    assert d0_low <= d0 <= d0_high, ("initial separation outside claim domain", d0)
    assert all(0.0 <= c <= L for c in p0 + p1), "outside chamber"
    return d0


def request_setup(p0, p1, T):
    return {
        "particles": [
            {"species": "B", "pos": [round(p0[0], 6), round(p0[1], 6)], "vel": [0.0, 0.0]},
            {"species": "B", "pos": [round(p1[0], 6), round(p1[1], 6)], "vel": [0.0, 0.0]},
        ],
        "duration": T,
        "sample_dt": DT,
    }


def power(p0, p1, T):
    """Chi2 separating the paper's law from (a) rho +3%, and (b) K falling 10% over r in [2.0, 2.5]."""
    base, _, _ = integrate(p0, p1, T)

    def k_low(r):
        frac = min(max((2.5 - r) / 0.5, 0.0), 1.0)
        return K_PAPER(r) * (1.0 - 0.10 * frac)

    alt_rho, _, _ = integrate(p0, p1, T, rho=RHO0 * 1.03)
    alt_k, _, _ = integrate(p0, p1, T, kfun=k_low)

    def diffs(alt):
        out = []
        for (ba, bb), (aa, ab) in zip(base, alt):
            for u, v in ((ba, aa), (bb, ab)):
                out.extend([u[0] - v[0], u[1] - v[1]])
        return out

    d_rho, d_k = diffs(alt_rho), diffs(alt_k)
    chi2_rho = sum(x * x for x in d_rho) / SIGMA ** 2
    chi2_k = sum(x * x for x in d_k) / SIGMA ** 2
    rmse_rho = math.sqrt(sum(x * x for x in d_rho) / len(d_rho)) / L
    rmse_k = math.sqrt(sum(x * x for x in d_k) / len(d_k)) / L
    return chi2_rho, chi2_k, rmse_rho, rmse_k


def main():
    # Designs: upper edge (9), lower edge (2.5), and a mid-range fall through the whole window.
    # Edge runs sit 0.01 inside the domain edge.
    s_up = 8.99
    s_lo = 2.51
    designs = []

    p_h = lambda d: ([0.5, 5.0], [0.5 + d, 5.0])
    d_diag = lambda d: ([1.0, 1.0], [1.0 + d / math.sqrt(2), 1.0 + d / math.sqrt(2)])
    lo_h = lambda d: ([5.0 - d / 2, 5.0], [5.0 + d / 2, 5.0])
    lo_d = lambda d: ([5.0 - d / (2 * math.sqrt(2)), 5.0 - d / (2 * math.sqrt(2))],
                      [5.0 + d / (2 * math.sqrt(2)), 5.0 + d / (2 * math.sqrt(2))])

    designs.append(("upper edge, horizontal", "edge 9", *p_h(s_up)))
    designs.append(("upper edge, diagonal", "edge 9", *d_diag(s_up)))
    designs.append(("lower edge, horizontal", "edge 2.5", *lo_h(s_lo)))
    designs.append(("lower edge, diagonal", "edge 2.5", *lo_d(s_lo)))
    designs.append(("mid 5.0, horizontal", "mid 5", *lo_h(5.0)))
    designs.append(("mid 7.0, diagonal", "mid 7", *lo_d(7.0)))

    rows = []
    for label, tag, p0, p1 in designs:
        d0 = check_domain(p0, p1)
        T = longest_duration(p0, p1)
        # The paper's own predict() must accept the run (no contact inside the window).
        setup = request_setup(p0, p1, T)
        M.predict({"particles": setup["particles"], "duration": T, "sample_dt": DT})
        chi2_rho, chi2_k, rmse_rho, rmse_k = power(p0, p1, T)
        cost = 1 + 0.02 * 2 * T
        rows.append({"label": label, "tag": tag, "d0": round(d0, 4), "T": T, "cost": round(cost, 3),
                     "chi2_rho3pct": round(chi2_rho, 1), "chi2_K10pct": round(chi2_k, 1),
                     "judged_rmse_rho3pct": round(rmse_rho, 5), "judged_rmse_K10pct": round(rmse_k, 5),
                     "setup": setup})
        print(f"{label:26s} d0={d0:.4f} T={T:6.2f} cost={cost:.3f} "
              f"chi2(rho+3%)={chi2_rho:8.1f} chi2(K-10%@2.0-2.5)={chi2_k:8.1f} "
              f"RMSE/L rho+3%={rmse_rho:.5f} K-10%={rmse_k:.5f}")

    total = sum(r["cost"] for r in rows)
    print(f"total cost {total:.3f} against review allowance 15")
    assert total <= 15.0

    OUT_REQ.mkdir(parents=True, exist_ok=True)
    purposes = {
        "upper edge, horizontal": "P-0038 domain edge (r = 9, 0.01 inside): horizontal B-B pair at rest, longest pre-contact window (predicted separation stays above 2.1).",
        "upper edge, diagonal": "P-0038 domain edge (r = 9, 0.01 inside): diagonal replicate of 001 (orientation check).",
        "lower edge, horizontal": "P-0038 domain edge (r = 2.5, 0.01 inside): horizontal B-B pair at rest, window into the claimed flat-K region 2.0 to 2.5.",
        "lower edge, diagonal": "P-0038 domain edge (r = 2.5, 0.01 inside): diagonal replicate of 003.",
        "mid 5.0, horizontal": "P-0038 interior check: horizontal B-B fall from r = 5.0 through the claim window to separation 2.1.",
        "mid 7.0, diagonal": "P-0038 interior check: diagonal B-B fall from r = 7.0 through the claim window to separation 2.1.",
    }
    for i, r in enumerate(rows, start=1):
        req = {
            "request_id": f"2026-11-30/r3/lab-a/{i:03d}",
            "lab": "lab-a",
            "account": "review",
            "purpose": purposes[r["label"]] + " Reviews P-0038 (Icarus, lab-b).",
            "cites_paper": "P-0038",
            "setup": r["setup"],
            "instruments": ["tracker"],
        }
        path = OUT_REQ / f"{i:03d}.json"
        path.write_text(json.dumps(req, indent=2) + "\n")
        print("wrote", path)

    (Path(__file__).parent / "review_P0038_design_2026-11-30.json").write_text(json.dumps(rows, indent=2) + "\n")


if __name__ == "__main__":
    main()
