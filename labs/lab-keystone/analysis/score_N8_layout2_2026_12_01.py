"""Score research request 2026-12-01/r1/lab-keystone/001 (N = 8 B, two rows) against the pre-registered pair sum.

Law: each pair accelerates toward each other with magnitude rho * K(r) / r^2.5, equal masses, pure pair sum.
K = P-0037 piecewise-linear node table (flat outside [2.5, 9]). RK4 step H = 0.00025 (sample_dt / H is an integer).
Fits a global rho by chi2 over x, y of all samples; sigma_rho from the chi2 curvature with sigma = residual RMS at best fit.
Prereg (labs/lab-keystone/analysis/prereg_2026-12-01_round1.json): consistent if |rho - 0.3505| <= 2 sigma and RMSE/L <= 0.0055;
falsified if RMSE/L > 0.007 or a residual time-trend.

Usage: python3 -I score_N8_2026_12_01.py
"""
import json
import math

ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
RID = '2026-12-01/r2/lab-keystone/001'
L = 10.0
NODE_R = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]
NODE_K = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]
H = 0.00025
RHO_PRE = 0.3505


def K(r):
    if r <= NODE_R[0]:
        return NODE_K[0]
    if r >= NODE_R[-1]:
        return NODE_K[-1]
    for k in range(len(NODE_R) - 1):
        if NODE_R[k] <= r <= NODE_R[k + 1]:
            w = (r - NODE_R[k]) / (NODE_R[k + 1] - NODE_R[k])
            return NODE_K[k] + w * (NODE_K[k + 1] - NODE_K[k])
    raise ValueError


def accel(pos, rho):
    n = len(pos)
    acc = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = pos[j][0] - pos[i][0]
            dy = pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy)
            f = rho * K(r) / r ** 2.5 / r
            acc[i][0] += f * dx
            acc[i][1] += f * dy
            acc[j][0] -= f * dx
            acc[j][1] -= f * dy
    return acc


def simulate(pos0, rho, dt_sample, n_samp, h=H):
    spp = int(round(dt_sample / h))
    assert abs(spp * h - dt_sample) < 1e-12, 'sample_dt must be an integer multiple of H'
    pos = [list(p) for p in pos0]
    vel = [[0.0, 0.0] for _ in pos0]
    out = [[list(p) for p in pos]]
    n = len(pos)
    for _ in range(n_samp):
        for _ in range(spp):
            a1 = accel(pos, rho)
            p2 = [[pos[i][k] + h / 2 * vel[i][k] for k in range(2)] for i in range(n)]
            v2 = [[vel[i][k] + h / 2 * a1[i][k] for k in range(2)] for i in range(n)]
            a2 = accel(p2, rho)
            p3 = [[pos[i][k] + h / 2 * v2[i][k] for k in range(2)] for i in range(n)]
            v3 = [[vel[i][k] + h / 2 * a2[i][k] for k in range(2)] for i in range(n)]
            a3 = accel(p3, rho)
            p4 = [[pos[i][k] + h * v3[i][k] for k in range(2)] for i in range(n)]
            v4 = [[vel[i][k] + h * a3[i][k] for k in range(2)] for i in range(n)]
            a4 = accel(p4, rho)
            pos = [[pos[i][k] + h / 6 * (vel[i][k] + 2 * v2[i][k] + 2 * v3[i][k] + v4[i][k]) for k in range(2)] for i in range(n)]
            vel = [[vel[i][k] + h / 6 * (a1[i][k] + 2 * a2[i][k] + 2 * a3[i][k] + a4[i][k]) for k in range(2)] for i in range(n)]
        out.append([list(p) for p in pos])
    return out


def min_sep_over_run(pos0, rho, dt_sample, n_samp):
    # minimum pair separation over the run, sampled finely (every H) for the contact check
    best = float('inf')
    pos = [list(p) for p in pos0]
    vel = [[0.0, 0.0] for _ in pos0]
    n = len(pos)
    steps = int(round(dt_sample * n_samp / H))
    for _ in range(steps):
        for i in range(n):
            for j in range(i + 1, n):
                best = min(best, math.dist(pos[i], pos[j]))
        a1 = accel(pos, rho)
        p2 = [[pos[i][k] + H / 2 * vel[i][k] for k in range(2)] for i in range(n)]
        v2 = [[vel[i][k] + H / 2 * a1[i][k] for k in range(2)] for i in range(n)]
        a2 = accel(p2, rho)
        p3 = [[pos[i][k] + H / 2 * v2[i][k] for k in range(2)] for i in range(n)]
        v3 = [[vel[i][k] + H / 2 * a2[i][k] for k in range(2)] for i in range(n)]
        a3 = accel(p3, rho)
        p4 = [[pos[i][k] + H * v3[i][k] for k in range(2)] for i in range(n)]
        v4 = [[vel[i][k] + H * a3[i][k] for k in range(2)] for i in range(n)]
        a4 = accel(p4, rho)
        pos = [[pos[i][k] + H / 6 * (vel[i][k] + 2 * v2[i][k] + 2 * v3[i][k] + v4[i][k]) for k in range(2)] for i in range(n)]
        vel = [[vel[i][k] + H / 6 * (a1[i][k] + 2 * a2[i][k] + 2 * a3[i][k] + a4[i][k]) for k in range(2)] for i in range(n)]
    return best


