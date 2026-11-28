# Engineering and business formulas in Python
import math

g = 9.81                     # gravity, m/s²

# 1. Pendulum period: T = 2π √(L / g)   (done for you)
length = 1.5                 # metres
period = 2 * math.pi * math.sqrt(length / g)
print(f"Pendulum period:   {period:.3f} s")

# 2. Projectile range: R = v² sin(2θ) / g
speed = 25                   # m/s
angle = 40                   # degrees. math.sin wants radians!
# TODO: compute range_m and print it with 1 decimal place

# 3. Fixed deposit: A = P (1 + r/n) ** (n t)
principal = 100_000          # rupees
rate = 0.072                 # 7.2% a year
n = 4                        # compounded quarterly
years = 5
# TODO: compute amount and print it as ₹142,874.78 (commas, 2 decimals)

# 4. Doubling time: t = ln 2 / ln(1 + r)
# TODO: compute it with math.log, and compare with the rule of 72: 72 / 7.2
