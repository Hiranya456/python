p = int(input("Enter Principal Amount: "))
t = int(input("Enter Time in Years: "))
r = float(input("Enter Rate of Interest: "))
amount = p * (1 + r / 100) ** t
ci = amount - p
print("Compound Interest =", ci)
print("Total Amount =", amount)
