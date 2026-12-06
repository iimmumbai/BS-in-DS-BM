# House Hunting, Part A: adapted from MIT 6.0001 Problem Set 1
# How many months of saving does the down payment on a Mumbai flat take?

annual_salary = float(input("Annual salary (₹): "))
portion_saved = float(input("Portion saved (e.g. 0.30): "))
total_cost = float(input("Flat cost (₹): "))

portion_down_payment = 0.20     # banks lend 80%; you pay 20% up front
annual_return = 0.07            # savings earn 7% a year
down_payment = total_cost * portion_down_payment
monthly_saving = annual_salary / 12 * portion_saved

current_savings = 0.0
months = 0
while current_savings < down_payment:
    current_savings += current_savings * annual_return / 12   # returns
    current_savings += monthly_saving                         # new saving
    months += 1

print(f"Down payment: ₹{down_payment:,.0f}")
print(f"Number of months: {months} (about {months / 12:.1f} years)")
