# Take-home 1: the program the user runs; the logic lives in fuel_functions.py
from fuel_functions import convert, gauge

while True:
    try:
        percent = convert(input("Fraction: "))
    except (ValueError, ZeroDivisionError):
        print("Please type a fraction like 3/4.")
        continue
    break

print(gauge(percent))
