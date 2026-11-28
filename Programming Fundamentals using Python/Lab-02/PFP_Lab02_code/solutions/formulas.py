# Engineering and business formulas in Python
import math

g = 9.81                     # gravity, m/s²

# 1. Pendulum period: T = 2π √(L / g)
length = 1.5                 # metres
period = 2 * math.pi * math.sqrt(length / g)
print(f"Pendulum period:   {period:.3f} s")

# 2. Projectile range: R = v² sin(2θ) / g
speed = 25                   # m/s
angle = 40                   # degrees
range_m = speed ** 2 * math.sin(math.radians(2 * angle)) / g
print(f"Projectile range:  {range_m:.1f} m")

# 3. Fixed deposit: A = P (1 + r/n) ** (n t)
principal = 100_000          # rupees
rate = 0.072                 # 7.2% a year
n = 4                        # compounded quarterly
years = 5
amount = principal * (1 + rate / n) ** (n * years)
print(f"FD maturity:       ₹{amount:,.2f}")

# 4. Doubling time: t = ln 2 / ln(1 + r)
exact = math.log(2) / math.log(1 + rate)
rule_of_72 = 72 / (rate * 100)
print(f"Doubling time:     {exact:.2f} years (rule of 72: {rule_of_72:.0f})")
