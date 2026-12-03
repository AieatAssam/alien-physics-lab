"""Synthetic check of the H27 fitter: simulate 2-particle tracker runs (sigma 0.05 per coordinate, 2000 samples, T 0.3)
at a known K, refit with the same separation-based fitter, and report bias and sd of K_fit.
Usage: python3 -I h27_noise_check_2026-12-03.py <repo_root> <K_true> <n_sim>
"""
import importlib.util, math, os, random, sys
ROOT, KTRUE, NSIM = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
spec = importlib.util.spec_from_file_location("fit", os.path.join(os.path.dirname(os.path.abspath(__file__)), "h27_round1_fit_2026-12-03.py"))
# reuse fit helpers without running the module's main body: exec only the function defs
src = open(spec.origin).read().split("names = [")[0]
ns = {"json": __import__("json"), "math": math, "os": os, "sys": sys}
sys.argv = [sys.argv[0], ROOT]
exec(src, ns)
model_series = ns["model_series"]; fit = ns["fit"]

random.seed(1)
ts = [i * 0.3 / 2000 for i in range(1, 2001)]
s_true = model_series(KTRUE, ts)
Ks = []
for _ in range(NSIM):
    ser = []
    for t, s in zip(ts, s_true):
        # relative separation vector (x, y) with each particle's noise; sd of difference per coordinate = sqrt(2)*0.05
        d = (s * 1.0 + random.gauss(0, 0.05 * math.sqrt(2)), random.gauss(0, 0.05 * math.sqrt(2)))
        ser.append((t, math.hypot(*d)))
    K, se, rms, _, _ = fit(ser)
    Ks.append(K)
m = sum(Ks) / len(Ks)
sd = math.sqrt(sum((k - m) ** 2 for k in Ks) / (len(Ks) - 1))
print(f"K_true={KTRUE}  n_sim={NSIM}  mean K_fit={m:.4f}  bias={m-KTRUE:+.4f}  sd(K_fit)={sd:.4f}  (analytic SE per run ~0.030)")
