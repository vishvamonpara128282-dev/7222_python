import math

num = float(input("Enter number: "))

if num >= 0:
    print("Square Root =", math.sqrt(num))
else:
    print("Square root not possible")

print("Power =", math.pow(num, 2))
