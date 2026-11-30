"""Design scan for the review of P-0038 (lab-b, B-B pair at rest, pre-contact). lab-vernier, round 3, 2026-11-30.

Stdlib only. Loads the paper's own model.py (other lab's code, run in this sandboxed way) and, for candidate
setups, reports: min predicted separation (must stay > 2.0 for predict() not to refuse), zero-force null RMSE/L,
and the RMSE/L shift from perturbing rho by +-1% and the node table K by +-3% (a discrimination check).

Usage: python3 -I design_review_P0038_2026-11-30.py <repo_root>
"""
import importlib.util
import math
import sys

REPO = sys.argv[1]
L = 10.0
spec = importlib.util.spec_from_file_location("pm_P0038", f"{REPO}/papers/P-0038/model.py")
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)
RHO0, NODE0 = M.RHO, list(M.NODE_K)


def setup(p0, p1, T, dt):
    return {"particles": [{"species": "B", "pos": list(p0), "vel": [0.0, 0.0]},
                          {"species": "B", "pos": list(p1), "vel": [0.0, 0.0]}],
            "duration": T, "sample_dt": dt}


def run(s):
    return M.predict(s)


def rmse_L(a, b):
    se, n = 0.0, 0
    for sa, sb in zip(a, b):
        for pa, pb in zip(sa["particles"], sb["particles"]):
            for k in range(2):
                se += (pa["pos"][k] - pb["pos"][k]) ** 2
                n += 1
    return math.sqrt(se / n) / L


def min_sep(traj):
    return min(math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]) for s in traj)


def candidates():
    c = []
    # name, p0, p1, T, dt
    for d in [2.5, 2.6, 3.0, 4.0, 6.0, 9.0]:
        # horizontal, centred at (5, 5)
        c.append((f"h d{d} ", (5 - d / 2, 5.0), (5 + d / 2, 5.0)))
        # diagonal, centred
        u = d / 2 / math.sqrt(2)
        c.append((f"diag d{d}", (5 - u, 5 - u), (5 + u, 5 + u)))
    return c


def main():
    T_list = [1.0, 2.0, 4.0, 6.0, 8.0, 10.0, 12.0]
    print("name        T     minsep  null     dRHO+1%  dRHO-1%  dNODE+3%  predict")
    for name, p0, p1 in candidates():
        for T in T_list:
            dt = T / 2000
            # sample_dt must be a multiple of 0.001 for predict(); fall back to 2000 samples when possible
            if abs(round(dt / 0.001) * 0.001 - dt) > 1e-9:
                # use fewer samples at dt = 0.001 (<= 2000 samples)
                if T > 2.0:
                    dt = 0.001 * math.ceil(dt / 0.001)
                    if T / dt > 2000:
                        continue
                else:
                    dt = 0.001
            s = setup(p0, p1, T, dt)
            try:
                base = run(s)
            except ValueError as ex:
                print(f"{name:11s} {T:5.1f}  refused: {str(ex)[:60]}")
                continue
            ms = min_sep(base)
            # zero-force null
            null = [{"t": x["t"], "particles": [{"id": 0, "species": "B", "pos": list(p0)},
                                                {"id": 1, "species": "B", "pos": list(p1)}]} for x in base]
            e_null = rmse_L(null, base)
            # sensitivity: perturb rho, node table, by rerunning with module constants changed
            M.RHO = RHO0 * 1.01
            ep = rmse_L(run(s), base)
            M.RHO = RHO0 * 0.99
            em = rmse_L(run(s), base)
            M.RHO = RHO0
            M.NODE_K = [k * 1.03 for k in NODE0]
            en = rmse_L(run(s), base)
            M.NODE_K = NODE0
            print(f"{name:11s} {T:5.1f}  {ms:6.3f}  {e_null:.4f}  {ep:.4f}   {em:.4f}   {en:.4f}   ok dt={dt}")


if __name__ == "__main__":
    main()
