# House Hunting, Part C (take-home solution): adapted from MIT 6.0001 PS1
# What portion of salary must you save to afford the down payment in 36 months?

annual_salary = float(input("Annual salary (₹): "))

total_cost = 15_000_000          # ₹1.5 crore flat
down_payment = total_cost * 0.20
semi_annual_raise = 0.05
annual_return = 0.07
months = 36
tolerance = 10_000               # within ₹10,000 of the down payment

low, high = 0, 10_000            # savings rate in hundredths of a percent
steps = 0
found = False
while low <= high:
    steps += 1
    rate = (low + high) // 2
    salary = annual_salary
    savings = 0.0
    for month in range(1, months + 1):
        savings += savings * annual_return / 12
        savings += salary / 12 * rate / 10_000
        if month % 6 == 0:
            salary *= 1 + semi_annual_raise
    if abs(savings - down_payment) <= tolerance:
        found = True
        break
    elif savings < down_payment:
        low = rate + 1
    else:
        high = rate - 1

if found:
    print(f"Best savings rate: {rate / 10_000:.4f}")
    print(f"Steps in bisection search: {steps}")
else:
    print("It is not possible to pay the down payment in three years.")
