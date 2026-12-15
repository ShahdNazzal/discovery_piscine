#!/usr/bin/env python3

import math

try:
    n = float(input("Give me a number: "))
except (ValueError, EOFError):
    print("Error")
    raise SystemExit

if not math.isfinite(n):
    print("Error")
elif n.is_integer():
    print("This number is an integer.")
else:
    print("This number is a decimal.")
