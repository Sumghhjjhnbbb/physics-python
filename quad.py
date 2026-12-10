import math

print("for the euation: ax^2 + bx + c = 0")

a = float(input("Enter a = "))
b = float(input("Enter b = "))
c = float(input("Enter c = "))

if a == 0:
    raise ValueError("Not quadratic: a must be non-zero")
else:
    d = b**2 - 4*a*c

    if d>0:
        root = math.sqrt(d)
        x1 = round((-b + root)/(2*a),4)
        x2 = round((-b - root)/(2*a),4)

        print("Two solutions of the equation are:")
        print(x1)
        print(x2)

    elif d == 0:
        x = round((-b)/(2*a), 4)
        print("solution is: x=",x)

    else:
        real = round(-b/(2*a), 4)
        imaginary = round(math.sqrt(-d)/(2*a), 4)

        print("Two solutions of the equation are:")
        print(real, "+", imaginary,"i")
        print(real, "-", imaginary,"i")


