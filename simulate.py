from math import sqrt

k = 511       # spring stiffness, N/m
L = 10        # post spacing, m
v0 = 13.41    # impact speed, m/s

def force(x, n, f, bouncing):
    """Force on the emu (N) when the fence is pushed back x meters"""
    w = sqrt((L/2)**2 + x**2) # wire length, middle to one post
    s = w - L/2 # spring stretch
    if bouncing:
        T = max(0, k*s - f)     # friction fights the spring
    else:
        T = k*s + f             # friction adds to the spring
    return 2 * n * T * x / w

def simulate(m, n, f):
    dt = 0.0001                   # one frame, in seconds
    x = 0                         # emu just touched the fence
    v = v0
    t = 0
    peak = 0
    stop = 0
    bouncing = False

    ts = []
    gs = []
    while True:
        F = force(x, n, f, bouncing)
        peak = max(peak, F)
        ts.append(t)
        gs.append(F / (m * 9.8))
        if bouncing and F <= 0:   # fence let go of the emu
            break
        a = -F/m # acceleration
        v = v + a * dt # new speed
        x = x + v * dt # new position
        t = t + dt
        if v < 0 and not bouncing:    # just turned around
            bouncing = True
            stop = t

    return peak / (m * 9.8), -v * 2.237, stop, ts, gs

import matplotlib.pyplot as plt

for f in [0, 100]:
    peak, rebound, stop, ts, gs = simulate(40, 6, f)
    print(f, round(peak, 2), round(rebound, 1), round(stop, 3))
    plt.plot(ts, gs, label=f"{f} N friction")

plt.axhline(10, color="green", linestyle="--", label="10 g limit (assumed)")
plt.xlabel("Time (s)")
plt.ylabel("Deceleration (g)")
plt.legend()
plt.savefig("fig8_deceleration_vs_time.png", dpi=150)
plt.show()