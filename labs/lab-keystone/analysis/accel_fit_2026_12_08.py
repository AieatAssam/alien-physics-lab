"""Per-particle acceleration from cubic fits to tracker samples (pure python).
Usage: python3 -I accel_fit_2026_12_08.py <result.json> <tmax> [<tmax>...]
"""
import json, math, sys

def solve(A, b):
    n = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[c][c] != 0:
                f = M[r][c] / M[c][c]
                for k in range(c, n + 1):
                    M[r][k] -= f * M[c][k]
    return [M[i][n] / M[i][i] for i in range(n)]

def fit_acc(ts, xs):
    # x(t) = c0 + c1 t + c2 t^2/2 + c3 t^3/6 ; return c2 (acceleration at t=0)
    basis = lambda t: [1.0, t, t * t / 2, t ** 3 / 6]
    A = [[0.0] * 4 for _ in range(4)]
    b = [0.0] * 4
    for t, x in zip(ts, xs):
        v = basis(t)
        for i in range(4):
            b[i] += v[i] * x
            for j in range(4):
                A[i][j] += v[i] * v[j]
    return solve(A, b)[2]

def main(path, tmaxes):
    S = json.load(open(path))['samples']
    n = len(S[0]['particles'])
    for tm in tmaxes:
        sel = [s for s in S if s['t'] <= tm + 1e-9]
        ts = [s['t'] for s in sel]
        print('tmax', tm, 'nsamp', len(sel))
        for i in range(n):
            px = [sorted(s['particles'], key=lambda q: q['id'])[i]['pos'] for s in sel]
            ax = fit_acc(ts, [p[0] for p in px])
            ay = fit_acc(ts, [p[1] for p in px])
            print('  particle', i, 'acc0 = (%.3f, %.3f)' % (ax, ay))

if __name__ == '__main__':
    main(sys.argv[1], [float(x) for x in sys.argv[2:]])
