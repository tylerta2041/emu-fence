from math import sqrt

k = 511       # spring stiffness, N/m
L = 10        # post spacing, m
v = 13.41      # impact speed, m/s

def impact(m, n, f):
    """m = emu mass (kg), n = wires hit, f = friction per spring (N)"""
    E = 0.5 * m * v**2
    # 1. spring stretch: energy balance solved with the quadratic formula
    a = 0.5 * k
    b = f
    c = -E / (2 * n)
    s = (-b + sqrt(b**2 - 4*a*c)) / (2*a)
    # 2. wire tension: spring force plus friction
    T = k*s + f
    # 3. fence deflection, from the right triangle
    d = sqrt((L/2 + s)**2 - (L/2)**2)
    # 4. force on the emu: 2n springs, only the part pointing back at it
    F = 2*n*T*d / (L/2 + s)
    # 5. deceleration in g's
    g = F / (9.8*m)
    # 6. rebound speed in mph: spring energy left after friction, both ways
    e = E / (2*n)
    r = 30 * max(0, sqrt(f**2 + 2*k*e) - 2*f) / sqrt(2*k*e)
    return s, g, r

def table(title, column):
    print(title.ljust(12) + "  6 wet   6 dry   7 wet   7 dry")
    for m in [30, 36, 40, 60]:
        row = f"{m} kg emu "
        for n in [6, 7]:              # wires hit
            for f in [100, 150]:      # friction: wet, dry (N)
                row += f"{impact(m, n, f)[column]:8.1f}"
        print(row)

table("Peak g's", 1)
print()
table("Rebound mph", 2)
