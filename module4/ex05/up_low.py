#!/usr/bin/env python3

try:
    text = input()
except EOFError:
    raise SystemExit

print(text.swapcase())
