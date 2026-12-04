"""Design scan for a mid-range B-B pure pair (grant candidate, 2026-12-04).
For each (r0, T): min pair separation on the P-0037/P-0040 integrator at rho 0.3505,
and per-run rho sigma from the Fisher information of the tracker (sigma 0.05 per coordinate).
Uses the same simulator as labs/lab-keystone/analysis/fit_rho_pairsum_2026_12_03.py (read-only import of papers/P-0040/model.py).
"""
import importlib.util, math
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
spec = importlib.util.spec_from_file_location('p0040', ROOT + '/papers/P-0040/model.py')
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)

def traj(x0, rho, T, dt):
    M.RHO = rho
    x = [list(p) for p in x0]; v = [[0.0, 0.0] for _ in x]
    n = int(round(T / dt)); out = [x]; mind = 1e9
    for _ in range(n):
        x, v = M._step(x, v, dt)
        mind = min(mind, math.dist(x[0], x[1]))
        out.append(x)
    return out, mind

def design(r0, T, dt=0.0025):
    x0 = [[5.0 - r0 / 2, 5.0], [5.0 + r0 / 2, 5.0]]
    base, mind = traj(x0, 0.3505, T, dt)
    up, _ = traj(x0, 0.3515, T, dt)
    g2 = 0.0
    for a, b in zip(base, up):
        for p, q in zip(a, b):
            for c in range(2):
                g2 += ((q[c] - p[c]) / 0.001) ** 2
    sig = 0.05 / math.sqrt(g2)
    return mind, sig

if __name__ == '__main__':
    for r0 in (3.0, 4.0, 5.0, 6.0):
        for T in (1.0, 2.0, 3.0, 4.0, 5.0):
            mind, sig = design(r0, T)
            print('r0=%.1f T=%.1f min_sep=%.3f sigma_rho_per_run~%.5f' % (r0, T, mind, sig))
