# Split a restaurant bill: two things can go wrong
# TODO: put the three lines below inside a try block, then add
#       except ValueError   -> "Please type numbers only."
#       except ZeroDivisionError -> "Nobody to split the bill with!"
#       else                -> print each person's share as ₹450.00
total = float(input("Bill (₹): "))
people = int(input("How many people? "))
share = total / people
