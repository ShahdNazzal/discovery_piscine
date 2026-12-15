#!/usr/bin/env python3

print("Enter a number")
try:
    n = int(input())
except (ValueError, EOFError):
    print("Error")
    raise SystemExit

i = 0
while i <= 9:
    print(f"{i} x {n} = {i * n}")
    i += 1
