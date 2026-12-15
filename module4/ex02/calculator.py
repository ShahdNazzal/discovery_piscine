#!/usr/bin/env python3


def to_num(s):
    try:
        return int(s)
    except ValueError:
        return float(s)


def fmt(x):
    if isinstance(x, float) and x.is_integer():
        return str(int(x))
    return str(x)


try:
    a = to_num(input("Give me the first number: "))
    b = to_num(input("Give me the second number: "))
except (ValueError, EOFError):
    print("Error")
    raise SystemExit

print("Thank you!")
print(f"{a} + {b} = {fmt(a + b)}")
print(f"{a} - {b} = {fmt(a - b)}")
if b == 0:
    print(f"{a} / {b} = Error (division by zero)")
else:
    print(f"{a} / {b} = {fmt(a / b)}")
print(f"{a} * {b} = {fmt(a * b)}")
