# House Hunting, Part B (take-home solution): add a raise every 6 months
annual_salary = float(input("Annual salary (₹): "))
portion_saved = float(input("Portion saved (e.g. 0.30): "))
total_cost = float(input("Flat cost (₹): "))
semi_annual_raise = float(input("Raise every 6 months (e.g. 0.05): "))

down_payment = total_cost * 0.20
current_savings = 0.0
months = 0
while current_savings < down_payment:
    current_savings += current_savings * 0.07 / 12
    current_savings += annual_salary / 12 * portion_saved
    months += 1
    if months % 6 == 0:
        annual_salary *= 1 + semi_annual_raise

print(f"Number of months: {months} (about {months / 12:.1f} years)")
