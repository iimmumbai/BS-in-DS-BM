# Tip Calculator: adapted from Harvard CS50P
# Type the bill as "Rs 850.00", the tip as "10%"

bill = input("How much was the meal? ")
percent = input("Tip percentage? ")

# TODO 1: turn bill into a float. Hint: str.removeprefix("Rs"), then .strip()
rupees = ...

# TODO 2: turn percent into a fraction, so "10%" becomes 0.1. Hint: str.rstrip("%")
rate = ...

# TODO 3: print "Leave ₹85.00" with exactly two decimal places