def main():
    req = json.load(open('%s/requests/%s/%s.json' % (ROOT, RID[:10] + '/' + RID.split('/')[1], RID.split('/')[2] + '/' + RID.split('/')[3])))
    res = json.load(open('%s/results/%s/%s.json' % (ROOT, RID[:10] + '/' + RID.split('/')[1], RID.split('/')[2] + '/' + RID.split('/')[3])))
    parts = req['setup']['particles']
    pos0 = [p['pos'] for p in parts]
    dur = req['setup']['duration']
    dt = req['setup']['sample_dt']
    n_samp = int(round(dur / dt))
    samples = res['samples']
    assert len(samples) == n_samp + 1, (len(samples), n_samp + 1)
    meas = [[s['particles'][k]['pos'] for k in range(len(parts))] for s in samples]
    times = [s['t'] for s in samples]
    assert abs(times[-1] - dur) < 1e-9, times[-1]
    print('N = %d, species %s, T = %.4f, samples %d, sample_dt %.6f, H %.6f' % (len(parts), ''.join(p['species'] for p in parts), dur, len(samples), dt, H))
    d0 = [math.dist(pos0[i], pos0[j]) for i in range(len(pos0)) for j in range(i + 1, len(pos0))]
    print('initial pair separation range [%.3f, %.3f]' % (min(d0), max(d0)))
    print('pred min sep over run (rho = prereg 0.3505): %.4f' % min_sep_over_run(pos0, RHO_PRE, dt, n_samp))

    def chi2_at(rho):
        model = simulate(pos0, rho, dt, n_samp)
        ss = 0.0
        for t in range(len(meas)):
            for k in range(len(parts)):
                ss += (meas[t][k][0] - model[t][k][0]) ** 2 + (meas[t][k][1] - model[t][k][1]) ** 2
        return ss, model

    # coarse scan then refine
    grid = [0.33 + 0.005 * i for i in range(0, 13)]  # 0.33 .. 0.39
    scan = []
    for rho in grid:
        ss, _ = chi2_at(rho)
        scan.append((rho, ss))
        print('  scan rho %.4f  SS %.6f' % (rho, ss))
    best_rho = min(scan, key=lambda x: x[1])[0]
    fine = [best_rho + 0.0005 * i for i in range(-8, 9)]
    fss = []
    for rho in fine:
        ss, _ = chi2_at(rho)
        fss.append((rho, ss))
    rho_hat = min(fss, key=lambda x: x[1])[0]
    # parabola through the three points around the minimum
    pts = sorted(fss)
    i_min = min(range(len(pts)), key=lambda i: pts[i][1])
    i_min = min(max(i_min, 1), len(pts) - 2)
    (x0, y0), (x1, y1), (x2, y2) = pts[i_min - 1], pts[i_min], pts[i_min + 1]
    denom = (x0 - x1) * (x0 - x2) * (x1 - x2)
    a = (x2 * (y1 - y0) + x1 * (y0 - y2) + x0 * (y2 - y1)) / denom
    b = (x2 ** 2 * (y0 - y1) + x1 ** 2 * (y2 - y0) + x0 ** 2 * (y1 - y2)) / denom
    rho_par = -b / (2 * a)
    ss_min, model_best = chi2_at(rho_hat)
    nres = len(meas) * len(parts) * 2
    sig2 = ss_min / nres
    # chi2 = SS / sig2 ; Delta chi2 = 1  <=>  Delta SS = sig2  <=>  a (dr)^2 = sig2  -> sigma_rho = sqrt(sig2 / a)
    sigma_rho = math.sqrt(sig2 / a) if a > 0 else float('nan')
    rms = math.sqrt(sig2)
    print('best rho (grid) %.5f  parabola %.5f  sigma_rho %.5f  residual RMS (per coord) %.4f' % (rho_hat, rho_par, sigma_rho, rms))
    print('RMSE/L at best fit: %.5f' % (math.sqrt(ss_min / nres) / L))
    # RMSE/L at prereg rho
    _, model_pre = chi2_at(RHO_PRE)
    ss_pre = sum((meas[t][k][c] - model_pre[t][k][c]) ** 2 for t in range(len(meas)) for k in range(len(parts)) for c in range(2))
    print('RMSE/L at prereg rho 0.3505: %.5f' % (math.sqrt(ss_pre / nres) / L))
    print('prereg deviation: (%.5f - 0.3505) = %+.5f, in sigma %+.2f' % (rho_par, rho_par - RHO_PRE, (rho_par - RHO_PRE) / sigma_rho))
    # residual time trend: mean residual (x,y) in 4 time bins, and linear slope of residual RMS
    nb = 4
    edges = [int(round(i * (len(meas) - 1) / nb)) for i in range(nb + 1)]
    print('residual RMS per time quarter (prereg rho):')
    for b in range(nb):
        lo, hi = edges[b], edges[b + 1]
        s = 0.0
        c = 0
        mx = my = 0.0
        for t in range(lo + 1, hi + 1):
            for k in range(len(parts)):
                ex = meas[t][k][0] - model_pre[t][k][0]
                ey = meas[t][k][1] - model_pre[t][k][1]
                s += ex * ex + ey * ey
                c += 2
                mx += ex
                my += ey
        print('  t in (%.3f, %.3f]: RMS %.4f  mean residual (%+.4f, %+.4f)' % (
            times[lo], times[hi], math.sqrt(s / c), mx / (c / 2), my / (c / 2)))
    # per-particle rms at prereg rho (for outliers)
    for k in range(len(parts)):
        s = sum((meas[t][k][c] - model_pre[t][k][c]) ** 2 for t in range(len(meas)) for c in range(2))
        print('  particle %d (%s) rms %.4f' % (k, parts[k]['species'], math.sqrt(s / (2 * len(meas)))))


if __name__ == '__main__':
    main()
