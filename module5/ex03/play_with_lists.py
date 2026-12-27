#!/usr/bin/env python3

original_list = [2, 8, 9, 48, 8, 22, -12, 2]
new_set = set()

for i in range(len(original_list)):
    if original_list[i] > 5:
        new_set.add(original_list[i] + 2)

print(original_list)
print(new_set)
