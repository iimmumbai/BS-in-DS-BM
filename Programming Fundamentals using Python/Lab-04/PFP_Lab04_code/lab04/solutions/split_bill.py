# Split a restaurant bill: two things can go wrong
try:
    total = float(input("Bill (₹): "))
    people = int(input("How many people? "))
    share = total / people
except ValueError:
    print("Please type numbers only.")
except ZeroDivisionError:
    print("Nobody to split the bill with!")
else:
    print(f"Each person pays ₹{share:,.2f}")
