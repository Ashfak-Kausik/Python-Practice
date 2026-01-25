income = float(input("Enter your income: "))
max_thalers = 85528.0

if income <= max_thalers:
    tax = (0.18 * income) - 556.02
else:
    tax = 14839.02 + 0.32 * (income - max_thalers)

if tax < 0:
    tax = 0.0

tax = round(tax, 0)
print(f"The tax is: {tax:.2f} thalers")