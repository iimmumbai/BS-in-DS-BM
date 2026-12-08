# Think of a number from 1 to 100. Python finds it by bisection.
print("Think of a whole number from 1 to 100.")
low, high = 1, 100
tries = 0

while True:
    guess = (low + high) // 2
    tries += 1
    reply = input(f"Is it {guess}? (h/l/c) ").strip().lower()
    if reply == "c":
        break
    elif reply == "h":        # too high: the number is below guess
        high = guess - 1
    else:                     # too low: the number is above guess
        low = guess + 1

print(f"Got it in {tries} tries!")
