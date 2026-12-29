base = int(input("Enter the base: "))
exponent = int(input("Enter the exponent: "))
power = 1
for i in range(exponent):
    power = power * base
print("Power of the number =", power)
