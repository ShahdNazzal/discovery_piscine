#!/usr/bin/env python3

print("Enter a number less than 25")
try:
    n = int(input())
except (ValueError, EOFError):
    print("Error")
    raise SystemExit

if n > 25:
    print("Error")
else:
    while n <= 25:
        print("Inside the loop, my variable is", n)
        n += 1
