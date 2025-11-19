# Prompting the user for input with a space after the colon
PV = float(input("Principal Investment (PV): "))
R = float(input("Interest Rate (R): "))
t = float(input("Number of Periods (t): "))
m = int(input("Compounding (m): "))

# Converting R to a decimal
r = R / 100

# Calculating the future value
FV = PV * (1 + r / m) ** (m * t)

# Output with proper formatting
print(f"Future Value (FV): ${FV:.2f}")
