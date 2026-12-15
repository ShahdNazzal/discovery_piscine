#!/usr/bin/env python3


def to_number(text):
    try:
        return int(text)
    except ValueError:
        return float(text)


print("Enter the first number:")
first = to_number(input())
print("Enter the second number:")
second = to_number(input())

result = first * second
print(f"{first} x {second} = {result}")

if result > 0:
    print("The result is positive.")
elif result < 0:
    print("The result is negative.")
else:
    print("The result is positive and negative.")
