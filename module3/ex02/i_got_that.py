#!/usr/bin/env python3

try:
    text = input("What you gotta say? : ")
    while text != "STOP":
        text = input("I got that! Anything else? : ")
except EOFError:
    print()
