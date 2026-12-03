# Monte Carlo: expected max of N noisy separation samples when the true separation is constant at d0.
# Separation noise: each sample = |d0 + e|, e ~ N(0, sqrt(2)*0.05)  (projection of 2D difference noise, first order).
import random, math
random.seed(1)
SIG_SEP = math.sqrt(2) * 0.050
for N in (41, 76, 151, 201, 301, 2001):
    mx = []
    for _ in range(4000):
        mx.append(max(random.gauss(0, SIG_SEP) for _ in range(N)))
    mx.sort()
    print('N=%5d  median max excess %.3f  95%% %.3f  99%% %.3f' % (N, mx[2000], mx[3800], mx[3960]))
