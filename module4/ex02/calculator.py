#!/usr/bin/env python3

a = float(input("Give me the first number: "))
b = float(input("Give me the second number: "))

print("Thank you!")
print(a, "+", b, "=", a + b)
print(a, "-", b, "=", a - b)
if b == 0:
    print(a, "/", b, "= Error")
else:
    print(a, "/", b, "=", a / b)
print(a, "*", b, "=", a * b)