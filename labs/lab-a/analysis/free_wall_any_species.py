"""Single free particle, specular walls at 0 and 10, any species. Analysis only (not a paper)."""
def predict(setup):
    p = setup["particles"][0]
    x, y = p["pos"]; vx, vy = p["vel"]
    T = float(setup["duration"]); dt = float(setup["sample_dt"])
    out = []
    n = int(round(T / dt))
    for i in range(n + 1):
        t = i * dt
        # unfold coordinate into period 20 to handle reflections exactly
        def refl(x0, v):
            u = (x0 + v * t) % 20.0
            return 10.0 - abs(u - 10.0) if u > 10.0 else u if u <= 10.0 else 0
        X = (x + vx * t) % 20.0; X = X if X <= 10.0 else 20.0 - X
        Y = (y + vy * t) % 20.0; Y = Y if Y <= 10.0 else 20.0 - Y
        out.append({"t": round(t, 9), "particles": [{"id": 0, "species": p["species"], "pos": [X, Y]}]})
    return out
