# lab-b 2026-12-14 round 2: writes the round-2 request files.
#  001 research: A-B graze, speed 0.8, offset 2.5 (core-exponent discriminator; see design_graze_confirm_2026-12-14.py)
#  002-008 review account, cites_paper P-0049: edge-of-domain runs for P-0049 (2 particles, species A/C, sep in [4,7]).
import json, os, sys
root = sys.argv[1]
out = os.path.join(root, "out", "requests", "2026-12-14", "r2", "lab-b")
os.makedirs(out, exist_ok=True)
TR = ["tracker", "census"]
def P(sp, x, y, vx, vy):
    return {"species": sp, "pos": [x, y], "vel": [vx, vy]}
reqs = [
 ("001", "research", None,
  "Clean A-B graze, offset 2.5, speed 0.8 each, T3. Discriminates core exponent p (K ~ (r/2.5)^p below r 2.5): p=0.4 predicts sep(2.0) 0.969, p=0.3 0.956, p=0.5 0.990; RMSE/L(p0.4 vs p0.5) 0.015. Flat-K predicted sep(2.0) 0.99-ish, RMSE/L 0.095 vs p0.4. Min sep predicted 0.654 (p0.4). Out-of-sample check of the core fitted on 2026-12-14/r1/lab-b/001.",
  {"particles": [P("A", 2.0, 5.0, 0.8, 0.0), P("B", 5.0, 7.5, -0.8, 0.0)], "duration": 3.0, "sample_dt": 0.01}),
 ("002", "review", "P-0049",
  "P-0049 edge: two C at sep 4.0 (C-C is attractive), at rest, T10. Tests the close-approach/contact edge of the claim, which P-0049 says reaches 0.21 error for moving closers.",
  {"particles": [P("C", 3.0, 5.0, 0.0, 0.0), P("C", 7.0, 5.0, 0.0, 0.0)], "duration": 10.0, "sample_dt": 0.01}),
 ("003", "review", "P-0049",
  "P-0049 edge: two C at sep 4.0 moving inward at 0.5 each, T10. Closing same-species pair at the lower separation bound.",
  {"particles": [P("C", 3.0, 5.0, 0.5, 0.0), P("C", 7.0, 5.0, -0.5, 0.0)], "duration": 10.0, "sample_dt": 0.01}),
 ("004", "review", "P-0049",
  "P-0049 edge: two A at sep 4.0, at rest, T10. A-A is the strongest same-species pair (q^2 = 1); tests the A-A bound at r 4.",
  {"particles": [P("A", 3.0, 5.0, 0.0, 0.0), P("A", 7.0, 5.0, 0.0, 0.0)], "duration": 10.0, "sample_dt": 0.01}),
 ("005", "review", "P-0049",
  "P-0049 edge: A-C at sep 4.0 co-moving at (0.8,0.4), T30. Unlike pair, long duration, walls reflect the pair repeatedly.",
  {"particles": [P("A", 3.0, 3.0, 0.8, 0.4), P("C", 7.0, 3.0, 0.8, 0.4)], "duration": 30.0, "sample_dt": 0.02}),
 ("006", "review", "P-0049",
  "P-0049 edge: A-C at sep 7.0, head-on approach at 1.2 each (repulsive pair), T10. Tests the close-approach bound for the unlike pair at the upper separation edge.",
  {"particles": [P("A", 1.5, 5.0, 1.2, 0.0), P("C", 8.5, 5.0, -1.2, 0.0)], "duration": 10.0, "sample_dt": 0.01}),
 ("007", "review", "P-0049",
  "P-0049 edge: two C at sep 7.0, at rest, T30. Same-species attraction at the upper edge over the full 30 units.",
  {"particles": [P("C", 1.5, 5.0, 0.0, 0.0), P("C", 8.5, 5.0, 0.0, 0.0)], "duration": 30.0, "sample_dt": 0.02}),
 ("008", "review", "P-0049",
  "P-0049 edge: two A at sep 5.0 moving tangentially at 0.9 in opposite senses, T30. Same-species orbit-like run inside the domain, for the long-duration bound.",
  {"particles": [P("A", 2.5, 6.0, 0.0, 0.9), P("A", 7.5, 6.0, 0.0, -0.9)], "duration": 30.0, "sample_dt": 0.02}),
]
for num, acct, cites, purpose, setup in reqs:
    d = {"request_id": f"2026-12-14/r2/lab-b/{num}", "lab": "lab-b", "account": acct, "purpose": purpose,
         "setup": setup, "instruments": TR}
    if cites:
        d["cites_paper"] = cites
    with open(os.path.join(out, f"{num}.json"), "w") as f:
        json.dump(d, f, indent=2)
        f.write("\n")
    print("wrote", num, acct, cites or "")
