# Fibonacci: each term is the sum of the two before it

# 1. The first 12 terms (a for loop: we know how many)
a, b = 0, 1
for _ in range(12):
    print(a, end=" ")
    a, b = b, a + b
print()

# 2. The first term above one million (a while loop: we don't)
a, b = 0, 1
steps = 0
while a <= 1_000_000:
    a, b = b, a + b
    steps += 1
print(f"Term {steps} is {a:,}, the first above a million")
print(f"Ratio of the last two terms: {b / a:.6f}")
