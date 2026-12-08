# Square root by guess-and-check: step up in tiny increments
x = float(input("Square root of: "))
epsilon = 0.01             # how close is close enough
step = epsilon ** 2        # 0.0001
guess = 0.0
num_guesses = 0

while abs(guess ** 2 - x) >= epsilon and guess <= x:
    guess += step
    num_guesses += 1

print(f"Guesses: {num_guesses:,}")
if abs(guess ** 2 - x) >= epsilon:
    print("Failed to find a square root")
else:
    print(f"{guess:.4f} is close to the square root of {x:g}")
