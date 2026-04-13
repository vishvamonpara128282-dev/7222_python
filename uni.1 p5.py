import math

try:
    r = float(input("Enter radius: "))
    area = math.pi * r * r
    print("Area of circle =", area)
except ValueError:
    print("Please enter a valid number!")
