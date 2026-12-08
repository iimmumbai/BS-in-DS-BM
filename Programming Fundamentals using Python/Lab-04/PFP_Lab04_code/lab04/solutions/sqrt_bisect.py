# Square root by bisection: halve the search range every step
x = float(input("Square root of: "))
epsilon = 0.01
low, high = 0.0, max(1.0, x)
guess = (low + high) / 2
num_guesses = 0

while abs(guess ** 2 - x) >= epsilon:
    if guess ** 2 < x:
        low = guess            # answer is in the upper half
    else:
        high = guess           # answer is in the lower half
    guess = (low + high) / 2
    num_guesses += 1

print(f"Guesses: {num_guesses:,}")
print(f"{guess:.4f} is close to the square root of {x:g}")
