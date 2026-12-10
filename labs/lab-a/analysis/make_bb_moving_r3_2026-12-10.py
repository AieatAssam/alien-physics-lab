"""Write lab-a round-3 2026-12-10 B-B moving-pair requests (research account, tracker only).
Pre-registered rule (written before results): a config PASSES if the P-0046 law RMSE/L over the whole run is <= 0.010
AND the zero-K null is worse by >= 0.010. Contact (measured separation < 2.0) is reported separately, not scored as pass.
"""
import json, os
OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-10/r3/lab-a"
os.makedirs(OUT, exist_ok=True)
CONFIGS = [
 ("BB_rest_r8_T30", [1.0, 5.0], [0.0, 0.0], [9.0, 5.0], [0.0, 0.0], 30.0,
  "BB_rest_r8_T30: B-B pair at rest, r0=8.0 along x (centre 5,5), T=30. Radial fall through contact (earlier at-rest falls from 9 tracked to separation 2.1 by T=15); tests what happens at and after contact, which exam pairs reach. Pre-registered pass: law RMSE/L <= 0.010 over the run and null worse by >= 0.010."),
 ("BB_ecc_hi_r7_T30", [1.5, 5.0], [0.03, 0.50], [8.5, 5.0], [-0.03, -0.50], 30.0,
  "BB_ecc_hi_r7_T30: B-B pair r0=7.0, per-particle speed 0.50 (1.6x circular), T=30. Strongly eccentric, walls reached; tests P-0046 at high velocity. Pre-registered pass as BB_rest_r8_T30."),
 ("BB_fast_tan_r8_T30", [1.0, 5.0], [0.0, 0.55], [9.0, 5.0], [0.0, -0.55], 30.0,
  "BB_fast_tan_r8_T30: B-B pair r0=8.0, tangential per-particle speed 0.55 (relative 1.7x circular), T=30. Unbound-like orbit reaching walls. Pre-registered pass as BB_rest_r8_T30."),
 ("BB_slow_tan_r8_T30", [1.0, 5.0], [0.0, 0.20], [9.0, 5.0], [0.0, -0.20], 30.0,
  "BB_slow_tan_r8_T30: B-B pair r0=8.0, tangential per-particle speed 0.20 (relative 0.6x circular), T=30. Plunges toward near-contact; tests the claimed domain near 6 and below. Pre-registered pass as BB_rest_r8_T30."),
]
n = 1
for name, p0, v0, p1, v1, dur, purpose in CONFIGS:
    for rep in (1, 2):
        rid = f"2026-12-10/r3/lab-a/{n:03d}"
        req = {
            "request_id": rid,
            "lab": "lab-a",
            "account": "research",
            "purpose": purpose + (" Replicate 2." if rep == 2 else " Replicate 1."),
            "setup": {
                "particles": [
                    {"species": "B", "pos": p0, "vel": v0},
                    {"species": "B", "pos": p1, "vel": v1},
                ],
                "duration": dur,
                "sample_dt": 0.05,
            },
            "instruments": ["tracker"],
        }
        with open(os.path.join(OUT, f"{n:03d}.json"), "w") as f:
            json.dump(req, f, indent=2)
        n += 1
print("wrote", n - 1, "requests to", OUT)
