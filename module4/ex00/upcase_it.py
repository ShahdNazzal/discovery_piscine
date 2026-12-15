#!/usr/bin/env python3

try:
    word = input("Give me a word: ")
except EOFError:
    print()
    raise SystemExit

print(word.upper())
