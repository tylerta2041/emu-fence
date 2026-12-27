from math import sqrt

k = 511       # spring stiffness, N/m
L = 10        # post spacing, m
v = 13.41      # impact speed, m/s

def impact(m, n, f):
    """m = emu mass (kg), n = wires hit, f = friction per spring (N)"""
    E = 0.5 * m * v**2
        # 1. spring stretch s
    a = 0.5 * k
    b = f
    c = -E / (2 * n)
    s = (-b+sqrt(b**2-4*a*c))/(2*a) # quadratic formula, positive answer
    # 2. wire tension T
    T = k*s+f # 511s + 100, but with k and f
    # 3. fence deflection d
    d = sqrt((L/2+s)**2-(L/2)**2) # √((5 + s)² − 25), but with L/2
        # 4. force on the emu F
    F = 2*n*T*d/(L/2+s) # number of springs × T × d/(5 + s)
    # 5. return s and the g's
    g = F/(9.8*m) # F ÷ the emu's weight
    return s, g

print("Peak g's      6 wet   6 dry   7 wet   7 dry")
for m in [30, 36, 40, 60]:
    row = f"{m} kg emu "
    for n in [6, 7]:            # the two wire counts
        for f in [100, 150]:        # wet friction, dry friction
            s, g = impact(m, n, f)
            row += f"{g:8.1f}"
    print(row)