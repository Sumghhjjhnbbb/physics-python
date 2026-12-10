#code implementing Bisection Method to find root of-->[f(x)=tan(x)-x]

import math

def f(x):
    return math.tan(x)-x

a = 4.4 #lower value
b = 4.5 #Higher value
tol = 0.000001 #tolerance 

if f(a)*f(b) < 0:
    while abs(b-a) > tol:
        c = (a+b)/2
        if f(a)*f(c)<0:
            b = c
        else:
            a = c
    c = (a+b)/2
    print("root= ",c)
    print("tan(c)= ", math.tan(c))
else:
    print("Invalid Interval")