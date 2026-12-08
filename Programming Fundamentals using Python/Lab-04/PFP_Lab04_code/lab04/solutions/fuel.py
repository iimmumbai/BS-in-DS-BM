# Fuel Gauge: adapted from Harvard CS50P
# Type the fuel left as a fraction like 3/4. E = empty, F = full.

while True:
    fraction = input("Fraction: ")
    try:
        x, y = fraction.split("/")
        x, y = int(x), int(y)
        percent = round(x / y * 100)
    except (ValueError, ZeroDivisionError):
        print("Please type a fraction like 3/4.")
        continue
    if 0 <= x <= y:
        break
    print("The top number must be between 0 and the bottom one.")

if percent <= 1:
    print("E")
elif percent >= 99:
    print("F")
else:
    print(f"{percent}%")
