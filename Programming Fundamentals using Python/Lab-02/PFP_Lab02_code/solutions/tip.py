# Tip Calculator: adapted from Harvard CS50P
# Type the bill as "Rs 850.00", the tip as "10%"

bill = input("How much was the meal? ")
percent = input("Tip percentage? ")

rupees = float(bill.removeprefix("Rs").strip())
rate = float(percent.rstrip("%")) / 100
tip = rupees * rate

print(f"Leave ₹{tip:.2f}")
