import math

print("for the equation: ax + b = 0")

a = float(input("Enter a = "))
b = float(input("Enter b = "))

if a == 0:
    raise ValueError("Not Linear: a nust be non-zero")
elif b == 0:
    print("0")
else:
    print("x=",-b/a)