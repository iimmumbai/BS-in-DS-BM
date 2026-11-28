# Einstein: adapted from Harvard CS50P
# E = m * c**2, with c = 300,000,000 m/s

mass = int(input("Mass in kg: "))
c = 300_000_000
energy = mass * c ** 2
print(energy)
print(f"{energy:,} joules")
