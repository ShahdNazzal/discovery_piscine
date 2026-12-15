#!/usr/bin/env python3

import math

try:
    n = float(input("Give me a number: "))
    print(math.ceil(n))
except (ValueError, OverflowError, EOFError):
    print("Error")
